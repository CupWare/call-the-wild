"""V3.2.1 economy corrections (PROPOSED). Extends the V3.2 event-level model (tools/sim/v3_2/economy.py, unchanged)
with the mechanics the V3.2 review found missing or wrong:

  companions  'out_exploring' (the D-plus rule): the 3-creature team keeps its earning spots, keeps earning, occupies
              those spots, adds no capacity; growth while exploring = grow / pause / visual_pause (income grows, looks pause)
  donation    Sanctuary Research: the player voluntarily donates protected-safe duplicates (plain coat, no trait,
              Small-Large, Common/Uncommon, never displayed, never on the team, never a species' best) to rank up
              species research; creatures are REMOVED from the collection when donated, not just counted
  storage     A current cap (150 + 6x50) / B larger cap (150 + 18x50) / C archive (unlimited, separate from the active
              inventory, non-destructive overflow) / D donation / E archive + donation + opt-in filter
  offline     per offline gap (V3.2) / per UTC day / rolling 24 h: the 8 h allowance semantics
  vault       'wallet' (V3.2 offline-only cap compared against the whole wallet) / 'time_only' (no coin cap; the 8 h
              time allowance is the only limit; equals a separate claimable offline bank, see OFFLINE_INCOME_MODEL)
  growth      duration multiplier x1 / x3 / x6; stage-ups counted; z (adult potential) never changes
  rarity      collectible index and mint odds from the shared rarity module (no hardcoded tier odds)
Run:  python tools/sim/v3_2_1/economy.py   -> economy_output.txt   (~20-30 min on 16 processes)
"""
import heapq
import math
import os
import random
import statistics as st
import sys
import zlib
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v3_2"))
sys.path.insert(0, HERE)
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("economy_v32", os.path.join(HERE, "..", "v3_2", "economy.py"))
e32 = importlib.util.module_from_spec(_spec)
sys.modules["economy_v32"] = e32
_spec.loader.exec_module(e32)                   # the V3.2 model, reused unchanged
from balance_config import CFG, SPECIES_BY_TIER, HABITATS, scenario  # noqa: E402
import supply  # noqa: E402
import tracking  # noqa: E402
from migration import STYLES  # noqa: E402
import rarity  # noqa: E402

DAY, DAYS, REPORT, RUNS = e32.DAY, e32.DAYS, (1, 7, 30, 90, 180), 100
COATS = e32.COATS
NOTABLE = 4.0           # collectible index >= 4 (rarer than 1 in 10,000) counts as a notable creature
BEH = {"team_cover_matched": supply.TEAM_COVER,
       "donation_users": 0.7}   # ASSUMPTION: 70% of players use a voluntary donation feature


def coat_of(c, cfg):
    p = cfg["coat_probs"]
    a, g, d = p["Aurora"], p["Gilded"], p["Dusk"]
    return 3 if c < a else 2 if c < a + g else 1 if c < a + g + d else 0


