"""V3.1 final economy model. Writes economy_final_output.txt next to this file.

Recommended model (PROPOSED): training OFF, Kinship cosmetic only, 24 h Vault, offline 30% for 12 h,
creature supply and Tracking yield from migration_model.py (same as size_supply_audit.py),
expedition team of 3 companions.
Companion income rules compared:
  R0 (v3 rule): companions are not displayed, so they earn nothing; the player refills the spot from storage.
      Team choice: "high" = top 3 earners, "low" = 3 lowest displayed, "storage" = 3 undisplayed,
      "utility" = chosen for verbs (random from the whole collection).
  R1 (V3.1 proposal "Out exploring"): companions keep their sanctuary spot and earn as if displayed.
Cosmetic spending: none / low / moderate / high share of coins above 3 h of income, per day.

Run:  python tools/sim/v3_1/economy_final.py      (~3-5 min)
"""
import os
import sys
import zlib
from statistics import median

sys.path.insert(0, os.path.dirname(__file__))
import migration_model as mm  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "economy_final_output.txt")
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


DAYS = 180
REPORT = (1, 7, 30, 90, 180)
RUNS = 8
STORAGE = 150
OFFLINE_H, OFFLINE_RATE = 12, 0.30
VAULT_H = 24
KEEP_H = 3
SPOTS_MAX, HAB_MAX, HAB_STEP = 24, 20, .10
spot_cost = lambda n: 750 * (n - 6) ** 3.0
hab_cost = lambda L: 2250 * L ** 3.6
ZONE_DAYS, ZONE_H = (30, 60, 90, 120, 150), 8
COSMETIC = {"none": 0.0, "low": 0.10, "moderate": 0.30, "high": 0.60}
TEAM = 3


def streams(style, run):
    """Creatures received per day for one player: identical across economy scenarios (paired runs)."""
    sh, n, mins = mm.STYLES[style]
    m = mm.Model(seed=zlib.crc32(f"{style}-{run}".encode()))   # fixed seeds: str hash() is randomized per process
    bond, days = 1.0, []
    for d in range(DAYS):
        day = []
        starts = sorted(m.R.uniform(0, 86400 - mins * 60) for _ in range(n))
        for i, t in enumerate(starts):
            got, bond, _ = m.session(d * 86400 + t, mins, bond, i == 0)
            day.append(got)
        days.append(day)
    return days, n, mins


def stage(c):
    return .5 if c["age"] < .5 else 1.25 if c["age"] > 10 else 1.0


def simulate(stream, n, mins, cosmetic="none", rule="R1", team="utility", zone_price=None, vault=True, rng_seed=0):
    import random
    R = random.Random(rng_seed)
    days = stream
    coins = earned = spent_up = spent_cos = lost_vault = 0.0
    spots, hab, zones = 6, 0, 0
    held = [{"tier": "Common", "inc": 1.0, "age": 0.0, "src": "welcome"}]
    claimed = released = 0
    full_day = None
    log, maxed = {}, None
    team_ids = []

    def cap():
        return spots + 4 * zones

    def pick_team():
        nonlocal team_ids
        held.sort(key=lambda c: -c["inc"])
        if team == "high":
            team_ids = [id(c) for c in held[:TEAM]]
        elif team == "low":
            team_ids = [id(c) for c in held[:cap()][-TEAM:]]
        elif team == "storage":
            team_ids = [id(c) for c in held[cap():cap() + TEAM]] or [id(c) for c in held[-TEAM:]]
        else:
            team_ids = [id(c) for c in R.sample(held, min(TEAM, len(held)))]

    def rate():
        held.sort(key=lambda c: -c["inc"])
        if rule == "R0":
            shown = [c for c in held if id(c) not in team_ids][:cap()]
        else:
            shown = held[:cap()]
        s = sum(c["inc"] * stage(c) for c in shown)
        return s * (1 + HAB_STEP * hab) * (1.2 + .05 * zones)

    def earn(sec, r):
        nonlocal coins, earned, lost_vault
        g = r * sec
        if vault:
            room = max(0.0, VAULT_H * 3600 * r - coins)
            lost_vault += max(0.0, g - room)
            g = min(g, room)
        coins += g
        earned += g

    for d, day in enumerate(days, start=1):
        for got in day:
            claimed += len(got)
            held.extend(dict(c, age=0.0) for c in got)
            held.sort(key=lambda c: -c["inc"])
            while len(held) > cap() + STORAGE:
                c = held.pop()
                coins += mm.BASE[c["tier"]] * 90
                earned += mm.BASE[c["tier"]] * 90
                released += 1
            if full_day is None and len(held) >= cap() + STORAGE:
                full_day = d
            pick_team()
            earn(mins * 60, rate())
        offline = min(OFFLINE_H, 24 - n * mins / 60)
        earn(OFFLINE_RATE * offline * 3600, rate())
        for c in held[:cap()]:
            c["age"] += n * mins / 60 + offline
        opened = sum(z <= d for z in ZONE_DAYS)
        while True:
            opts = []
            if spots < SPOTS_MAX: opts.append((spot_cost(spots + 1), "s"))
            if hab < HAB_MAX: opts.append((hab_cost(hab + 1), "h"))
            if zone_price and zones < opened: opts.append((zone_price[zones], "z"))
            if not opts: break
            cost, k = min(opts)
            if cost > coins: break
            coins -= cost; spent_up += cost
            spots += k == "s"; hab += k == "h"; zones += k == "z"
        r = rate()
        excess = coins - KEEP_H * 3600 * r
        if excess > 0 and COSMETIC[cosmetic]:
            x = excess * COSMETIC[cosmetic]
            coins -= x; spent_cos += x
        if maxed is None and spots == SPOTS_MAX and hab == HAB_MAX:
            maxed = d
        if d in REPORT or d in ZONE_DAYS:
            log[d] = dict(spots=cap(), hab=hab, rate=r, coins=coins, hours=coins / max(r, 1e-9) / 3600,
                          earned=earned, up=spent_up, cos=spent_cos, lost=lost_vault,
                          claimed=claimed / d, released=released / d,
                          storage=max(0, len(held) - cap()) / STORAGE)
    log["maxed"] = maxed or 999
    log["full_day"] = full_day or 999
    return log


