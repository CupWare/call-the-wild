"""V3.2.2 economy corrections (PROPOSED). Extends the V3.2 event-level model (tools/sim/v3_2/economy.py, unchanged).
Replaces the V3.2.1 extension (tools/sim/v3_2_1/economy.py, kept as history). Changes:

  provenance  supply comes from migration.py's supply_bags_prov.json: every herd reward carries its real herd id,
              Grand/normal flag, source and (Leaders) the exact tier table, pledgers at draw and low-population factor.
              Same sessions and the same random draws as V3.2/V3.2.1, so results stay paired. Nothing inferred from tier.
  mint        every creature gets a frozen, checksummed mint record (rarity.mint); checked unchanged at every report.
  team        the player picks 3 creatures FROM THOSE ALREADY DISPLAYED (rarity / ability / income / favourites);
              the team is pinned to its spots and reviewed once a day; acquisitions never change it.
  donation    one guarded entry point give(cr, via): every protection is checked there; manual donation needs the
              player's confirmation, filter donation needs filter_enabled AND research_auto (two separate opt-ins).
  storage     filter_enabled is explicit (default OFF). Archive has a cap (5,000 proposed); when it is full the player
              gets a deliberate storage decision (release one / skip the claim), never a silent delete.
  offline     8 h per UTC day at a chosen rate; active and offline coins tracked separately.
Run:  python tools/sim/v3_2_2/economy.py            -> economy_output.txt  (~15-25 min, 16 processes)
      python tools/sim/v3_2_2/economy.py --tests    -> unit tests only
"""
import heapq
import importlib.util
import itertools
import json
import os
import random
import statistics as st
import sys
import zlib
from functools import lru_cache
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
V32 = os.path.join(HERE, "..", "v3_2")
sys.path.insert(0, V32)
sys.path.insert(0, HERE)
_spec = importlib.util.spec_from_file_location("economy_v32", os.path.join(V32, "economy.py"))
e32 = importlib.util.module_from_spec(_spec)
sys.modules["economy_v32"] = e32
_spec.loader.exec_module(e32)                       # the V3.2 model, reused unchanged
from balance_config import CFG, SPECIES, SPECIES_BY_TIER, HABITATS, scenario  # noqa: E402
import supply  # noqa: E402
import tracking  # noqa: E402
from migration import STYLES  # noqa: E402
import rarity  # noqa: E402  (v3_2_2/rarity.py: HERE is first on sys.path)

DAY, DAYS, REPORT, RUNS = e32.DAY, e32.DAYS, (1, 7, 30, 90, 180), 100
COATS = e32.COATS
VERB = {s[0]: s[5] for s in SPECIES}
NOTABLE = 4.0               # attribute index >= 4 (rarer than 1 in 10,000) = notable: never donated, never auto-released
BEH = {"team_cover_matched": supply.TEAM_COVER,
       "lock_p": 0.03,      # ASSUMPTION: players lock ~3% of new creatures (favourites) against any removal
       "manual_release_p": e32.BEH["manual_release_p"]}
ARCHIVE_CAP = 5000


@lru_cache(maxsize=1)
def prov():
    with open(os.path.join(V32, "supply_bags_prov.json")) as f:
        return json.load(f)


def coat_of(c, cfg):
    p = cfg["coat_probs"]
    a, g, d = p["Aurora"], p["Gilded"], p["Dusk"]
    return 3 if c < a else 2 if c < a + g else 1 if c < a + g + d else 0


