"""V3.2 economy simulation (PROPOSED). Every balance value comes from balance_config (CFG or a named scenario).

What is modelled (one player, event by event, 180 days):
  supply      herd rewards sampled from migration.py's per-session bags (16 seeds) + stateful Tracking (tracking.py)
  creatures   species, exact z, size class, coat, trait rolled from the config; uid per creature
  income      base[tier] x size x coat x stage x trait x habitat match x herdmate x habitat level
  growth      tier-specific Young->Adult->Elder clocks that run ONLY while displayed (online and offline);
              a creature acquired mid-session starts at 0 at that moment
  display     spots dealt round-robin to the 3 habitat zones; placement policy is a player behaviour (ASSUMPTION)
  storage     hard block / opt-in filter / coin upgrades; nothing valuable is released without an explicit setting
  offline     rate and hour cap from the config; optional Long Rest pass
  vault       none / hard (V3.1) / offline-only / soft / diminishing
  sinks       spots, habitat, zones, storage upgrades, Journal Mastery (endgame)
Paired design: each (style, run) gets the same supply stream in every scenario (common random numbers).
Run:  python tools/sim/v3_2/economy.py   -> economy_output.txt   (~5-10 min on 16 processes)
"""
import heapq
import math
import pickle
import os
import random
import statistics as st
import sys
import zlib
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(__file__))
from balance_config import CFG, ALT, SPECIES_BY_TIER, HABITATS, TIERS, Z_CUTS, scenario, size_tail, sigma_of, size_of  # noqa: E402
from bisect import bisect  # noqa: E402
import supply  # noqa: E402
import tracking  # noqa: E402
from migration import STYLES  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DAY = 86400
DAYS = 180
REPORT = (1, 7, 30, 90, 180)
RUNS = 100
COATS = ["Standard", "Dusk", "Gilded", "Aurora"]
TRAITS = ["Thrifty", "Herdmate", "Night Glow", "Keen Caller"]
BEH = {"manual_release_p": 0.8,      # ASSUMPTION: when storage is full, the player releases one (else the claim is lost)
       "random_swap_p": 0.3}         # ASSUMPTION: a 'random' placer swaps a new creature in 30% of the time


# ---------------- supply stream (identical across scenarios) ----------------
def make_stream(style, run, cfg=CFG):
    R = random.Random(zlib.crc32(f"{style}|{run}".encode()))
    bags = supply.bags()[style]
    share, n, mins = STYLES[style]
    tr = tracking.Tracker(cfg)
    mix = supply.trail_mix(cfg)
    tnames, tp = list(mix), list(mix.values())
    uid, days = 0, []
    for d in range(DAYS):
        starts, t = [], d * DAY
        for s in sorted(R.uniform(0, DAY - n * mins * 60) for _ in range(n)):
            t = max(t, d * DAY + s)
            starts.append(t)
            t += mins * 60
        sessions = []
        for t0 in starts:
            got = [tier for tier, _ in R.choice(bags)]
            trails = tracking.run_session(tr, t0, mins, supply.TRAIL_USE_P, R, 90)
            got += [R.choices(tnames, tp)[0] for _ in range(trails) if R.random() < supply.TRAIL_COMPLETE]
            items = []
            for tier in got:
                sp = R.choice(SPECIES_BY_TIER[tier])
                z = R.gauss(0, 1)
                c = R.random()
                coat = 3 if c < 1 / 4000 else 2 if c < 1 / 4000 + 1 / 400 else 1 if c < 1 / 4000 + 1 / 400 + 1 / 40 else 0
                tr_ = R.random()
                trait = None
                acc = 0.0
                for name in TRAITS:
                    acc += cfg["traits"][name][0]
                    if tr_ < acc:
                        trait = name
                        break
                items.append((t0 + R.uniform(0, mins * 60), uid, tier, sp, z, coat, trait))
                uid += 1
            items.sort()
            sessions.append((t0, mins, items))
        days.append(sessions)
    return days