def med(logs, d, k):
    return median(l[d][k] for l in logs)


def main():
    say("# V3.1 final economy (PROPOSED). Median of", RUNS, "paired runs per style. Supply from migration_model.py.")
    data = {s: [streams(s, r) for r in range(RUNS)] for s in mm.STYLES}
    # zone prices: ~8 h of median Regular income on each zone's release day (no-cosmetic, R1)
    probe = [simulate(st, n, mi, zone_price=None) for st, n, mi in data["Regular"]]
    zone_price = [ZONE_H * 3600 * med(probe, d, "rate") for d in ZONE_DAYS]
    say("zone prices:", ", ".join(f"{p:,.0f}" for p in zone_price))

    def run(style, **kw):
        return [simulate(st, n, mi, zone_price=zone_price, rng_seed=i, **kw) for i, (st, n, mi) in enumerate(data[style])]

    say("\n## A. Recommended model (R1 'Out exploring', 24 h vault, no cosmetics)")
    say("| Style | Day | Spots | Habitat | Income/s | Earned (cum.) | Upgrades spent | Banked | Banked (h) | Vault-lost | Claimed/day | Released/day | Storage full |")
    say("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    rec = {}
    for s in mm.STYLES:
        logs = run(s)
        rec[s] = logs
        for d in REPORT:
            say(f"| {s} | {d} | {med(logs, d, 'spots'):.0f} | {med(logs, d, 'hab'):.0f} | {med(logs, d, 'rate'):,.0f} | "
                f"{med(logs, d, 'earned'):,.0f} | {med(logs, d, 'up'):,.0f} | {med(logs, d, 'coins'):,.0f} | {med(logs, d, 'hours'):.1f} | "
                f"{med(logs, d, 'lost'):,.0f} | {med(logs, d, 'claimed'):.1f} | {med(logs, d, 'released'):.1f} | {med(logs, d, 'storage'):.0%} |")
        say(f"|  | maxed spots+habitat day {median(l['maxed'] for l in logs):.0f}; storage first full day {median(l['full_day'] for l in logs):.0f} |")

    say("\n## B. Same, without the vault (inflation check), banked hours of income")
    say("| Style | " + " | ".join(f"d{d}" for d in REPORT) + " |")
    say("|---|" + "---|" * len(REPORT))
    for s in mm.STYLES:
        logs = run(s, vault=False)
        say(f"| {s} | " + " | ".join(f"{med(logs, d, 'hours'):.1f} h" for d in REPORT) + " |")

    say("\n## C. Cosmetic spending scenarios (with vault): banked hours | cosmetics spent (cum.)")
    say("| Scenario | Style | d30 | d90 | d180 |")
    say("|---|---|---|---|---|")
    for c in COSMETIC:
        for s in mm.STYLES:
            logs = run(s, cosmetic=c)
            say(f"| {c} | {s} | " + " | ".join(f"{med(logs, d, 'hours'):.1f} h · {med(logs, d, 'cos'):,.0f}" for d in (30, 90, 180)) + " |")

    say("\n## D. Companion opportunity cost under the v3 rule (R0: team of 3 earns nothing), income vs R1")
    say("| Team choice | Style | d7 | d30 | d90 | d180 |")
    say("|---|---|---|---|---|---|")
    for team in ("high", "low", "storage", "utility"):
        for s in mm.STYLES:
            logs = run(s, rule="R0", team=team)
            say(f"| {team} | {s} | " + " | ".join(
                f"{(med(logs, d, 'rate') / med(rec[s], d, 'rate') - 1):+.1%}" for d in (7, 30, 90, 180)) + " |")

    # self-checks
    for s in mm.STYLES:
        assert all(med(rec[s], d, "hours") <= VAULT_H + 0.5 for d in REPORT)
        assert med(rec[s], 180, "spots") == 44, "vault or prices block zones"
    assert med(rec["Dedicated"], 30, "rate") / med(rec["Casual"], 30, "rate") > 1.3
    say("\nself-check passed")


if __name__ == "__main__":
    main()
    with open(OUT, "w", encoding="utf8") as f:
        f.write("\n".join(_lines) + "\n")
    assert os.path.getsize(OUT) > 1000, "output file is empty"