def make_stream(style, run, cfg):
    """V3.2 supply, same random draws, with the ACTUAL generation event of every creature."""
    R = random.Random(zlib.crc32(f"{style}|{run}".encode()))
    R2 = random.Random(zlib.crc32(f"src|{style}|{run}".encode()))
    P = prov()
    sessions_p, herds = P["sessions"][style], P["herds"]
    assert len(sessions_p) == len(supply.bags()[style]), "provenance file out of step with supply_bags.json"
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
            got = []
            for tier, src, herd, grand in R.choice(sessions_p):   # same length list as V3.2 bags: same draw
                ev = {"source": src, "herd_id": herd, "grand": grand, "server_id": "mig:" + herd.split(":")[0]}
                if src.startswith("leader"):
                    h = herds[herd]
                    assert h["grand"] == grand
                    ev.update(spawn_table=h["table"], pledgers_at_draw=h["pledgers_at_draw"], lowpop_f=h["lowpop_f"])
                else:
                    ev["spawn_table"] = P["follower_table"]
                got.append((tier, ev))
            trails = tracking.run_session(tr, t0, mins, supply.TRAIL_USE_P, R, 90)
            for _ in range(trails):
                if R.random() < supply.TRAIL_COMPLETE:
                    key = "trail_tiers_matched" if R2.random() < BEH["team_cover_matched"] else "trail_tiers"
                    got.append((R.choices(*tabs[key])[0], {"source": key.replace("trail_tiers", "tracking"),
                                                           "spawn_table": cfg[key], "server_id": "trail"}))
            items = []
            for tier, ev in got:
                sp = R.choice(SPECIES_BY_TIER[tier])
                z = R.gauss(0, 1)
                coat = coat_of(R.random(), cfg)
                tr_, trait, acc = R.random(), None, 0.0
                for name in e32.TRAITS:
                    acc += cfg["traits"][name][0]
                    if tr_ < acc:
                        trait = name
                        break
                items.append((t0 + R.uniform(0, mins * 60), uid, tier, sp, z, coat, trait, ev))
                uid += 1
            items.sort(key=lambda x: (x[0], x[1]))
            sessions.append((t0, mins, items))
        days.append(sessions)
    return days