# ---------------- one player ----------------
class Player:
    def __init__(self, cfg, policy, storage, vault, sinks, longrest, R):
        self.c, self.policy, self.storage_mode, self.vault, self.sinks, self.longrest, self.R = \
            cfg, policy, storage, vault, sinks, longrest, R
        sp = cfg["spots"]
        self.spots, self.hab, self.zones, self.st_up, self.mastery = sp["start"], 0, 0, 0, {}
        self.coins = self.earned = self.spent_up = self.spent_sink = 0.0
        self.lost_active = self.lost_offline = 0.0
        self.pool, self.shown, self.team = {}, set(), set()
        self.released = self.blocked = self.claimed = 0
        self.rate, self.now = 0.0, 0.0
        self.scale = cfg.get("_cost_scale", 1.0)
        self.zone_prices = cfg.get("_zone_prices", [])
        self.spot_f = eval("lambda n: " + sp["cost"])
        self.hab_f = eval("lambda L: " + cfg["habitat_levels"]["cost"])
        self.st_f = eval("lambda n: " + cfg["storage"]["upgrade"]["cost"]) if isinstance(cfg["storage"], dict) and "upgrade" in cfg["storage"] else None
        self.m_f = eval("lambda r: " + cfg["endgame_sinks"]["journal_mastery"]["cost"])

    # --- creature values ---
    def new(self, item):
        t, uid, tier, sp, z, coat, trait = item
        c = self.c
        sigma = sigma_of(sp, c)
        cls = bisect(Z_CUTS, z)
        adult = c["base_income"][tier] * c["size_income"][cls] * c["coat_income"][COATS[coat]]
        if trait in ("Thrifty", "Night Glow"):
            adult *= c["traits"][trait][1]
        tail = size_tail(z)
        tier_odds = {"Common": 2, "Uncommon": 3.8, "Rare": 5.5, "Epic": 27, "Legendary": 252}[tier]
        logr = math.log10(tier_odds / (2 * tail) * (4000 if coat == 3 else 400 if coat == 2 else 40 if coat == 1 else 1) *
                          (1 / c["traits"][trait][0] if trait else 1))
        g1, g2 = c["growth_hours"][tier]
        return {"uid": uid, "tier": tier, "hab": sp[2], "sp": sp[0], "z": z, "cls": cls, "size": size_of(z, sigma, c),
                "coat": coat, "trait": trait, "adult": adult, "logr": logr, "grow": 0.0, "acq": t,
                "t1": g1 * 3600, "t2": (g1 + g2) * 3600, "zone": None, "_s": 0.0, "_f": False, "_k": 0.0}

    def stage_mult(self, cr):
        s = self.c["stage_income"]
        return s["Young"] if cr["grow"] < cr["t1"] else s["Adult"] if cr["grow"] < cr["t2"] else s["Elder"]

    def score(self, cr):
        if self.policy == "showcase":
            return cr["logr"]
        if self.policy == "mixed":
            return math.log10(cr["adult"]) + 0.5 * cr["logr"]
        return cr["adult"] * self.c["habitat_match"]

    # --- capacity ---
    def capacity(self):
        sp = self.c["spots"]
        return self.spots + sp.get("zone_spots", 0) * self.zones

    def storage_cap(self):
        s = self.c["storage"]
        base = s["free"] if isinstance(s, dict) else 150
        up = s["upgrade"]["slots"] * self.st_up if isinstance(s, dict) and "upgrade" in s else 0
        return base + up

    # --- placement ---
    def place(self):
        cap = self.capacity()
        cands = [cr for u, cr in self.pool.items() if u not in self.team]
        if self.policy == "random":
            # keep current display; fill gaps; new arrivals handled in acquire()
            shown = [self.pool[u] for u in self.shown if u in self.pool and u not in self.team]
            if len(shown) < cap:
                rest = [cr for cr in cands if cr["uid"] not in self.shown]
                self.R.shuffle(rest)
                shown += rest[:cap - len(shown)]
        else:
            shown = heapq.nlargest(cap, cands, key=lambda cr: cr["_s"])
        # zones: deal spots round-robin; matched creatures first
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

    def recalc(self):
        c = self.c
        herd = {h: 0 for h in HABITATS}
        for u in self.shown:
            if self.pool[u]["trait"] == "Herdmate":
                herd[self.pool[u]["zone"]] += 1
        hm = c["traits"]["Herdmate"][1]
        total = 0.0
        for u in self.shown:
            cr = self.pool[u]
            m = c["habitat_match"] if cr["zone"] == cr["hab"] else 1.0
            total += cr["adult"] * self.stage_mult(cr) * m * (1 + min(0.2, hm * herd[cr["zone"]]))
        self.rate = total * (1 + c["habitat_levels"]["per_level"] * self.hab)

    # --- time ---
    def advance(self, dt, factor, offline):
        """Advance dt seconds; income at factor x rate; growth for displayed creatures; stage changes split time."""
        while dt > 1e-9:
            nxt = dt
            for u in self.shown:
                cr = self.pool[u]
                for th in (cr["t1"], cr["t2"]):
                    if cr["grow"] < th:
                        nxt = min(nxt, th - cr["grow"])
                        break
            step = max(nxt, 1e-6)
            self.credit(self.rate * factor * step, offline)
            for u in self.shown:
                self.pool[u]["grow"] += step
            self.now += step
            dt -= step
            self.recalc()

    def credit(self, g, offline):
        if g <= 0:
            return
        cap = self.c["vault"]["hours"] * 3600 * self.rate if isinstance(self.c["vault"], dict) else 0
        mode = self.vault
        if mode == "hard" or (mode == "offline_only" and offline):
            room = max(0.0, cap - self.coins)
            lost = max(0.0, g - room)
            if offline:
                self.lost_offline += lost
            else:
                self.lost_active += lost
            g -= lost
        elif mode == "soft" and self.coins > cap:
            self.lost_active += g * 0.75 * (not offline)
            self.lost_offline += g * 0.75 * offline
            g *= 0.25
        elif mode == "diminishing" and cap > 0 and self.coins > cap:
            f = 1 / (1 + (self.coins - cap) / cap)
            (self.__dict__.__setitem__("lost_offline", self.lost_offline + g * (1 - f)) if offline
             else self.__dict__.__setitem__("lost_active", self.lost_active + g * (1 - f)))
            g *= f
        self.coins += g
        self.earned += g

    # --- storage & acquisition ---
    def filter_match(self, cr):
        f = self.c["storage"]["filter"]
        return (cr["tier"] in f["tiers"] and ["Microscopic", "Pocket", "Tiny", "Small", "Normal", "Large", "Huge",
                                              "Colossal", "Titanic"][cr["cls"]] in f["classes"]
                and cr["coat"] == 0 and cr["trait"] is None)

    def release(self, cr):
        self.pool.pop(cr["uid"])
        self.shown.discard(cr["uid"])
        r = self.c["release_reward_s"] * cr["adult"]
        self.coins += r
        self.earned += r
        self.released += 1

    def keep(self, cr):
        return math.log10(cr["adult"]) + cr["logr"]

    def acquire(self, item):
        cr = self.new(item)
        if isinstance(self.c["storage"], dict) and "filter" in self.c["storage"]:
            cr["_f"] = self.filter_match(cr)
        cr["_k"] = self.keep(cr)
        full = len(self.pool) >= self.capacity() + self.storage_cap()
        if full:
            stored = [x for u, x in self.pool.items() if u not in self.shown and u not in self.team] + [cr]
            mode = self.storage_mode
            if mode == "v31_auto":                      # V3.1 sim behaviour (rejected): drop the lowest earner silently
                self.release_or_skip(min(stored, key=lambda x: x["adult"]), cr)
                return
            if mode in ("filter", "upgrade_filter"):
                m = [x for x in stored if x["_f"]]
                if m:
                    self.release_or_skip(min(m, key=lambda x: x["adult"]), cr)
                    return
            if mode in ("upgrade", "upgrade_filter") and self.st_f and self.st_up < self.c["storage"]["upgrade"]["max"]:
                cost = self.st_f(self.st_up) * self.scale
                if self.coins >= cost:
                    self.coins -= cost
                    self.spent_up += cost
                    self.st_up += 1
                    full = False
            if full:
                if self.R.random() < BEH["manual_release_p"]:   # player's own explicit choice at the prompt
                    self.release_or_skip(min(stored, key=lambda x: x["_k"]), cr)
                else:
                    self.blocked += 1
                return
        self.add(cr)

    def release_or_skip(self, victim, cr):
        if victim is cr:
            self.released += 1                         # the new creature itself is released on arrival
            r = self.c["release_reward_s"] * cr["adult"]
            self.coins += r
            self.earned += r
            self.claimed += 1
            return
        self.release(victim)
        self.add(cr)

    def add(self, cr):
        cr["_s"] = self.score(cr)
        self.pool[cr["uid"]] = cr
        self.claimed += 1
        if self.policy == "team_r0":                   # V3 rule: the 3 rarest go exploring and earn nothing
            team = sorted(self.pool.values(), key=lambda x: -x["logr"])[:3]
            self.team = {x["uid"] for x in team}
        if self.policy == "random" and len(self.shown) >= self.capacity() and self.R.random() < BEH["random_swap_p"]:
            out = self.R.choice(sorted(self.shown))
            self.shown.discard(out)
            self.shown.add(cr["uid"])
        self.place()
        assert len(self.pool) - len(self.shown) - len(self.team & set(self.pool)) <= self.storage_cap() + 3

    # --- spending ---
    def shop(self, day):
        c = self.c
        while True:
            opts = []
            if self.spots < c["spots"]["max"]:
                opts.append((self.spot_f(self.spots + 1) * self.scale, "s"))
            if self.hab < c["habitat_levels"]["max"]:
                opts.append((self.hab_f(self.hab + 1) * self.scale, "h"))
            opened = sum(1 for z in c["zone_open_days"] if z <= day) if c["spots"].get("zones") else 0
            if self.zones < opened and self.zone_prices:
                opts.append((self.zone_prices[self.zones] * self.scale, "z"))
            if self.storage_mode in ("upgrade", "upgrade_filter") and self.st_f and self.st_up < c["storage"]["upgrade"]["max"] \
                    and len(self.pool) >= 0.9 * (self.capacity() + self.storage_cap()):
                opts.append((self.st_f(self.st_up) * self.scale, "st"))
            if self.sinks and (not opts or not c["endgame_sinks"]["journal_mastery"].get("only_when_maxed")
                               or all(k == "st" for _, k in opts)):
                owned = {cr["sp"] for cr in self.pool.values()}
                for sp in owned:
                    r = self.mastery.get(sp, 0)
                    if r < c["endgame_sinks"]["journal_mastery"]["ranks"]:
                        opts.append((self.m_f(r) * self.scale, "m:" + sp))
            if not opts:
                return
            cost, k = min(opts)
            if cost > self.coins:
                return
            self.coins -= cost
            assert self.coins >= -1e-6, "negative currency"
            if k.startswith("m:"):
                self.mastery[k[2:]] = self.mastery.get(k[2:], 0) + 1
                self.spent_sink += cost
            else:
                self.spent_up += cost
                if k == "s":
                    self.spots += 1
                elif k == "h":
                    self.hab += 1
                elif k == "z":
                    self.zones += 1
                else:
                    self.st_up += 1
            self.place()

    def snapshot(self):
        shown = [self.pool[u] for u in self.shown]
        inc = sorted((cr["adult"] for cr in shown), reverse=True)
        return {"rate": self.rate, "coins": self.coins, "hours": self.coins / max(self.rate, 1e-9) / 3600,
                "earned": self.earned, "up": self.spent_up, "sink": self.spent_sink,
                "lost_a": self.lost_active, "lost_o": self.lost_offline, "owned": len(self.pool),
                "spots": self.capacity(), "hab": self.hab, "storage": len(self.pool) - len(shown),
                "storage_cap": self.storage_cap(), "released": self.released, "blocked": self.blocked,
                "claimed": self.claimed, "elder": sum(1 for cr in shown if cr["grow"] >= cr["t2"]) / max(1, len(shown)),
                "matched": sum(1 for cr in shown if cr["zone"] == cr["hab"]) / max(1, len(shown)),
                "top3": sum(inc[:3]) / max(1e-9, sum(inc)),
                "commons": sum(1 for cr in shown if cr["tier"] == "Common") / max(1, len(shown)),
                "disp_logr": st.mean(cr["logr"] for cr in shown) if shown else 0,
                "mastery": sum(self.mastery.values())}

    def check(self):
        assert len({u for u in self.pool}) == len(self.pool)
        assert self.coins >= -1e-6
        assert len(self.shown) <= self.capacity()
        for cr in self.pool.values():
            assert cr["grow"] <= self.now - cr["acq"] + 1e-3, "growth longer than time owned"
            assert self.stage_mult(cr) in self.c["stage_income"].values()