def make_stream(style, run, cfg):
    """Same supply as V3.2 (same bags, same Tracker) plus each creature's source and spawn table for its mint record."""
    R = random.Random(zlib.crc32(f"{style}|{run}".encode()))
    R2 = random.Random(zlib.crc32(f"src|{style}|{run}".encode()))
    bags = supply.bags()[style]
    share, n, mins = STYLES[style]
    tr = tracking.Tracker(cfg)
    tabs = {k: (list(cfg[k]), list(cfg[k].values())) for k in ("trail_tiers", "trail_tiers_matched")}
    uid, days = 0, []
    for d in range(DAYS):
        starts, t = [], d * DAY
        for s in sorted(R.uniform(0, DAY - n * mins * 60) for _ in range(n)):
            t = max(t, d * DAY + s)
            starts.append(t)
            t += mins * 60
        sessions = []
        for t0 in starts:
            got = [(tier, leader_src(tier, R2) if src == "leader" else src) for tier, src in R.choice(bags)]
            trails = tracking.run_session(tr, t0, mins, supply.TRAIL_USE_P, R, 90)
            for _ in range(trails):
                if R.random() < supply.TRAIL_COMPLETE:
                    key = "trail_tiers_matched" if R2.random() < BEH["team_cover_matched"] else "trail_tiers"
                    got.append((R.choices(*tabs[key])[0], "tracking_matched" if key.endswith("matched") else "tracking"))
            items = []
            for tier, src in got:
                sp = R.choice(SPECIES_BY_TIER[tier])
                z = R.gauss(0, 1)
                coat = coat_of(R.random(), cfg)
                tr_, trait, acc = R.random(), None, 0.0
                for name in e32.TRAITS:
                    acc += cfg["traits"][name][0]
                    if tr_ < acc:
                        trait = name
                        break
                items.append((t0 + R.uniform(0, mins * 60), uid, tier, sp, z, coat, trait, src))
                uid += 1
            items.sort()
            sessions.append((t0, mins, items))
        days.append(sessions)
    return days


def leader_src(tier, R2, cfg=CFG):
    """shortcut: the V3.2 bags record 'leader' without Normal/Grand, so assign it by Bayes from the tier tables
    (1 Grand in 5 herds, full-population tables). Upgrade: have migration.py write the herd type into the bags."""
    g = cfg["leader_tiers_grand"].get(tier, 0) / cfg["grand_every"]
    n = cfg["leader_tiers_normal"].get(tier, 0) * (1 - 1 / cfg["grand_every"])
    return "leader_grand" if R2.random() < g / (g + n) else "leader_normal"


SRC_MAP = { "follower": "follower", "straggler": "straggler",
           "leftover": "leftover", "tracking": "tracking", "tracking_matched": "tracking_matched", "welcome": "welcome"}


