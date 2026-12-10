"""Economy review v2: compares the v1 economy (ECONOMY.md) with a v2 proposal over 1-180 days.

v1 is reproduced from economy_sim.py (which stays unchanged). v2 = PROPOSAL in
docs/08_HANDOFF/ECONOMY_REVIEW_V2.md; change both together.

What v2 changes and why (details in the doc):
  * flatter income tiers and multipliers: rarity drives trade/status value, not runaway income
  * habitat levels +10% each, cap 20 (v1: +12%, cap 25 but costs reach 29 billion)
  * coin goals priced against the player's own income ("hours of income"), via three sink families:
    sanctuary capacity, habitat zones that arrive with content updates, and a cosmetic decor catalog
  * growth (Young/Adult/Elder) and offline income included; v1 assumed Adults only
Metrics: income/s, coins banked, and banked coins in hours of income (inflation check).

Run:  python tools/sim/economy_review_v2.py
"""
import numpy as np

rng = np.random.default_rng(11)
DAYS_REPORT = (1, 7, 30, 90, 180)
STYLES = {"Casual": 20, "Regular": 60, "Dedicated": 180}  # active minutes/day
RUNS = 20

FOLLOWER = {"Common": .62, "Uncommon": .30, "Rare": .08}
LEADER_NORMAL = {"Rare": .78, "Epic": .20, "Legendary": .02}
LEADER_GRAND = {"Epic": .88, "Legendary": .12}
SIZE_P = [1e-4, 9e-4, 9e-3, .14, .70, .14, 9e-3, 9e-4, 1e-4]
COAT_P = [.97225, .025, .0025, .00025]
ENTRANTS = 6

CONFIGS = {
    "v1": dict(base={"Common": 1, "Uncommon": 3, "Rare": 10, "Epic": 35, "Legendary": 120},
               size=[5, 2.5, 1.5, 1.1, 1, 1.1, 1.5, 2.5, 5], coat=[1, 2, 5, 15], trait=1.3,
               spots_max=30, spot_cost=lambda n: 2000 * 1.75 ** (n - 7),
               hab_max=25, hab_step=.12, hab_cost=lambda L: 6000 * 1.9 ** (L - 1),
               growth=False, zones=False, decor=False),
    "v2-x": dict(base={"Common": 1, "Uncommon": 2, "Rare": 4, "Epic": 8, "Legendary": 15},
               size=[2, 1.6, 1.3, 1.05, 1, 1.05, 1.3, 1.6, 2], coat=[1, 1.3, 1.6, 2], trait=1.2,
               spots_max=24, spot_cost=lambda n: 400 * (n - 6) ** 3.0,
               hab_max=20, hab_step=.10, hab_cost=lambda L: 1500 * L ** 3.6,
               growth=True, zones=True, decor=True),
}
CONFIGS["v2"] = CONFIGS.pop("v2-x")
CONFIGS["v2 without decor spending"] = {**CONFIGS["v2"], "decor": False}
# v2 habitat zones: one new zone (+4 spots, +25% match bonus for its species) per content update.
ZONE_DAYS = (30, 60, 90, 120, 150)
ZONE_COST_HOURS = 6        # priced at ~6 h of a median Regular player's income on release day
DECOR_KEEP_HOURS = 3       # players hold ~3 h of income as savings, spend half the excess on decor


def pick(d):
    r, acc = rng.random(), 0.0
    for k, p in d.items():
        acc += p
        if r < acc:
            return k
    return k


def creature(cfg, tier):
    inc = cfg["base"][tier]
    inc *= cfg["size"][rng.choice(9, p=SIZE_P)] * cfg["coat"][rng.choice(4, p=COAT_P)]
    return inc * (cfg["trait"] if rng.random() < .1 else 1)