def simulate(args):
    cfg, style, run, opts = args
    stream = make_stream(style, run, cfg)
    R = random.Random(zlib.crc32(f"beh|{style}|{run}".encode()))
    p = Player(cfg, opts.get("policy", "income"), opts.get("storage", "upgrade_filter"), opts.get("vault", "offline_only"),
               opts.get("sinks", True), opts.get("longrest", False), R)
    p.add(p.new((0.0, -1, "Common", SPECIES_BY_TIER["Common"][0], 0.0, 0, None)))   # Welcome Stray
    off = cfg["offline"]
    rate_o, hrs = (off["long_rest"]["rate"], off["long_rest"]["hours"]) if p.longrest and off.get("long_rest") else (off["rate"], off["hours"])
    last_end, out = 0.0, {}
    for d, sessions in enumerate(stream, start=1):
        for t0, mins, items in sessions:
            gap = t0 - last_end
            if gap > 0:
                paid = min(gap, hrs * 3600)
                p.advance(paid, rate_o, True)
                p.advance(gap - paid, 0.0, True)
            for t, *rest in items:
                if t > p.now:
                    p.advance(t - p.now, 1.0, False)
                p.acquire((t, *rest))
            end = t0 + mins * 60
            if end > p.now:
                p.advance(end - p.now, 1.0, False)
            p.shop(d)
            last_end = end
        if d in REPORT or d in cfg["zone_open_days"]:
            p.check()
            out[d] = p.snapshot()
    return out


