"""Economy review v3: corrects economy_review_v2.py (kept as the v2 record) and tests v3 sinks.

Corrections vs v2 (see docs/08_HANDOFF/ECONOMY_SIMULATION_AUDIT_V3.md):
  1. herds on a global 360 s clock; sessions start at random times; Grand = every 5th slot (:00, :30)
  2. Tracking supply (1 charge / 12 min, 1 banked, +1 free first track per day, 80% used)
  3. Leader by PLEDGE (v3 replaces Trust): pledgers give up their Follower pick; winner drawn by Bond
  4. server population sampled per session; Epic/Legendary Leader weights x P/6 below 6 players
  5. Straggler: every eligible non-winner gets a Follower; pledgers who lose get the lowest leftovers
  6. storage: 150 slots beyond the displayed spots; overflow is released for 90 s of base income
  7-10. supply, income, upgrade prices and balances all recomputed from the above
Sinks compared:
  * cosmetic spending: none / low / moderate / high share of coins above 3 h of income, per day
  * v3 "Sanctuary Vault": passive income stops while banked coins >= VAULT_HOURS of income
  * v3 companion training: optional per-creature training levels (renewable as new companions arrive)
All behaviour parameters are ASSUMPTIONS, listed in the doc.

Run:  python tools/sim/economy_review_v3.py
"""
import random
from bisect import bisect
from itertools import accumulate

import numpy as np

R = random.Random(23)   # stdlib RNG for the hot per-creature draws (numpy per-call overhead is ~10x)


def draw(cum):
    return min(bisect(cum, R.random() * cum[-1]), len(cum) - 1)
DAYS_REPORT = (1, 7, 30, 90, 180)
STYLES = {"Casual": (1, 20), "Regular": (2, 30), "Dedicated": (3, 60)}  # sessions/day, minutes each
RUNS = 12
CYCLE, WIN = 360, 178
POP = ([3, 4, 5, 6, 7, 8], [.05, .10, .15, .20, .20, .30])  # ASSUMPTION: players per server
POP_C = list(accumulate(POP[1]))
OTHER_PLEDGE, OTHER_BOND = 0.35, 1.75                          # ASSUMPTION: other players' behaviour
TRACK_REGEN_MIN, TRACK_BANK, TRACK_USE = 12, 1, 0.8
STORAGE = 150
OFFLINE_HOURS = 12   # v3: 30% for 12 h for everyone (Long Rest no longer sold)

FOLLOWER = (["Common", "Uncommon", "Rare"], [.62, .30, .08])
TRACK = (["Common", "Uncommon", "Rare"], [.70, .25, .05])
LEADER = {False: {"Rare": .78, "Epic": .20, "Legendary": .02}, True: {"Epic": .88, "Legendary": .12}}
BASE = {"Common": 1, "Uncommon": 2, "Rare": 4, "Epic": 8, "Legendary": 15}
TIER_I = {"Common": 0, "Uncommon": 1, "Rare": 2, "Epic": 3, "Legendary": 4}
SIZE_P = [1e-4, 9e-4, 9e-3, .14, .70, .14, 9e-3, 9e-4, 1e-4]
SIZE_M = [2, 1.6, 1.3, 1.05, 1, 1.05, 1.3, 1.6, 2]
COAT_P, COAT_M = [.97225, .025, .0025, .00025], [1, 1.3, 1.6, 2]
SPOTS_MAX, HAB_MAX, HAB_STEP = 24, 20, .10
spot_cost = lambda n: 750 * (n - 6) ** 3.0     # x1.5 vs first v3 run: 12 h offline ran progression out by day 23-56
hab_cost = lambda L: 2250 * L ** 3.6
ZONE_DAYS, ZONE_HOURS = (30, 60, 90, 120, 150), 8   # each zone ~8 h of median Regular income on release
TRAIN_SLOTS, TRAIN_MAX = 3, 10
train_cost = lambda tier, L: 4000 * (1 + TIER_I[tier]) * L ** 2.5
COSMETIC = {"none": 0.0, "low": 0.10, "moderate": 0.30, "high": 0.60}
KEEP_HOURS, VAULT_HOURS = 3, 24   # vault must hold more than the dearest goal, or it blocks progress


SIZE_C, COAT_C = list(accumulate(SIZE_P)), list(accumulate(COAT_P))


def tier_pick(table):
    names, p = table
    return names[draw(list(accumulate(p)))]


def new_creature(tier):
    inc = BASE[tier] * SIZE_M[draw(SIZE_C)] * COAT_M[draw(COAT_C)]
    return {"tier": tier, "inc": inc * (1.2 if R.random() < .1 else 1), "age": 0.0, "train": 0}