def simulate(cfg, minutes, zone_price):
    coins, spots, hab, bond, mig = 0.0, 6, 0, 1.0, 0
    held = []          # [income, age_hours_displayed]
    zones, decor_spent, log, maxed = 0, 0.0, {}, None
    for day in range(1, max(DAYS_REPORT) + 1):
        for _ in range(minutes // 5):
            mig += 1
            new = [creature(cfg, pick(FOLLOWER))]
            if rng.random() < bond / (bond + ENTRANTS - 1):
                new.append(creature(cfg, pick(LEADER_GRAND if mig % 8 == 0 else LEADER_NORMAL)))
                bond = 1.0
            else:
                bond = min(3.0, bond + .25)
            for c in new:
                held.append([c, 0.0])
            held.sort(key=lambda h: -h[0])
            cap = spots + 4 * zones
            while len(held) > cap:
                coins += held.pop()[0] * 90
        def ips():
            s = 0.0
            for inc, age in held:
                stage = 1.0 if not cfg["growth"] else (.5 if age < .5 else 1.25 if age > 10 else 1.0)
                s += inc * stage
            match = 1.2 + (.05 * zones if cfg["zones"] else 0)
            return s * (1 + cfg["hab_step"] * hab) * match
        secs = minutes * 60 + .3 * min(8, 24 - minutes / 60) * 3600
        coins += ips() * secs
        for h in held:
            h[1] += minutes / 60 + min(8, 24 - minutes / 60)
        if cfg["zones"] and day in ZONE_DAYS:
            zones_available = ZONE_DAYS.index(day) + 1
        else:
            zones_available = sum(d <= day for d in ZONE_DAYS) if cfg["zones"] else 0
        while True:
            opts = []
            if spots < cfg["spots_max"]: opts.append((cfg["spot_cost"](spots + 1), "spot"))
            if hab < cfg["hab_max"]: opts.append((cfg["hab_cost"](hab + 1), "hab"))
            if zones < zones_available: opts.append((zone_price[zones], "zone"))
            if not opts: break
            cost, kind = min(opts)
            if cost > coins: break
            coins -= cost
            if kind == "spot": spots += 1
            elif kind == "hab": hab += 1
            else: zones += 1
        rate = ips()
        if maxed is None and spots == cfg["spots_max"] and hab == cfg["hab_max"]:
            maxed = day
        if cfg["decor"]:
            excess = coins - DECOR_KEEP_HOURS * 3600 * rate
            if excess > 0:
                coins -= excess / 2
                decor_spent += excess / 2
        if day in DAYS_REPORT:
            log[day] = (spots + 4 * zones, hab, rate, coins, coins / max(rate, 1e-9) / 3600, decor_spent)
    log["maxed"] = maxed or 999
    return log


def run(name):
    cfg = CONFIGS[name]
    zone_price = [0] * 5
    if cfg["zones"]:  # price each zone from a median Regular player's income on its release day
        probe = [simulate({**cfg, "zones": False}, STYLES["Regular"], zone_price) for _ in range(5)]
        for i, d in enumerate(ZONE_DAYS):
            day = max(x for x in DAYS_REPORT if x <= d)
            zone_price[i] = ZONE_COST_HOURS * 3600 * np.median([p[day][2] for p in probe]) * (1.6 ** i)
    print(f"\n## {name}" + (f"  (zone prices: {', '.join(f'{p:,.0f}' for p in zone_price)})" if cfg['zones'] else ""))
    print("| Style | Day | Spots | Habitat | Income/s | Coins banked | Banked = hours of income | Decor spent |")
    print("|---|---|---|---|---|---|---|---|")
    res = {}
    for style, mins in STYLES.items():
        runs = [simulate(cfg, mins, zone_price) for _ in range(RUNS)]
        res[(style, "maxed")] = np.median([r["maxed"] for r in runs])
        for d in DAYS_REPORT:
            v = np.median([r[d] for r in runs], axis=0)
            res[(style, d)] = v
            print(f"| {style} | {d} | {v[0]:.0f} | {v[1]:.0f} | {v[2]:,.0f} | {v[3]:,.0f} | {v[4]:,.1f} | {v[5]:,.0f} |")
    return res


if __name__ == "__main__":
    v1, v2, v2n = run("v1"), run("v2"), run("v2 without decor spending")
    for name, r in (("v1", v1), ("v2", v2)):
        print(f"{name}: day spots+habitat run out (999 = not within 180 days): " +
              ", ".join(f"{s} {r[(s, 'maxed')]:.0f}" for s in STYLES))
    # self-checks: v2 keeps balances bounded relative to income and keeps a casual/dedicated gap
    assert all(v2[(s, d)][4] < 30 for s in STYLES for d in DAYS_REPORT), "v2 banked coins exceed 30 h of income"
    assert v1[("Dedicated", 90)][3] > 1e9
    assert v2[("Dedicated", "maxed")] >= 20 and v2[("Casual", "maxed")] >= 60, "v2 runs out of progression too early"
    gap = v2[("Dedicated", 30)][2] / v2[("Casual", 30)][2]
    assert 1.5 < gap < 6, gap
    print(f"\nv2 dedicated/casual income gap at day 30: {gap:.1f}x")
    print("self-check passed")