class Player(e32.Player):
    def __init__(self, cfg, o, R):
        super().__init__(cfg, o.get("policy", "income"), o.get("storage", "upgrade_filter"), o.get("vault", "offline_only"),
                         o.get("sinks", True), False, R)
        self.comp = o.get("companions")                 # None | out_exploring | v3_rule
        self.comp_growth = o.get("comp_growth", "grow")
        self.archive_on = o.get("archive", False)
        self.don = o.get("donation")                    # None | {"cost": [..per rank..]}
        self.don_user = self.don is not None and R.random() < BEH["donation_users"]
        self.archive = {}
        self.points, self.donated, self.don_tier = {}, 0, {}
        self.cum = list(__import__("itertools").accumulate(self.don["cost"])) if self.don else []
        self.prompts = self.notable_lost = self.stage_ups = self.archived = 0
        self.online = False

    # --- creatures: mint record + shared rarity ---
    def new(self, item):
        t, uid, tier, sp, z, coat, trait, src = item if len(item) == 8 else (*item, "welcome")
        cr = super().new((t, uid, tier, sp, z, coat, trait))
        src = SRC_MAP.get(src, src)
        rec = rarity.mint(src, sp[0], z, COATS[coat], trait, cfg=self.c)
        cr["logr"] = rarity.collectible_index(rec, self.c["_species_share"], self.c)
        cr["src"], cr["mint_odds"], cr["vgrow"] = src, rec["mint_odds"], 0.0
        return cr

    def stage(self, cr):
        return 0 if cr["grow"] < cr["t1"] else 1 if cr["grow"] < cr["t2"] else 2

    # --- team + placement ---
    def pick_team(self):
        if self.comp:
            best = heapq.nlargest(3, self.pool.values(), key=lambda x: x["logr"])   # favourites: the rarest (ASSUMPTION)
            self.team = {x["uid"] for x in best}

    def place(self):
        cap = self.capacity()
        if self.comp == "out_exploring":                # team keeps its own spots
            team = [self.pool[u] for u in self.team][:cap]
            rest = [cr for u, cr in self.pool.items() if u not in self.team]
            shown = team + heapq.nlargest(cap - len(team), rest, key=lambda cr: cr["_s"])
        else:                                           # V3 rule: team leaves its spots
            cands = [cr for u, cr in self.pool.items() if u not in self.team]
            shown = heapq.nlargest(cap, cands, key=lambda cr: cr["_s"])
        zcap = {h: cap // 3 + (1 if i < cap % 3 else 0) for i, h in enumerate(HABITATS)}
        for cr in self.pool.values():
            cr["zone"] = None
        left = []
        for cr in shown:
            if zcap[cr["hab"]] > 0:
                cr["zone"] = cr["hab"]
                zcap[cr["hab"]] -= 1
            else:
                left.append(cr)
        for cr in left:
            h = max(zcap, key=zcap.get)
            cr["zone"] = h
            zcap[h] -= 1
        self.shown = {cr["uid"] for cr in shown}
        self.recalc()

    def add(self, cr):
        cr["_s"] = self.score(cr)
        self.pool[cr["uid"]] = cr
        self.claimed += 1
        self.pick_team()
        self.place()

    # --- time: growth modes + stage-up count ---
    def advance(self, dt, factor, offline):
        self.online = not offline
        pause = self.comp == "out_exploring" and self.comp_growth == "pause" and not offline
        vpause = self.comp == "out_exploring" and self.comp_growth in ("pause", "visual_pause") and not offline
        while dt > 1e-9:
            nxt = dt
            for u in self.shown:
                if pause and u in self.team:
                    continue
                cr = self.pool[u]
                for th in (cr["t1"], cr["t2"]):
                    if cr["grow"] < th:
                        nxt = min(nxt, th - cr["grow"])
                        break
            step = max(nxt, 1e-6)
            self.credit(self.rate * factor * step, offline)
            for u in self.shown:
                cr = self.pool[u]
                if not (pause and u in self.team):
                    s0 = self.stage(cr)
                    cr["grow"] += step
                    self.stage_ups += self.stage(cr) - s0
                if not (vpause and u in self.team):
                    cr["vgrow"] += step
            self.now += step
            dt -= step
            self.recalc()

    def credit(self, g, offline):
        if self.vault == "time_only":                   # no coin cap: offline time allowance is the only limit
            self.coins += g
            self.earned += g
            return
        super().credit(g, offline)

    # --- releases (count anything notable that leaves) ---
    def release(self, cr):
        self.notable_lost += cr["logr"] >= NOTABLE
        super().release(cr)

    def release_or_skip(self, victim, cr):
        if victim is cr:
            self.notable_lost += cr["logr"] >= NOTABLE
        super().release_or_skip(victim, cr)

    def acquire(self, item):
        cr = self.new(item)
        if "filter" in self.c["storage"] and self.storage_mode in ("filter", "upgrade_filter"):
            cr["_f"] = self.filter_match(cr)
        cr["_k"] = self.keep(cr)
        if len(self.pool) < self.capacity() + self.storage_cap():
            self.add(cr)
            return
        stored = [x for u, x in self.pool.items() if u not in self.shown and u not in self.team] + [cr]
        if self.storage_mode in ("filter", "upgrade_filter"):
            m = [x for x in stored if x["_f"]]
            if m:
                v = min(m, key=lambda x: x["adult"])
                if self.don_user and self.rank(v["sp"]) < len(self.cum):   # opt-in filter feeds Research instead of releasing
                    self.give(v)
                    if v is not cr:
                        self.add(cr)
                    return
                self.release_or_skip(v, cr)
                return
        if self.storage_mode in ("upgrade", "upgrade_filter") and self.st_f and self.st_up < self.c["storage"]["upgrade"]["max"]:
            cost = self.st_f(self.st_up) * self.scale
            if self.coins >= cost:
                self.coins -= cost
                self.spent_up += cost
                self.st_up += 1
                self.add(cr)
                return
        if self.archive_on:                             # non-destructive overflow: least-kept stored creature to the archive
            v = min(stored, key=lambda x: x["_k"])
            if v is not cr:
                self.pool.pop(v["uid"])
                self.add(cr)
            self.archive[v["uid"]] = v
            self.archived += 1
            return
        self.prompts += 1                               # the player must decide: release one, or lose this claim
        if self.R.random() < e32.BEH["manual_release_p"]:
            self.release_or_skip(min(stored, key=lambda x: x["_k"]), cr)
        else:
            self.blocked += 1

    # --- Sanctuary Research donation (voluntary; protected creatures can never be donated) ---
    def donatable(self, cr):
        return (cr["tier"] in ("Common", "Uncommon") and 3 <= cr["cls"] <= 5 and cr["coat"] == 0
                and cr["trait"] is None and cr["uid"] not in self.shown and cr["uid"] not in self.team)

    def rank(self, sp):
        return sum(1 for c in self.cum if c <= self.points.get(sp, 0))

    def give(self, c):
        assert c["tier"] in ("Common", "Uncommon") and c["coat"] == 0 and c["trait"] is None and c["logr"] < NOTABLE, \
            "protected creature donated"
        for src in (self.pool, self.archive):
            src.pop(c["uid"], None)
        self.points[c["sp"]] = self.points.get(c["sp"], 0) + 1
        self.donated += 1
        self.don_tier[c["tier"]] = self.don_tier.get(c["tier"], 0) + 1

    def donate(self):
        if not self.don_user:
            return
        by = {}
        for src in (self.pool, self.archive):
            for cr in src.values():
                by.setdefault(cr["sp"], []).append(cr)
        for sp, crs in by.items():
            best = max(crs, key=lambda x: x["_k"])["uid"]       # each species' best is always kept
            ok = sorted((c for c in crs if c["uid"] != best and self.donatable(c)), key=lambda x: x["_k"])
            r = self.rank(sp)
            while r < len(self.cum) and len(ok) >= self.cum[r] - self.points.get(sp, 0):   # donate only to finish a rank
                need = self.cum[r] - self.points.get(sp, 0)
                for c in ok[:need]:
                    assert self.donatable(c)
                    self.give(c)
                ok = ok[need:]
                r = self.rank(sp)
        self.place()

    # --- report + checks ---
    def snapshot(self):
        s = super().snapshot()
        shown = [self.pool[u] for u in self.shown]
        n = max(1, len(shown))
        s.update({"archive": len(self.archive), "owned_all": len(self.pool) + len(self.archive), "donated": self.donated,
                  "ranks": sum(self.rank(sp) for sp in self.points), "prompts": self.prompts, "notable_lost": self.notable_lost,
                  "stage_ups": self.stage_ups, "archived": self.archived,
                  "young": sum(1 for c in shown if c["grow"] < c["t1"]) / n,
                  "adult": sum(1 for c in shown if c["t1"] <= c["grow"] < c["t2"]) / n,
                  "vis_elder": sum(1 for c in shown if c["vgrow"] >= c["t2"]) / n,
                  "team_elder": sum(1 for u in self.team if self.pool[u]["grow"] >= self.pool[u]["t2"]) / max(1, len(self.team)),
                  "commons_owned": sum(1 for c in list(self.pool.values()) + list(self.archive.values()) if c["tier"] == "Common")})
        return s

    def check(self):
        super().check()
        assert not (set(self.pool) & set(self.archive)), "creature in two places"
        assert len(self.team) <= 3 and self.team <= set(self.pool), "team"
        if self.comp == "out_exploring":
            assert self.team <= self.shown, "Out Exploring creature lost its earning spot"
        if self.comp == "v3_rule":
            assert not (self.team & self.shown), "V3 rule: team must not earn"
        assert len(self.shown) <= self.capacity(), "extra capacity"
        expect = 0.0                                    # rate = each displayed creature counted exactly once
        hm = self.c["traits"]["Herdmate"][1]
        herd = {h: sum(1 for u in self.shown if self.pool[u]["trait"] == "Herdmate" and self.pool[u]["zone"] == h) for h in HABITATS}
        for u in self.shown:
            cr = self.pool[u]
            m = self.c["habitat_match"] if cr["zone"] == cr["hab"] else 1.0
            expect += cr["adult"] * self.stage_mult(cr) * m * (1 + min(0.2, hm * herd[cr["zone"]]))
        expect *= 1 + self.c["habitat_levels"]["per_level"] * self.hab
        assert abs(expect - self.rate) <= 1e-6 * max(1, expect), "duplicate or missing earning"
        for cr in list(self.pool.values()) + list(self.archive.values()):
            assert cr["vgrow"] <= self.now - cr["acq"] + 1e-3 and cr["grow"] <= self.now - cr["acq"] + 1e-3


def offline_paid(mode, gap_start, gap, hrs, ledger):
    """Seconds of an offline gap that earn offline income; always the LAST part of the gap (the hours before login).
    ledger: list of (login_time, paid_seconds) from earlier gaps.
      per_gap   : up to 8 h for every gap (V3.2 behaviour)
      utc_day   : up to 8 h in total per UTC day, counted on the login's day
      rolling24 : up to 8 h in total within any 24 h window ending at the login"""
    cap, login = hrs * 3600, gap_start + gap
    if mode == "per_gap":
        return min(gap, cap)
    if mode == "utc_day":
        used = sum(p for l, p in ledger if l // DAY == login // DAY)
    elif mode == "rolling24":
        used = sum(max(0.0, min(l, login) - max(l - p, login - DAY)) for l, p in ledger)
    else:
        raise ValueError(mode)
    return max(0.0, min(gap, cap - used))


def simulate(args):
    cfg, style, run, o = args
    stream = make_stream(style, run, cfg)
    R = random.Random(zlib.crc32(f"beh|{style}|{run}".encode()))
    p = Player(cfg, o, R)
    p.add(p.new((0.0, -1, "Common", SPECIES_BY_TIER["Common"][0], 0.0, 0, None, "welcome")))   # Welcome Stray
    off, mode = cfg["offline"], o.get("offline_mode", "per_gap")
    last_end, out, ledger = 0.0, {}, []
    for d, sessions in enumerate(stream, start=1):
        for t0, mins, items in sessions:
            gap = t0 - last_end
            if gap > 0:
                paid = offline_paid(mode, last_end, gap, off["hours"], ledger)
                if paid > 0:
                    ledger.append((t0, paid))
                    ledger[:] = [x for x in ledger if x[0] > t0 - 2 * DAY]
                p.advance(gap - paid, 0.0, True)       # unpaid part first: the paid hours are the ones before login
                p.advance(paid, off["rate"], True)
            for t, *rest in items:
                if t > p.now:
                    p.advance(t - p.now, 1.0, False)
                p.acquire((t, *rest))
            end = t0 + mins * 60
            if end > p.now:
                p.advance(end - p.now, 1.0, False)
            if p.don:
                p.donate()
            p.shop(d)
            last_end = end
        if d in REPORT or d in cfg["zone_open_days"]:
            p.check()
            out[d] = p.snapshot()
    out["paid_offline_h_per_day"] = sum(p for l, p in ledger if l >= (DAYS - 2) * DAY) / 3600 / 2
    return out


def run_scenario(pool, cfg, opts, runs=RUNS):
    jobs = [(cfg, s, r, opts) for s in STYLES for r in range(runs)]
    res = pool.map(simulate, jobs, chunksize=4)
    by = {s: [] for s in STYLES}
    for (_, s, _, _), out in zip(jobs, res):
        by[s].append(out)
    return by


def grow_scaled(k):
    return {t: (a * k, b * k) for t, (a, b) in CFG["growth_hours"].items()}


ESC = [5, 10, 20, 40, 80]
SC = [  # name, config changes, options
    ("V3.2 REC (baseline: per-gap offline, wallet vault, no team)", {}, {}),
    ("Team: V3 rule (3 rarest earn nothing)", {}, {"companions": "v3_rule"}),
    ("Team: Out Exploring, keeps growing", {}, {"companions": "out_exploring", "comp_growth": "grow"}),
    ("Team: Out Exploring, growth paused while out", {}, {"companions": "out_exploring", "comp_growth": "pause"}),
    ("Team: Out Exploring, income grows, looks paused", {}, {"companions": "out_exploring", "comp_growth": "visual_pause"}),
    ("Donation flat 5 per rank (10 ranks)", {}, {"donation": {"cost": [5] * 10}}),
    ("Donation flat 10 per rank (10 ranks)", {}, {"donation": {"cost": [10] * 10}}),
    ("Donation flat 20 per rank (10 ranks)", {}, {"donation": {"cost": [20] * 10}}),
    ("Donation flat 40 per rank (10 ranks)", {}, {"donation": {"cost": [40] * 10}}),
    ("Donation flat 80 per rank (10 ranks)", {}, {"donation": {"cost": [80] * 10}}),
    ("Donation escalating 5/10/20/40/80", {}, {"donation": {"cost": ESC}}),
    ("Storage B: larger cap (150 + 18 x 50)", {"storage": {**CFG["storage"], "upgrade": {**CFG["storage"]["upgrade"], "max": 18}}}, {}),
    ("Storage C: archive (unlimited, non-destructive)", {}, {"archive": True}),
    ("Storage E: archive + donation flat 20 + filter", {}, {"archive": True, "donation": {"cost": [20] * 10}}),
    ("Offline: 8 h per UTC day", {}, {"offline_mode": "utc_day"}),
    ("Offline: rolling 8 h per 24 h", {}, {"offline_mode": "rolling24"}),
    ("Vault: time cap only (no coin cap)", {}, {"vault": "time_only"}),
    ("Growth x3", {"growth_hours": grow_scaled(3)}, {}),
    ("Growth x6", {"growth_hours": grow_scaled(6)}, {}),
    ("V3.2.1 PACKAGE", {"growth_hours": grow_scaled(3)},
     {"companions": "out_exploring", "comp_growth": "grow", "archive": True, "donation": {"cost": [20] * 10},
      "offline_mode": "utc_day", "vault": "time_only"}),
]


def f(x):
    return e32.f(x)


if __name__ == "__main__":
    import pickle
    share = rarity.population_species_share(supply.daily()[1])
    L = ["# Economy output (V3.2.1). Generated by tools/sim/v3_2_1/economy.py",
         f"{RUNS} paired runs per style per scenario; V3.2 supply (migration bags + stateful Tracking) with sources."]
    say = L.append
    cache = os.path.join(HERE, "economy_results.pkl")
    only = sys.argv[sys.argv.index("--rerun") + 1].split(";") if "--rerun" in sys.argv else None
    with Pool(16) as pool:
        probe = e32.run_scenario(pool, scenario("probe", _zone_prices=[]), {}, runs=32)["Regular"]
        zp = [CFG["zone_price_hours"] * 3600 * st.median(o[d]["rate"] for o in probe) for d in CFG["zone_open_days"]]
        results = pickle.load(open(cache, "rb")) if only else {}
        for name, ch, opts in SC:
            if only and name not in only:
                continue
            results[name] = run_scenario(pool, scenario(name, _zone_prices=zp, _species_share=share, **ch), opts)
            print("done", name, flush=True)
    results = {name: results[name] for name, _, _ in SC}
    pickle.dump(results, open(cache, "wb"))
    base = results[SC[0][0]]

    def med(o, d, k):
        return st.median(x[d][k] for x in o)

    say("\n## A. Scenario summary (medians of 100 paired runs). Income/s d30 & d180; collection = active + archive")
    for s in STYLES:
        say(f"\n### {s}")
        say("| Scenario | Income/s d30 | Income/s d180 | Owned d30 | Owned d90 | Owned d180 | Archive d180 | Commons owned d180 | "
            "Donated d180 | Research ranks d30/90/180 | Release prompts d180 | Blocked d180 | Released cum. d180 | "
            "Notable lost d180 | Banked h d180 | Lost to cap % | Offline paid h/day | Young/Adult/Elder shown d7 | Elders d30 | "
            "Elders d90 | Stage-ups/day d1-30 | Team Elder d30 | Shown looking Elder d30 |")
        say("|---|" + "---|" * 22)
        for name, by in results.items():
            o = by[s]
            lost = st.median((x[180]["lost_o"] + x[180]["lost_a"]) / max(1, x[180]["earned"] + x[180]["lost_o"] + x[180]["lost_a"]) for x in o)
            say(f"| {name} | {f(med(o, 30, 'rate'))} | {f(med(o, 180, 'rate'))} | {med(o, 30, 'owned_all'):.0f} | "
                f"{med(o, 90, 'owned_all'):.0f} | {med(o, 180, 'owned_all'):.0f} | {med(o, 180, 'archive'):.0f} | "
                f"{med(o, 180, 'commons_owned'):.0f} | {med(o, 180, 'donated'):.0f} | "
                f"{med(o, 30, 'ranks'):.0f}/{med(o, 90, 'ranks'):.0f}/{med(o, 180, 'ranks'):.0f} | {med(o, 180, 'prompts'):.0f} | "
                f"{med(o, 180, 'blocked'):.0f} | {med(o, 180, 'released'):.0f} | {med(o, 180, 'notable_lost'):.0f} | "
                f"{med(o, 180, 'hours'):.1f} | {lost:.1%} | {st.median(x['paid_offline_h_per_day'] for x in o):.1f} | "
                f"{med(o, 7, 'young'):.0%}/{med(o, 7, 'adult'):.0%}/{med(o, 7, 'elder'):.0%} | {med(o, 30, 'elder'):.0%} | "
                f"{med(o, 90, 'elder'):.0%} | {med(o, 30, 'stage_ups') / 30:.1f} | {med(o, 30, 'team_elder'):.0%} | "
                f"{med(o, 30, 'vis_elder'):.0%} |")

    say("\n## B. Paired income ratio vs the V3.2 baseline (mean ± 95% CI of per-run ratios, d30 and d180)")
    say("| Scenario | Casual d30 | Regular d30 | Dedicated d30 | Regular d180 |")
    say("|---|---|---|---|---|")
    for name, by in results.items():
        cells = []
        for s, d in (("Casual", 30), ("Regular", 30), ("Dedicated", 30), ("Regular", 180)):
            x = e32.stats([a[d]["rate"] / b[d]["rate"] for a, b in zip(by[s], base[s])])
            cells.append(f"{x['mean']:.3f} ± {x['ci']:.3f}")
        say(f"| {name} | " + " | ".join(cells) + " |")

    say("\n## C. Donation adoption: share of runs where the player uses Sanctuary Research = "
        f"{BEH['donation_users']:.0%} (ASSUMPTION); medians above include non-users")
    say("\nself-check passed: unique ownership (active/archive disjoint), team <= 3 and inside the collection, Out "
        "Exploring team always on its earning spots, V3-rule team never earning, displayed <= capacity, earning rate "
        "recomputed from scratch matches (no duplicate or missing earning), growth and visual growth <= time owned, "
        "no protected or notable creature donated, no negative coins")
    path = os.path.join(HERE, "economy_output.txt")
    open(path, "w", encoding="utf8").write("\n".join(L) + "\n")
    assert os.path.getsize(path) > 3000
    print("written", path)