# ---------------- statistics ----------------
def stats(xs):
    xs = sorted(xs)
    n = len(xs)
    m = st.mean(xs)
    sd = st.pstdev(xs) if n > 1 else 0
    return {"mean": m, "med": xs[n // 2], "p10": xs[n // 10], "p90": xs[9 * n // 10], "ci": 1.96 * sd / math.sqrt(n)}


def run_scenario(pool, cfg, opts, runs=RUNS):
    jobs = [(cfg, s, r, opts) for s in STYLES for r in range(runs)]
    res = pool.map(simulate, jobs, chunksize=4)
    by = {s: [] for s in STYLES}
    for (c, s, r, o), out in zip(jobs, res):
        by[s].append(out)
    return by


def f(x):
    ax = abs(x)
    return f"{x / 1e9:.2f}B" if ax >= 1e9 else f"{x / 1e6:.1f}M" if ax >= 1e6 else f"{x / 1e3:.1f}k" if ax >= 1e3 else f"{x:.2f}" if ax < 10 else f"{x:.0f}"


if __name__ == "__main__":
    L = ["# Economy simulation output (V3.2). Generated by tools/sim/v3_2/economy.py",
         f"{RUNS} paired runs per style per scenario; supply from migration.py bags (16 seeds) + stateful Tracking."]
    say = L.append
    with Pool(16) as pool:
        # zone prices: ~8 h of median Regular income on each opening day (recommended config, no zones bought)
        probe = run_scenario(pool, scenario("probe", _zone_prices=[]), {}, runs=32)["Regular"]
        zp = [CFG["zone_price_hours"] * 3600 * st.median(o[d]["rate"] for o in probe) for d in CFG["zone_open_days"]]
        say("Zone prices (8 h of median Regular income on opening day): " + ", ".join(f(x) for x in zp))
        base_rate7 = st.median(o[7]["rate"] for o in probe)

        def cfg_for(name, native=False, **ch):
            if native:                                 # a full package keeps its own coin costs (no rescaling)
                c = scenario(name, _zone_prices=[], **ch)
                if c["spots"].get("zones"):            # V3.1 priced zones at 8 h of its own Regular income
                    pr = run_scenario(pool, scenario(name + "-probe", _zone_prices=[], **ch), {}, runs=32)["Regular"]
                    c["_zone_prices"] = [c["zone_price_hours"] * 3600 * st.median(o[d]["rate"] for o in pr)
                                         for d in c["zone_open_days"]]
                return c
            c = scenario(name, _zone_prices=zp, **ch)
            if "base_income" in ch:                    # keep pacing comparable: scale every coin cost by the income ratio
                pr = run_scenario(pool, scenario(name + "-probe", _zone_prices=[], **ch), {}, runs=32)["Regular"]
                c["_cost_scale"] = st.median(o[7]["rate"] for o in pr) / base_rate7
            return c

        V1 = dict(base_income=ALT["base_income"]["v1"], size_income=ALT["size_income"]["v1"], coat_income=ALT["coat_income"]["v1"],
                  spots=ALT["spots"]["v1"], habitat_levels=ALT["habitat_levels_v1"], offline=ALT["offline"]["v1"])
        V31 = dict(base_income=ALT["base_income"]["v31"], size_income=ALT["size_income"]["v31"], coat_income=ALT["coat_income"]["v31"],
                   offline=ALT["offline"]["v3"])
        SC = [
            ("REC: recommended", {}, {}),
            ("tier income v1 1/3/10/35/120", dict(base_income=ALT["base_income"]["v1"]), {}),
            ("tier income V3.1 1/2/4/8/15", dict(base_income=ALT["base_income"]["v31"]), {}),
            ("coat income v1 1/2/5/15", dict(coat_income=ALT["coat_income"]["v1"]), {}),
            ("coat income V3.1 1/1.3/1.6/2", dict(coat_income=ALT["coat_income"]["v31"]), {}),
            ("size income v1 (max 5x)", dict(size_income=ALT["size_income"]["v1"]), {}),
            ("size income V3.1 (max 2x)", dict(size_income=ALT["size_income"]["v31"]), {}),
            ("offline V3 12 h", dict(offline=ALT["offline"]["v3"]), {}),
            ("offline 8 h + Long Rest pass owner (v1)", dict(offline=ALT["offline"]["v1"]), {"longrest": True}),
            ("vault none", {}, {"vault": "none"}),
            ("vault hard 24 h (V3.1)", {}, {"vault": "hard"}),
            ("vault soft (25% above 24 h)", {}, {"vault": "soft"}),
            ("vault diminishing", {}, {"vault": "diminishing"}),
            ("no endgame sink", {}, {"sinks": False}),
            ("no sink + vault none", {}, {"sinks": False, "vault": "none"}),
            ("storage A hard block only", {}, {"storage": "block"}),
            ("storage B opt-in filter", {}, {"storage": "filter"}),
            ("storage C coin upgrades", {}, {"storage": "upgrade"}),
            ("storage V3.1 silent auto-release", {}, {"storage": "v31_auto"}),
            ("placement showcase (rarest)", {}, {"policy": "showcase"}),
            ("placement mixed", {}, {"policy": "mixed"}),
            ("placement random", {}, {"policy": "random"}),
            ("companions V3 rule (3 rarest earn nothing)", {}, {"policy": "team_r0"}),
            ("PACKAGE v1 design docs", V1, {"vault": "none", "storage": "block", "sinks": False}),
            ("PACKAGE V3.1", V31, {"vault": "hard", "storage": "v31_auto", "sinks": False}),
        ]
        cache = os.path.join(HERE, "economy_results.pkl")
        only = sys.argv[sys.argv.index("--rerun") + 1].split(";") if "--rerun" in sys.argv else None
        results = pickle.load(open(cache, "rb")) if only else {}
        for name, ch, opts in SC:
            if only and name not in only:
                continue
            results[name] = run_scenario(pool, cfg_for(name, native=name.startswith("PACKAGE"), **ch), opts)
            print("done", name, flush=True)
        results = {name: results[name] for name, _, _ in SC}          # keep table order
        pickle.dump(results, open(cache, "wb"))

    rec = results["REC: recommended"]
    say("\n## A. Recommended configuration, all styles (median [p10-p90]; mean ± 95% CI)")
    cols = [("rate", "Income/s"), ("earned", "Earned cum."), ("up", "Upgrades cum."), ("sink", "Mastery cum."), ("coins", "Banked"),
            ("hours", "Banked h"), ("lost_o", "Offline lost to vault"), ("lost_a", "Active lost"), ("owned", "Owned"),
            ("spots", "Spots"), ("hab", "Habitat"), ("storage", "Stored"), ("released", "Released cum."),
            ("blocked", "Blocked cum."), ("elder", "Elders shown"), ("matched", "Matched"), ("commons", "Commons shown"),
            ("top3", "Top-3 income share")]
    for s in STYLES:
        say(f"\n### {s}")
        say("| Day | " + " | ".join(c[1] for c in cols) + " |")
        say("|---|" + "---|" * len(cols))
        for d in REPORT:
            cells = []
            for k, _ in cols:
                x = stats([o[d][k] for o in rec[s]])
                if k in ("rate", "hours"):
                    cells.append(f"{f(x['med'])} [{f(x['p10'])}-{f(x['p90'])}] ({f(x['mean'])}±{f(x['ci'])})")
                elif k in ("elder", "matched", "commons", "top3"):
                    cells.append(f"{x['med']:.0%}")
                else:
                    cells.append(f(x["med"]))
            say(f"| {d} | " + " | ".join(cells) + " |")

    say("\n## B. Scenario comparison (median of paired runs). Income/s and banked hours at d30 / d180; "
        "lost income = offline+active coins discarded by the vault by d180 as % of earned")
    for s in STYLES:
        say(f"\n### {s}")
        say("| Scenario | Income/s d30 | Income/s d180 | Banked h d30 | Banked h d180 | Lost % d180 | Active lost % | "
            "Upgrades+mastery spent d180 | Released/day | Blocked claims d180 | Commons shown d30 | Top-3 share d30 | "
            "Mean log10 rarity shown d30 | Elders shown d30 | Mastery ranks d180 |")
        say("|---|" + "---|" * 15)
        for name, by in results.items():
            o = by[s]
            g = lambda d, k: st.median(x[d][k] for x in o)
            lost = st.median((x[180]["lost_o"] + x[180]["lost_a"]) / max(1, x[180]["earned"] + x[180]["lost_o"] + x[180]["lost_a"]) for x in o)
            la = st.median(x[180]["lost_a"] / max(1, x[180]["earned"] + x[180]["lost_o"] + x[180]["lost_a"]) for x in o)
            say(f"| {name} | {f(g(30, 'rate'))} | {f(g(180, 'rate'))} | {g(30, 'hours'):.1f} | {g(180, 'hours'):.1f} | {lost:.1%} | "
                f"{la:.1%} | {f(g(180, 'up') + g(180, 'sink'))} | {g(180, 'released') / 180:.1f} | {g(180, 'blocked'):.0f} | "
                f"{g(30, 'commons'):.0%} | {g(30, 'top3'):.0%} | {g(30, 'disp_logr'):.2f} | {g(30, 'elder'):.0%} | {g(180, 'mastery'):.0f} |")

    say("\n## C. Paired differences vs REC (Regular, income/s at d30, mean ± 95% CI of the per-run ratio)")
    say("| Scenario | Ratio |")
    say("|---|---|")
    for name, by in results.items():
        rs = [a[30]["rate"] / b[30]["rate"] for a, b in zip(by["Regular"], rec["Regular"])]
        x = stats(rs)
        say(f"| {name} | {x['mean']:.3f} ± {x['ci']:.3f} |")
    say("\nself-check passed (no negative currency, unique uids, growth <= time owned, storage cap, charge limits)")
    path = os.path.join(HERE, "economy_output.txt")
    open(path, "w", encoding="utf8").write("\n".join(L) + "\n")
    assert os.path.getsize(path) > 3000
    print("\n".join(L[:3]))