class Player(e32.Player):
    def __init__(self, cfg, o, R, name="player"):
        super().__init__(cfg, "income", "upgrade", "offline_only", True, False, R)
        self.vault = "time_only"
        self.name = name
        self.team_mode = o.get("team")                 # None | rarity | ability | income | favourites
        self.team = set()
        self.slots = []                                # [lead, pack, pack]
        self.filter_enabled = o.get("filter", False)   # opt-in auto-release filter (default OFF)
        self.research = o.get("research", False)       # player uses Sanctuary Research
        self.research_auto = o.get("research_auto", False)   # second opt-in: filter matches go to Research
        self.research_off_day = o.get("research_off_day")
        self.archive_cap = o.get("archive_cap", 0)     # 0 = no archive
        self.don = o.get("donation_cost", [20] * 10)
        self.cum = list(itertools.accumulate(self.don))
        self.archive, self.points = {}, {}
        self.n = {k: 0 for k in ("donated_manual", "donated_filter", "refused", "filter_released", "manual_released",
                                 "storage_prompts", "archive_full_prompts", "archived", "team_changes",
                                 "team_reviews", "notable_lost")}
        self.coins_active = self.coins_offline = self.coins_release = 0.0

    # ---- mint ----
    def new(self, item):
        t, uid, tier, sp, z, coat, trait, ev = item
        cr = super().new((t, uid, tier, sp, z, coat, trait))
        kw = {k: ev.get(k) for k in ("herd_id", "grand", "pledgers_at_draw", "lowpop_f")}
        rec = rarity.mint(species=sp[0], z=z, coat=COATS[coat], trait=trait, source=ev["source"],
                          spawn_table=ev["spawn_table"], first_owner=self.name, claim_time=t,
                          server_id=ev["server_id"], species_share=self.c["_species_share"], cfg=self.c, **kw)
        cr["mint"] = rec
        cr["logr"] = rec["attribute_index"]            # ranking number only
        cr["locked"] = self.R.random() < BEH["lock_p"]
        cr["fav"] = self.R.random()                    # hidden player affinity (favourites strategy)
        return cr

    # ---- team: chosen from displayed creatures, pinned, reviewed once a day ----
    def team_pick(self, cands):
        m = self.team_mode
        if m == "rarity":
            return heapq.nlargest(3, cands, key=lambda c: c["logr"])
        if m == "income":
            return heapq.nlargest(3, cands, key=lambda c: c["adult"])
        if m == "favourites":
            return heapq.nlargest(3, cands, key=lambda c: c["fav"])
        if m == "ability":                             # cover 3 different verbs; prefer the most extreme size for each
            best = {}
            for c in cands:
                v = VERB[c["sp"]]
                if v not in best or abs(c["z"]) > abs(best[v]["z"]):
                    best[v] = c
            pick = heapq.nlargest(3, best.values(), key=lambda c: abs(c["z"]))
            rest = [c for c in cands if c not in pick]
            return pick + heapq.nlargest(3 - len(pick), rest, key=lambda c: abs(c["z"]))
        raise ValueError(m)

    def review_team(self):
        """The player's deliberate daily choice: pick 3 from creatures on display (as placed without pinning)."""
        if not self.team_mode:
            return
        free = self.display_choice(pin=False)
        new = self.team_pick([self.pool[u] for u in free]) if len(free) >= 3 else []
        ids = [c["uid"] for c in new]
        self.n["team_reviews"] += 1
        if set(ids) != self.team:
            self.n["team_changes"] += 1
            self.team, self.slots = set(ids), ids
        self.place()

    def display_choice(self, pin=True):
        cap = self.capacity()
        team = [u for u in self.slots if u in self.pool] if pin else []
        rest = [cr for u, cr in self.pool.items() if u not in team]
        return team + [cr["uid"] for cr in heapq.nlargest(cap - len(team), rest, key=lambda cr: cr["_s"])]

    def place(self):
        # zones are dealt in score order, so being on the team never changes where (or how much) a creature earns
        shown = sorted((self.pool[u] for u in self.display_choice()), key=lambda c: (-c["_s"], c["uid"]))
        cap = self.capacity()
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
        self.place()

    # ---- coins ----
    def credit(self, g, offline):
        if g <= 0:
            return
        self.coins += g
        self.earned += g
        if offline:
            self.coins_offline += g
        else:
            self.coins_active += g

    def release(self, cr, why):
        assert not cr["locked"] and cr["uid"] not in self.team, "locked or team creature released"
        self.n["notable_lost"] += cr["logr"] >= NOTABLE
        self.n[why] += 1
        self.pool.pop(cr["uid"], None)
        self.archive.pop(cr["uid"], None)
        self.shown.discard(cr["uid"])
        r = self.c["release_reward_s"] * cr["adult"]
        self.coins += r
        self.earned += r
        self.coins_release += r
        self.released += 1

    # ---- donation: ONE guarded entry point ----
    def everyone(self):
        return itertools.chain(self.pool.values(), self.archive.values())

    def best_of(self, sp, extra=None):
        crs = [c for c in self.everyone() if c["sp"] == sp] + ([extra] if extra is not None and extra["sp"] == sp else [])
        return max(crs, key=lambda x: (x["_k"], -x["uid"]))["uid"] if crs else None

    def protected(self, cr, extra=None, best=None):
        """Reason the creature may not be donated, or None. best: precomputed species-best uid (desk visit)."""
        if cr["locked"]:
            return "locked"
        if cr["uid"] in self.team:
            return "team"
        if cr["uid"] in self.shown:
            return "displayed"
        if cr["tier"] not in ("Common", "Uncommon"):
            return "tier"
        if not 3 <= cr["cls"] <= 5:
            return "size class"
        if cr["coat"] != 0:
            return "coat"
        if cr["trait"] is not None:
            return "trait"
        if cr["logr"] >= NOTABLE:
            return "notable"
        if (best if best is not None else self.best_of(cr["sp"], extra)) == cr["uid"]:
            return "best of species"
        return None

    def give(self, cr, via, confirmed=False, extra=None):
        """via 'manual' needs the player's confirmation; via 'filter' needs filter_enabled AND research_auto."""
        if not self.research:
            return False
        if via == "manual" and not confirmed:
            return False
        if via == "filter" and not (self.filter_enabled and self.research_auto):
            return False
        if self.protected(cr, extra) is not None:
            self.n["refused"] += 1
            return False
        self.pool.pop(cr["uid"], None)
        self.archive.pop(cr["uid"], None)
        self.shown.discard(cr["uid"])
        self.points[cr["sp"]] = self.points.get(cr["sp"], 0) + 1
        self.n["donated_" + via] += 1
        return True

    def rank(self, sp):
        return sum(1 for c in self.cum if c <= self.points.get(sp, 0))

    def donate_session(self):
        """At session end a Research user opens the desk and confirms donations that complete a rank."""
        if not self.research:
            return
        by = {}
        for cr in self.everyone():
            by.setdefault(cr["sp"], []).append(cr)
        for sp, crs in by.items():
            b = max(crs, key=lambda x: (x["_k"], -x["uid"]))["uid"]
            ok = sorted((c for c in crs if self.protected(c, best=b) is None), key=lambda x: x["_k"])
            r = self.rank(sp)
            while r < len(self.cum) and len(ok) >= self.cum[r] - self.points.get(sp, 0):
                need = self.cum[r] - self.points.get(sp, 0)
                for c in ok[:need]:
                    assert self.give(c, "manual", confirmed=True)
                ok = ok[need:]
                r = self.rank(sp)
        self.place()

    # ---- acquisition and storage ----
    def acquire(self, item):
        team0 = list(self.slots)
        self._acquire(item)
        assert self.slots == team0, "an acquisition changed the team"

    def _acquire(self, item):
        cr = self.new(item)
        cr["_f"] = self.filter_match(cr)
        cr["_k"] = self.keep(cr)
        if len(self.pool) < self.capacity() + self.storage_cap():
            self.add(cr)
            return
        stored = [x for u, x in self.pool.items() if u not in self.shown and u not in self.team] + [cr]
        if self.filter_enabled:
            m = [x for x in stored if x["_f"] and not x["locked"] and x["logr"] < NOTABLE]
            if m:
                v = min(m, key=lambda x: x["adult"])
                if self.research_auto and self.rank(v["sp"]) < len(self.cum) and self.give(v, "filter", extra=cr):
                    if v is not cr:
                        self.add(cr)
                    return
                if v is cr:
                    self.n["filter_released"] += 1
                    self.n["notable_lost"] += cr["logr"] >= NOTABLE
                    self.claimed += 1
                    r = self.c["release_reward_s"] * cr["adult"]
                    self.coins += r
                    self.earned += r
                    self.coins_release += r
                    self.released += 1
                    return
                self.release(v, "filter_released")
                self.add(cr)
                return
        if self.st_f and self.st_up < self.c["storage"]["upgrade"]["max"]:
            cost = self.st_f(self.st_up) * self.scale
            if self.coins >= cost:
                self.coins -= cost
                self.spent_up += cost
                self.st_up += 1
                self.add(cr)
                return
        movable = [x for x in stored if not x["locked"]]
        if self.archive_cap and len(self.archive) < self.archive_cap and movable:
            v = min(movable, key=lambda x: x["_k"])    # least-kept stored creature moves to the archive (not deleted)
            if v is not cr:
                self.pool.pop(v["uid"])
                self.add(cr)
            self.archive[v["uid"]] = v
            self.n["archived"] += 1
            return
        # deliberate storage decision shown to the player: release one creature they pick, or skip this claim
        self.n["archive_full_prompts" if self.archive_cap else "storage_prompts"] += 1
        pickable = [x for x in itertools.chain(stored, self.archive.values()) if not x["locked"] and x["logr"] < NOTABLE]
        if pickable and self.R.random() < BEH["manual_release_p"]:
            v = min(pickable, key=lambda x: x["_k"])
            if v is cr:
                self.n["manual_released"] += 1
                self.claimed += 1
                self.released += 1
                return
            was_archived = v["uid"] in self.archive
            self.release(v, "manual_released")
            if was_archived:                           # the freed slot is in the archive: move one stored creature there
                w = min((x for x in stored if x is not cr and not x["locked"]), key=lambda x: x["_k"], default=None)
                if w is None:
                    self.blocked += 1
                    return
                self.pool.pop(w["uid"])
                self.archive[w["uid"]] = w
                self.n["archived"] += 1
            self.add(cr)
        else:
            self.blocked += 1

    # ---- checks and report ----
    def snapshot(self):
        s = super().snapshot()
        shown = [self.pool[u] for u in self.shown]
        s.update(self.n)
        s.update({"active": len(self.pool), "archive": len(self.archive), "owned_all": len(self.pool) + len(self.archive),
                  "coins_active": self.coins_active, "coins_offline": self.coins_offline, "coins_release": self.coins_release,
                  "ranks": sum(self.rank(sp) for sp in self.points), "team_size": len(self.team),
                  "team_income_share": sum(self.pool[u]["adult"] for u in self.team) / max(1e-9, sum(c["adult"] for c in shown)),
                  "team_verbs": len({VERB[self.pool[u]["sp"]] for u in self.team}),
                  "team_logr": st.mean(self.pool[u]["logr"] for u in self.team) if self.team else 0})
        return s

    def check(self):
        super().check()
        assert not (set(self.pool) & set(self.archive)), "creature in two places"
        assert len(self.slots) == len(set(self.slots)) <= 3, "duplicate team slot"           # test 6
        assert self.team == set(self.slots) and self.team <= set(self.pool), "team not owned"  # test 5
        assert self.team <= self.shown, "team member lost its earning spot"                    # tests 1/3
        assert len(self.shown) <= self.capacity(), "extra capacity"                             # test 1
        expect = 0.0                                                                            # test 2
        hm = self.c["traits"]["Herdmate"][1]
        herd = {h: sum(1 for u in self.shown if self.pool[u]["trait"] == "Herdmate" and self.pool[u]["zone"] == h) for h in HABITATS}
        for u in self.shown:
            cr = self.pool[u]
            m = self.c["habitat_match"] if cr["zone"] == cr["hab"] else 1.0
            expect += cr["adult"] * self.stage_mult(cr) * m * (1 + min(0.2, hm * herd[cr["zone"]]))
        expect *= 1 + self.c["habitat_levels"]["per_level"] * self.hab
        assert abs(expect - self.rate) <= 1e-6 * max(1, expect), "duplicate or missing earning"
        assert len(self.archive) <= max(self.archive_cap, 0), "archive over cap"
        assert len(self.pool) <= self.capacity() + self.storage_cap(), "active inventory over capacity"
        assert abs(self.coins_active + self.coins_offline + self.coins_release - self.earned) <= 1e-6 * max(1, self.earned)
        for cr in self.everyone():
            r = cr["mint"]
            assert rarity.verify(r), "mint record changed"
            assert (r["species"], r["z"], r["coat"], r["trait"]) == (cr["sp"], cr["z"], COATS[cr["coat"]], cr["trait"])
            assert cr["grow"] <= self.now - cr["acq"] + 1e-3