def leader_tier(grand, pop):
    t = dict(LEADER[grand])
    if pop < 6:
        for k in ("Epic", "Legendary"):
            if k in t:
                t[k] *= pop / 6
    names = list(t)
    return names[draw(list(accumulate(t[k] for k in names)))]


def herds_in_session(minutes):
    """(slot index) of herds the player is eligible for: present >= 60 s inside [s, s+178]."""
    t0 = R.uniform(0, 3600)
    t1 = t0 + minutes * 60
    out = []
    s = np.floor((t0 - WIN) / CYCLE) * CYCLE
    while s < t1:
        if min(t1, s + WIN) - max(t0, s) >= 60:
            out.append(int(s // CYCLE))
        s += CYCLE
    return out


def herd(me, stats):
    """One herd. Returns the creatures the tracked player receives."""
    pop = POP[0][draw(POP_C)]
    grand = me["slot"] % 5 == 0
    followers = sorted((new_creature(tier_pick(FOLLOWER)) for _ in range(10)), key=lambda c: -c["inc"])
    pledge = grand or me["bond"] >= 2.0          # player heuristic (ASSUMPTION)
    others = sum(R.random() < OTHER_PLEDGE for _ in range(pop - 1))
    pickers = (pop - 1 - others) + (0 if pledge else 1)
    if not pledge:
        got = followers[R.randrange(pickers)]  # random pick order among pickers
        stats["follow"].append(got["inc"])
        return [got]
    leftovers = followers[pickers:]              # lowest-value leftovers go to losing pledgers
    if R.random() < me["bond"] / (me["bond"] + others * OTHER_BOND):
        me["bond"] = 1.0
        got = new_creature(leader_tier(grand, pop))
        stats["pledge"].append(got["inc"])
        return [got]
    me["bond"] = min(3.0, me["bond"] + .25)
    got = leftovers[-1 - R.randrange(min(len(leftovers), others + 1))]
    stats["pledge"].append(got["inc"])
    return [got]


def simulate(minutes_per_session, sessions, cosmetic, vault, training, zone_price, stats):
    me = {"bond": 1.0, "slot": 0}
    coins, spots, hab, zones = 0.0, 6, 0, 0
    held = [new_creature("Common")]              # Welcome Stray
    spent_cos = spent_train = lost_vault = 0.0
    log, maxed = {}, None

    def ips():
        s = sum(c["inc"] * (.5 if c["age"] < .5 else 1.25 if c["age"] > 10 else 1.0) for c in held[:spots + 4 * zones])
        return s * (1 + HAB_STEP * hab) * (1.2 + .05 * zones)

    def earn(seconds, rate):
        nonlocal coins, lost_vault
        gain = rate * seconds
        if vault:
            room = max(0.0, VAULT_HOURS * 3600 * rate - coins)
            lost_vault += max(0.0, gain - room)
            gain = min(gain, room)
        coins += gain

    for day in range(1, max(DAYS_REPORT) + 1):
        for i in range(sessions):
            tracks = TRACK_USE * (TRACK_BANK + minutes_per_session / TRACK_REGEN_MIN + (1 if i == 0 else 0))
            n_tracks = int(tracks) + (R.random() < tracks % 1)
            got = [new_creature(tier_pick(TRACK)) for _ in range(n_tracks)]
            for slot in herds_in_session(minutes_per_session):
                me["slot"] = slot
                got += herd(me, stats)
            stats["claims"] += len(got)
            held.extend(got)
            held.sort(key=lambda c: -c["inc"])
            cap = spots + 4 * zones + STORAGE
            while len(held) > cap:
                c = held.pop()
                coins += BASE[c["tier"]] * 90
                stats["released"] += 1
            earn(minutes_per_session * 60, ips())
        offline = min(OFFLINE_HOURS, 24 - sessions * minutes_per_session / 60)
        earn(.3 * offline * 3600, ips())
        for c in held[:spots + 4 * zones]:
            c["age"] += sessions * minutes_per_session / 60 + offline
        zones_open = sum(d <= day for d in ZONE_DAYS)
        while True:                                   # progression upgrades first, cheapest first
            opts = []
            if spots < SPOTS_MAX: opts.append((spot_cost(spots + 1), "spot"))
            if hab < HAB_MAX: opts.append((hab_cost(hab + 1), "hab"))
            if zones < zones_open: opts.append((zone_price[zones], "zone"))
            if not opts: break
            cost, kind = min(opts)
            if cost > coins: break
            coins -= cost
            spots, hab, zones = spots + (kind == "spot"), hab + (kind == "hab"), zones + (kind == "zone")
        rate = ips()
        if training:                                  # train the top 3 creatures (companions)
            while True:
                comp = [c for c in held[:TRAIN_SLOTS] if c["train"] < TRAIN_MAX]
                if not comp: break
                c = min(comp, key=lambda c: train_cost(c["tier"], c["train"] + 1))
                cost = train_cost(c["tier"], c["train"] + 1)
                if coins - cost < KEEP_HOURS * 3600 * rate: break
                coins -= cost; spent_train += cost; c["train"] += 1
        excess = coins - KEEP_HOURS * 3600 * rate
        if excess > 0 and COSMETIC[cosmetic]:
            coins -= excess * COSMETIC[cosmetic]; spent_cos += excess * COSMETIC[cosmetic]
        if maxed is None and spots == SPOTS_MAX and hab == HAB_MAX:
            maxed = day
        if day in DAYS_REPORT:
            log[day] = (spots + 4 * zones, hab, rate, coins, coins / max(rate, 1e-9) / 3600,
                        spent_cos, spent_train, lost_vault)
    log["maxed"] = maxed or 999
    return log


def zone_prices(sessions, minutes):
    stats = {"follow": [], "pledge": [], "claims": 0, "released": 0}
    probe = [simulate(minutes, sessions, "none", False, False, [9e99] * 5, stats) for _ in range(4)]
    out = []
    for i, d in enumerate(ZONE_DAYS):
        day = max(x for x in DAYS_REPORT if x <= d)
        out.append(ZONE_HOURS * 3600 * np.median([p[day][2] for p in probe]))
    return out


def table(title, cosmetic, vault, training, zp, days=DAYS_REPORT):
    print(f"\n### {title}")
    print("| Style | Day | Spots | Habitat | Income/s | Banked | Banked (h of income) | Cosmetics spent | Training spent |")
    print("|---|---|---|---|---|---|---|---|---|")
    res = {}
    for style, (sessions, mins) in STYLES.items():
        stats = {"follow": [], "pledge": [], "claims": 0, "released": 0}
        runs = [simulate(mins, sessions, cosmetic, vault, training, zp, stats) for _ in range(RUNS)]
        res[(style, "maxed")] = np.median([r["maxed"] for r in runs])
        res[(style, "stats")] = stats
        for d in days:
            v = np.median([r[d] for r in runs], axis=0)
            res[(style, d)] = v
            print(f"| {style} | {d} | {v[0]:.0f} | {v[1]:.0f} | {v[2]:,.0f} | {v[3]:,.0f} | {v[4]:,.1f} | {v[5]:,.0f} | {v[6]:,.0f} |")
    return res


if __name__ == "__main__":
    zp = zone_prices(*STYLES["Regular"])
    print("zone prices:", ", ".join(f"{p:,.0f}" for p in zp))
    base = table("A. Upgrades only, no cosmetics, no vault, no training (worst case)", "none", False, False, zp)
    for c in ("low", "moderate", "high"):
        table(f"B. Cosmetic spending: {c} ({COSMETIC[c]:.0%} of excess per day)", c, False, False, zp, (30, 90, 180))
    train = table("C. + companion training, no cosmetics", "none", False, True, zp)
    vault = table("D. + training + 24 h Vault, no cosmetics (recommended)", "none", True, True, zp)

    print("\n### Supply and Leader decision (from run A)")
    for s in STYLES:
        st = base[(s, "stats")]
        days = RUNS * max(DAYS_REPORT)
        print(f"  {s}: {st['claims'] / days:.1f} creatures/day, released {st['released'] / days:.1f}/day; "
              f"mean income of creature from Follow {np.mean(st['follow']):.2f}/s vs Pledge {np.mean(st['pledge']):.2f}/s "
              f"(pledge share {len(st['pledge']) / (len(st['pledge']) + len(st['follow'])):.0%})")
    print("  day spots+habitat run out (999 = not in 180 days): " +
          ", ".join(f"{s} {base[(s, 'maxed')]:.0f}" for s in STYLES))
    for s in STYLES:
        v = vault[(s, 180)]
        print(f"  Vault {s}: income lost to a full vault by day 180 = {v[7]:,.0f} coins")

    # self-checks
    assert all(vault[(s, d)][4] <= VAULT_HOURS + 6 for s in STYLES for d in DAYS_REPORT), "vault must bound balances"
    assert base[("Dedicated", 180)][4] > vault[("Dedicated", 180)][4]
    gap = base[("Dedicated", 30)][2] / base[("Casual", 30)][2]
    assert 1.3 < gap < 6, gap
    st = base[("Regular", "stats")]
    ratio = np.mean(st["pledge"]) / np.mean(st["follow"])
    assert 0.5 < ratio < 4, ratio
    assert vault[("Casual", 180)][0] == 44, "vault blocks a casual player from buying zones"
    print(f"\ndedicated/casual income gap at day 30: {gap:.1f}x; pledge/follow value ratio (Regular): {ratio:.2f}")
    print("self-check passed")