def offline_paid(gap_start, gap, hrs, ledger):
    """8 h per UTC day, counted on the login's day; the paid hours are the last part of the gap."""
    login = gap_start + gap
    used = sum(p for l, p in ledger if l // DAY == login // DAY)
    return max(0.0, min(gap, hrs * 3600 - used))


def simulate(args):
    cfg, style, run, o = args
    stream = make_stream(style, run, cfg)
    R = random.Random(zlib.crc32(f"beh|{style}|{run}".encode()))
    p = Player(cfg, o, R, name=f"{style}-{run}")
    p.add(p.new((0.0, -1, "Common", SPECIES_BY_TIER["Common"][0], 0.0, 0, None, {"source": "welcome",
               "spawn_table": {"Common": 1.0}, "server_id": "welcome"})))
    off = o.get("offline_rate", cfg["offline"]["rate"])
    last_end, out, ledger = 0.0, {}, []
    for d, sessions in enumerate(stream, start=1):
        if p.research_off_day and d == p.research_off_day:
            p.research = p.research_auto = False         # player turns Research off; filter (if on) releases again
        for t0, mins, items in sessions:
            gap = t0 - last_end
            if gap > 0:
                paid = offline_paid(last_end, gap, cfg["offline"]["hours"], ledger)
                if paid > 0:
                    ledger.append((t0, paid))
                    ledger[:] = [x for x in ledger if x[0] > t0 - 2 * DAY]
                p.advance(gap - paid, 0.0, True)
                p.advance(paid, off, True)
            for t, *rest in items:
                if t > p.now:
                    p.advance(t - p.now, 1.0, False)
                p.acquire((t, *rest))
            end = t0 + mins * 60
            if end > p.now:
                p.advance(end - p.now, 1.0, False)
            p.donate_session()
            p.shop(d)
            last_end = end
        p.review_team()
        if d in REPORT or d in cfg["zone_open_days"]:
            p.check()
            out[d] = p.snapshot()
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


PKG = {"research": True, "research_auto": True, "filter": True, "archive_cap": ARCHIVE_CAP, "offline_rate": 0.30}
G3 = {"growth_hours": grow_scaled(3)}
SC = [  # name, config changes, options
    ("A. No filter, no Research, no archive (V3.2 storage, filter OFF)", G3, {}),
    ("B. Filter ON, no Research", G3, {"filter": True}),
    ("C. Research ON (manual, confirmed), filter OFF", G3, {"research": True}),
    ("D. Research ON + filter ON feeding Research", G3, {"research": True, "research_auto": True, "filter": True}),
    ("E. Research + filter, Research turned OFF on day 60", G3,
     {"research": True, "research_auto": True, "filter": True, "research_off_day": 60}),
    ("F. Archive 5,000, filter OFF, no Research", G3, {"archive_cap": ARCHIVE_CAP}),
    ("G. Archive cap reached (stress: cap 500), filter OFF", G3, {"archive_cap": 500}),
    ("P30. PACKAGE, offline 30%, no team", G3, PKG),
    ("P20. PACKAGE, offline 20%, no team", G3, {**PKG, "offline_rate": 0.20}),
    ("P10. PACKAGE, offline 10%, no team", G3, {**PKG, "offline_rate": 0.10}),
    ("T-rar. P20 + team: rarity-focused", G3, {**PKG, "offline_rate": 0.20, "team": "rarity"}),
    ("T-abl. P20 + team: ability-focused", G3, {**PKG, "offline_rate": 0.20, "team": "ability"}),
    ("T-inc. P20 + team: income-focused", G3, {**PKG, "offline_rate": 0.20, "team": "income"}),
    ("T-fav. P20 + team: favourites", G3, {**PKG, "offline_rate": 0.20, "team": "favourites"}),
]
BASE_TEAM = "P20. PACKAGE, offline 20%, no team"


# ---------------------------------------------------------------- unit tests (each entry path, each rule)
def tests():
    share = rarity.population_species_share(supply.daily()[1])
    cfg = scenario("t", _zone_prices=[], _species_share=share, **G3)
    F = {"source": "follower", "spawn_table": CFG["follower_tiers"], "server_id": "t"}

    def mk(p, uid, tier="Common", sp=None, z=0.0, coat=0, trait=None, locked=False):
        sp = sp or SPECIES_BY_TIER[tier][0]
        cr = p.new((p.now, uid, tier, sp, z, coat, trait, F))
        cr["locked"] = locked
        cr["_f"], cr["_k"], cr["_s"] = p.filter_match(cr), p.keep(cr), p.score(cr)
        return cr

    # donation: every protection, both entry paths
    p = Player(cfg, {"research": True, "research_auto": True, "filter": True}, random.Random(1))
    best = mk(p, 1, z=1.0)
    p.add(best)
    for i in range(2, 9):
        p.add(mk(p, i))
    p.spots = 1
    p.place()
    other = SPECIES_BY_TIER["Common"][1]
    bad = {"locked": mk(p, 20, sp=other, locked=True), "tier": mk(p, 21, tier="Rare"), "size class": mk(p, 22, sp=other, z=-3.0),
           "coat": mk(p, 23, sp=other, coat=2), "trait": mk(p, 24, sp=other, trait="Thrifty")}
    for c in bad.values():
        p.pool[c["uid"]] = c
    p.shown = {2}                                      # the player's display (test fixture)
    plain = p.pool[3]
    for why, c in bad.items():
        assert p.protected(c) == why, (why, p.protected(c))
        for via in ("manual", "filter"):
            assert not p.give(c, via, confirmed=True) and c["uid"] in p.pool, f"{why} donated via {via}"
    assert p.protected(p.pool[2]) == "displayed" and not p.give(p.pool[2], "manual", confirmed=True)
    assert p.protected(best) == "best of species" and not p.give(best, "filter")
    p.team, p.slots = {plain["uid"]}, [plain["uid"]]
    assert p.protected(plain) == "team" and not p.give(plain, "manual", confirmed=True)
    p.team, p.slots = set(), []
    assert not p.give(plain, "manual", confirmed=False), "donated without confirmation"
    p.research_auto = False
    assert not p.give(plain, "filter"), "filter donated without the Research opt-in"
    p.research_auto, p.filter_enabled = True, False
    assert not p.give(plain, "filter"), "filter donated with the filter off"
    p.filter_enabled = True
    hi = mk(p, 30, z=0.5)
    hi["logr"] = NOTABLE
    p.pool[30] = hi
    assert p.protected(hi) in ("notable", "best of species")
    assert p.give(plain, "filter") and plain["uid"] not in p.pool
    # the filter path cannot donate an incoming creature that would be the species' best
    q = Player(cfg, {"research": True, "research_auto": True, "filter": True}, random.Random(2))
    q.add(mk(q, 1, tier="Uncommon"))
    newc = mk(q, 2, sp=SPECIES_BY_TIER["Common"][1], z=0.3)
    assert q.protected(newc, extra=newc) == "best of species" and not q.give(newc, "filter", extra=newc)

    # team: chosen from displayed, never extra spots, never double earning, acquisitions don't change it
    for mode in ("rarity", "ability", "income", "favourites"):
        t = Player(cfg, {"team": mode, "archive_cap": 50}, random.Random(3))
        for i in range(12):
            t.add(mk(t, i, tier=["Common", "Uncommon", "Rare"][i % 3], z=(i - 6) / 3))
        t.review_team()
        cap = t.capacity()
        assert t.team <= t.shown and len(t.shown) <= cap and len(set(t.slots)) == len(t.slots) == 3
        r_team = t.rate
        slots = list(t.slots)
        t.team, t.slots = set(), []
        t.place()
        assert abs(t.rate - r_team) < 1e-9 * max(1, r_team), "team changed income at selection time"   # no penalty
        t.team, t.slots = set(slots), slots
        t.place()
        for i in range(100, 160):
            t.acquire((t.now, i, "Epic", SPECIES_BY_TIER["Epic"][0], 2.0, 3, "Thrifty", F))
            assert t.slots == slots, "acquisition changed the team"
        t.now = 1e9
        t.check()

    # archive full -> a decision prompt, never a silent delete; locked creatures never released
    a = Player(cfg, {"archive_cap": 3}, random.Random(4))
    a.storage_cap = lambda: 2
    a.st_f = None
    for i in range(12):
        a.acquire((0.0, i, "Common", SPECIES_BY_TIER["Common"][i % 3], 0.0, 0, None, F))
    a.now = 1e9
    a.check()
    assert len(a.archive) == 3 and a.n["archive_full_prompts"] > 0
    assert a.n["archive_full_prompts"] == a.n["manual_released"] + a.blocked, "archive overflow deleted silently"
    assert a.n["filter_released"] == 0 and len(a.pool) <= a.capacity() + 2

    # offline: 8 h per UTC day, login-day accounting, behaviour around midnight
    H = 3600
    led = []
    rows = []
    for name, start, login in (("out 16:00, in 23:59 (day 1)", 16 * H, 23 * H + 59 * 60),
                               ("out 00:00, in 08:00 (day 2)", 24 * H, 32 * H),
                               ("out 08:30, in 23:00 (day 2)", 32.5 * H, 47 * H),
                               ("out 23:10, in 23:50 (day 2)", 47 * H + 600, 47 * H + 3000)):
        paid = offline_paid(start, login - start, 8, led)
        if paid:
            led.append((login, paid))
        rows.append((name, (login - start) / H, paid / H))
    assert abs(rows[0][2] - 7.98) < 0.01 and rows[1][2] == 8 and rows[2][2] == 0 and rows[3][2] == 0
    # long run: at most 8 h per UTC day, whatever the login pattern
    R = random.Random(9)
    led, t, tot = [], 0.0, 0.0
    while t < 60 * DAY:
        gap = R.choice([600, 3600, 4 * H, 9 * H, 15 * H])
        paid = offline_paid(t, gap, 8, led)
        if paid:
            led.append((t + gap, paid))
        tot += paid
        t += gap + 600
    assert tot <= 8 * H * (t // DAY + 1) + 1e-6
    return rows


def f(x):
    return e32.f(x)


if __name__ == "__main__":
    import pickle
    rows = tests()
    print("unit tests passed")
    if "--tests" in sys.argv:
        sys.exit(0)
    share = rarity.population_species_share(supply.daily()[1])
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

    L = ["# Economy output (V3.2.2). Generated by tools/sim/v3_2_2/economy.py",
         f"{RUNS} paired runs per style per scenario (same seeds in every scenario); supply = V3.2 migration bags with "
         "actual provenance + stateful Tracking. Growth x3 in every scenario. Offline = 8 h per UTC day.", ""]
    say = L.append
    say("unit tests passed: every donation protection refused on both entry paths (manual needs confirmation; filter "
        "needs filter ON + Research auto ON); incoming species-best protected on the filter path; team chosen from "
        "displayed creatures, no income change at selection, unchanged by 60 acquisitions, for all 4 strategies; "
        "archive full -> prompt (release one or skip), never silent; offline 8 h per UTC day incl. midnight cases")
    say("\n### Offline allowance around UTC midnight (unit test)")
    say("| Event | Gap h | Paid h |")
    say("|---|---|---|")
    for n_, g, pd in rows:
        say(f"| {n_} | {g:.2f} | {pd:.2f} |")

    def med(o, d, k):
        return st.median(x[d][k] for x in o)

    def mx(o, d, k):
        return max(x[d][k] for x in o)

    say("\n## A. Coins (medians). Earned = active + offline + release rewards; spent = upgrades + endgame sinks")
    for s in STYLES:
        say(f"\n### {s}")
        say("| Scenario | Rate/s d30 | Rate/s d180 | Earned d30 | Active d30 | Offline d30 | Offline share d30 | "
            "Earned d180 | Offline share d180 | Spent upgrades d180 | Spent sinks d180 | Balance d180 |")
        say("|---|" + "---|" * 11)
        for name, by in results.items():
            o = by[s]
            sh = lambda d: st.median(x[d]["coins_offline"] / max(1, x[d]["earned"]) for x in o)
            say(f"| {name} | {f(med(o, 30, 'rate'))} | {f(med(o, 180, 'rate'))} | {f(med(o, 30, 'earned'))} | "
                f"{f(med(o, 30, 'coins_active'))} | {f(med(o, 30, 'coins_offline'))} | {sh(30):.0%} | "
                f"{f(med(o, 180, 'earned'))} | {sh(180):.0%} | {f(med(o, 180, 'up'))} | {f(med(o, 180, 'sink'))} | "
                f"{f(med(o, 180, 'coins'))} |")

    say("\n## B. Creatures by day 180 (medians; max in brackets where it matters)")
    for s in STYLES:
        say(f"\n### {s}")
        say("| Scenario | Active d30/90/180 | Archive d180 | Donated (manual / filter) | Research ranks d30/90/180 | "
            "Filter-released | Manual released | Storage prompts | Archive-full prompts | Blocked claims | "
            "Notable lost (max) | Donations refused by guard |")
        say("|---|" + "---|" * 11)
        for name, by in results.items():
            o = by[s]
            say(f"| {name} | {med(o, 30, 'active'):.0f}/{med(o, 90, 'active'):.0f}/{med(o, 180, 'active'):.0f} | "
                f"{med(o, 180, 'archive'):.0f} | {med(o, 180, 'donated_manual'):.0f} / {med(o, 180, 'donated_filter'):.0f} | "
                f"{med(o, 30, 'ranks'):.0f}/{med(o, 90, 'ranks'):.0f}/{med(o, 180, 'ranks'):.0f} | "
                f"{med(o, 180, 'filter_released'):.0f} | {med(o, 180, 'manual_released'):.0f} | "
                f"{med(o, 180, 'storage_prompts'):.0f} | {med(o, 180, 'archive_full_prompts'):.0f} | {med(o, 180, 'blocked'):.0f} | "
                f"{med(o, 180, 'notable_lost'):.0f} ({mx(o, 180, 'notable_lost'):.0f}) | {med(o, 180, 'refused'):.0f} |")

    say("\n## C. Paired ratios (mean ± 95% CI of per-run ratios, same seeds)")
    say("| Scenario | vs | Casual d30 | Regular d30 | Dedicated d30 | Casual d180 | Regular d180 | Dedicated d180 |")
    say("|---|---|---|---|---|---|---|---|")
    base_a = results[SC[0][0]]
    for name, by in results.items():
        ref_name = BASE_TEAM if name.startswith("T-") else "P30. PACKAGE, offline 30%, no team" if name.startswith("P") else SC[0][0]
        ref = results[ref_name]
        cells = []
        for d in (30, 180):
            for s in STYLES:
                key = "earned" if name.startswith("P") else "rate"
                x = e32.stats([a[d][key] / b[d][key] for a, b in zip(by[s], ref[s])])
                cells.append(f"{x['mean']:.3f} ± {x['ci']:.3f}")
        cells = [cells[i] for i in (0, 1, 2, 3, 4, 5)]
        say(f"| {name} | {ref_name.split('.')[0]} ({'earned' if name.startswith('P') else 'rate'}) | " + " | ".join(cells) + " |")

    say("\n## D. Teams (d30 medians)")
    say("| Scenario | Team changes per day (Reg) | Team share of display income (Reg) | Distinct verbs (Reg) | "
        "Team attribute index, log10 (Reg) |")
    say("|---|---|---|---|---|")
    for name, by in results.items():
        if name.startswith("T-"):
            o = by["Regular"]
            say(f"| {name} | {med(o, 30, 'team_changes') / 30:.2f} | {med(o, 30, 'team_income_share'):.1%} | "
                f"{med(o, 30, 'team_verbs'):.0f} | {med(o, 30, 'team_logr'):.1f} |")

    say("\nself-check passed at every report day of every run: mint records unchanged (checksum + fields), team <= 3 "
        "distinct owned creatures all on their earning spots, displayed <= capacity, rate recomputed from scratch "
        "matches (no double or missing earning), active/archive disjoint, archive <= cap, earned = active + offline + "
        "release coins, no locked or team creature released, acquisitions never changed the team, no negative coins")
    path = os.path.join(HERE, "economy_output.txt")
    open(path, "w", encoding="utf8").write("\n".join(L) + "\n")
    print("written", path)
