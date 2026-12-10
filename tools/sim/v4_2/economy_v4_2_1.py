"""V4.2.2 income-asset economy check (PROPOSED values; every number an ASSUMPTION until playtests).

V4.2.2 corrections over V4.2.1:
  - lifecycle: a wild spawn gets species, size z, coat and its single-slot visual trait; capture keeps them and the
    hidden trait stays SEALED; the hidden trait is generated only at the first valid inspection (here: on the capture
    day, with the play style's inspection rate) and then kept; sealed creatures get NO hidden-trait bonus
  - growth: each creature has its own displayed-hours clock; Young x0.5 -> Adult x1.0 -> Elder x1.25 income, durations
    = V3 growth_hours x3 (V3.2.2 recommendation), clock runs only while displayed (online and offline). An all-Elder
    upper bound is reported separately
  - habitat match is no longer assumed for everyone: spots are dealt round-robin to the three habitat zones
    (Meadow, Wetland, Pine Ridge), matched creatures are placed first, and only a creature on its own habitat's
    zone gets x1.25. Herdmate (+2% to its zone, cap +10%) is modelled
  - zones: 5 extra zones of 4 spots open on days 30/60/90/120/150, each priced at ~8 h of median Regular income on
    its opening day (V3.2.2 rule); spots 6->24 at 750*(n-6)^3; habitat level L at 2250*L^3.6, +10% per level
  - only DISPLAYED creatures earn; stored creatures earn nothing (SANCTUARY_SYSTEM; storage is not shown)
Other assumptions: catches/day Casual 1.3 / Regular 4 / Dedicated 12; online h/day 0.33 / 1 / 3; offline 8 h at 20%;
the player displays the creatures with the highest full-grown income; greedy 'buy the cheapest affordable upgrade';
earning time spread evenly over the day. Bench (advanced capture equipment) prices are not defined anywhere yet:
placeholders 2,000 / 25,000 coins, labelled ASSUMPTION.
Run:  python tools/sim/v4_2/economy_v4_2_1.py   -> economy_v4_2_1_output.txt   (~3 min)
"""
import bisect
import math
import os
import random
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v3_2"))
sys.path.insert(0, HERE)
from balance_config import CFG  # noqa: E402
import trait_validation as tv   # noqa: E402

L = []
say = L.append
NORM = st.NormalDist()
CUTS = [NORM.inv_cdf(p) for p in CFG["class_percentiles"]]
CLASSES = ["Microscopic", "Pocket", "Tiny", "Small", "Normal", "Large", "Huge", "Colossal", "Titanic"]
SIZE_INC = dict(zip(CLASSES, CFG["size_income"]))
COAT_INC, COAT_P = CFG["coat_income"], CFG["coat_probs"]
BASE = CFG["base_income"]
STAGE = (0.5, 1.0, 1.25)
GROW = {t: (a * 3, b * 3) for t, (a, b) in CFG["growth_hours"].items()}   # hours displayed: Young->Adult, Adult->Elder
MATCH, OFFLINE_RATE, OFFLINE_H = CFG["habitat_match"], 0.20, 8
HABS = ["Meadow", "Wetland", "Pine Ridge"]
STYLE = {"Casual": (1.3, 0.33), "Regular": (4.0, 1.0), "Dedicated": (12.0, 3.0)}
INSPECT = {"A. 100% inspected": {"Casual": 1.0, "Regular": 1.0, "Dedicated": 1.0},
           "B. 83.6% inspected (60/80/95% by style)": {"Casual": .60, "Regular": .80, "Dedicated": .95},
           "C. 46.5% inspected (30/50/80% by style)": {"Casual": .30, "Regular": .50, "Dedicated": .80}}
BENCH = {"T2": 2000, "T3": 25000}       # ASSUMPTION placeholders
ZONE_DAYS, ZONE_SPOTS, ZONE_HOURS = (30, 60, 90, 120, 150), 4, 8
DAYS, RUNS = 180, 120
OWN_INC = {"Luminous": .08, "Aurum": .15, "Homebody": .05, "Thrifty": .20}
TIER_P = tv.tier_p_per_inspection()
_, CAPT = tv.species_shares()
SPECIES = tv.SPECIES
PLAIN = BASE["Common"] * STAGE[2] * MATCH       # plain Normal Common Elder on its own zone


def soft(raw, cap=0.40):
    return cap * (1 - math.exp(-raw / cap))


def size_class(z):
    return CLASSES[sum(1 for c in CUTS if z > c)]


def mk(sp, tier, hab, z, coat, vis, hidden):
    """hidden: None = sealed (never inspected in this run), else the generated trait (kept for good)."""
    own = OWN_INC.get(vis, 0) + OWN_INC.get(hidden, 0)
    base = BASE[tier] * SIZE_INC[size_class(z)] * COAT_INC[coat]
    return dict(sp=sp, tier=tier, hab=hab, z=z, coat=coat, vis=vis, hidden=hidden, own=own, base=base,
                key=base * (1 + soft(own)), g=0.0, herd=hidden == "Herdmate")


def wild_capture(R, insp):
    sp = R.choices(SPECIES, weights=[CAPT[s[0]] for s in SPECIES])[0]
    z = R.gauss(0, 1)                                                 # stored at spawn, immutable
    coat = R.choices(list(COAT_P), weights=list(COAT_P.values()))[0]
    vis = tv.roll_visual(sp, R.random())                              # single-slot draw at spawn
    u_insp, u_tier, u_pick = R.random(), R.random(), R.random()       # same draws in every scenario (paired)
    hidden = None
    if u_insp < insp:                                                 # first valid inspection: generate once
        i = next(k for k, c in enumerate(_cum(TIER_P)) if u_tier < c)
        names = tv.HIDDEN_TIER[tv.TIERS[i]]
        hidden = names[min(int(u_pick * len(names)), len(names) - 1)]
    return mk(sp[0], sp[1], sp[2], z, coat, vis, hidden)


def _cum(p):
    out, s = [], 0.0
    for x in p:
        s += x
        out.append(s)
    out[-1] = 1.0
    return out


def maxed():  # Legendary, Titanic (z +4.0), Aurora, Aurum, inspected Thrifty; arrives Young
    return mk("Grovehorn", "Legendary", "Pine Ridge", 4.0, "Aurora", "Aurum", "Thrifty")


def trade_leg():  # a plain Normal-size Legendary bought in a trade
    return mk("Grovehorn", "Legendary", "Pine Ridge", 0.0, "Standard", "none", "Steady")


def stage_avg(c, hours):
    """Average stage multiplier over the next `hours` of display, starting at c['g'] displayed hours."""
    t1, t2 = GROW[c["tier"]]
    t2 += t1
    a, b = c["g"], c["g"] + hours
    seg = [(0, t1, STAGE[0]), (t1, t2, STAGE[1]), (t2, 1e18, STAGE[2])]
    return sum(m * max(0.0, min(b, hi) - max(a, lo)) for lo, hi, m in seg) / hours


def place(shown):
    """Deal capacity round-robin to the 3 habitat zones; matched creatures first. Returns zone per creature."""
    cap = len(shown)
    zcap = {h: cap // 3 + (1 if i < cap % 3 else 0) for i, h in enumerate(HABS)}
    zone, left = {}, []
    for c in shown:
        if zcap[c["hab"]] > 0:
            zone[id(c)] = c["hab"]
            zcap[c["hab"]] -= 1
        else:
            left.append(c)
    for c in left:
        h = max(zcap, key=zcap.get)
        zone[id(c)] = h
        zcap[h] -= 1
    return zone


def rate_of(shown, zone, hab, growth, cap_x=None):
    herd = {h: 0 for h in HABS}
    for c in shown:
        herd[zone[id(c)]] += c["herd"]
    tot, per = 0.0, []
    for c in shown:
        m = MATCH if zone[id(c)] == c["hab"] else 1.0
        s = stage_avg(c, 24) if growth else STAGE[2]
        v = c["base"] * s * m * (1 + soft(c["own"] + min(.10, .02 * herd[zone[id(c)]])))
        if cap_x:
            v = min(v, cap_x * PLAIN)
        per.append(v)
        tot += v
    return tot * (1 + 0.10 * hab), per


def run(style, scen, insp_name, seed, growth=True, zone_prices=None, alt=False):
    catches, online_h = STYLE[style]
    insp = INSPECT[insp_name][style]
    R = random.Random(seed)
    keys, pool = [], []                  # pool sorted by full-grown income (descending via negated key)
    spots, hab, zones, coins, earned = 6, 0, 0, 0.0, 0.0
    first_up = d12 = dzone = hab10 = full_day = None
    bench = {k: None for k in BENCH}
    secs = online_h * 3600 + min(OFFLINE_H, 24 - online_h) * 3600 * OFFLINE_RATE
    carry, rate_at, entered, caught_late = 0.0, {}, 0, 0
    res = {}

    def add(c):
        k = -c["key"]
        i = bisect.bisect_left(keys, k)
        keys.insert(i, k)
        pool.insert(i, c)
        return i

    for day in range(1, DAYS + 1):
        carry += catches
        cap = spots + ZONE_SPOTS * zones
        while carry >= 1:
            i = add(wild_capture(R, insp))
            if day > DAYS - 30:
                caught_late += 1
                entered += i < cap
            carry -= 1
        if day == 7:
            for _ in range(scen.get("maxed", 0)):
                add(maxed())
        if scen.get("trade") and 30 <= day <= 90 and day % 3 == 0:
            add(trade_leg())
        shown = pool[:cap]
        zone = place(shown)
        rate, per = rate_of(shown, zone, hab, growth)
        stored = pool[cap:]
        coins += rate * secs
        earned += rate * secs
        if growth:
            for c in shown:
                c["g"] += 24
        for k, price in BENCH.items():
            if bench[k] is None and earned >= price:
                bench[k] = day
        while True:
            opts = []
            if spots < 24:
                opts.append((750 * (spots + 1 - 6) ** 3, "s"))
            if hab < 20:
                opts.append((2250 * (hab + 1) ** 3.6, "h"))
            opened = sum(1 for d in ZONE_DAYS if d <= day)
            if zone_prices and zones < opened:
                opts.append((zone_prices[zones], "z"))
            if not opts:
                break
            cost, k = min(opts)
            if cost > coins:
                break
            coins -= cost
            first_up = first_up or day
            if k == "s":
                spots += 1
            elif k == "h":
                hab += 1
            else:
                zones += 1
                dzone = dzone or day
        if d12 is None and spots >= 12:
            d12 = day
        if hab10 is None and hab >= 10:
            hab10 = day
        if full_day is None and spots == 24 and zones == 5 and hab == 20:
            full_day = day
        rate_at[day] = rate
        if day == DAYS:
            matched = sum(1 for c in shown if zone[id(c)] == c["hab"]) / len(shown)
            top = max(per) / sum(per)
            inj = sum(v for c, v in zip(shown, per) if c.get("inj")) / sum(per)
            young = sum(1 for c in shown if stage_avg(c, 1) < 1.25) / len(shown)
            # +4 spots: the next four stored creatures at full-grown value
            extra4 = sum(c["key"] * STAGE[2] * MATCH for c in stored[:4]) * (1 + .1 * hab) / rate
            idle = sum(c["key"] * STAGE[2] for c in stored) * (1 + .1 * hab) / rate
            typical = st.median(c["key"] for c in pool) * STAGE[2] * MATCH * (1 + .1 * hab)
            res = dict(matched=matched, top=top, inj=inj, young=young, extra4=extra4, idle=idle,
                       typical=typical / rate, entered=entered / max(1, caught_late), owned=len(pool),
                       cap=cap)
            if alt:
                r_cap, per_cap = rate_of(shown, zone, hab, growth, cap_x=50)
                res["cap_top"] = max(per_cap) / sum(per_cap)
                res["cap_loss"] = max(0.0, 1 - r_cap / rate)
                stored_earn = 0.05 * sum(c["key"] * STAGE[2] for c in stored) * (1 + .1 * hab)
                res["st5_gain"] = stored_earn / rate
                res["st5_typical"] = 0.05 * typical / (rate + stored_earn)
    return dict(first_up=first_up, d12=d12, dzone=dzone, hab10=hab10, full=full_day, bench=bench, rate=rate_at,
                spots=spots, hab=hab, zones=zones, **res)


def tag_injected():
    """Mark injected assets so their income share can be measured."""
    global maxed, trade_leg
    m0, t0 = maxed, trade_leg

    def m():
        c = m0()
        c["inj"] = True
        return c

    def t():
        c = t0()
        c["inj"] = True
        return c
    maxed, trade_leg = m, t


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def dd(x, rows, key):
    n = sum(1 for r in rows if r[key] is None)
    if n * 2 > len(rows):                       # most runs never get there: a median of the rest would mislead
        return f"not by d{DAYS} ({len(rows) - n}/{len(rows)} runs did)"
    return f"d{x:.0f}" + (f" ({n}/{len(rows)} never)" if n else "")


SCEN = {"Natural collection": {},
        "+1 maxed Legendary (day 7)": {"maxed": 1},
        "+3 maxed Legendaries (day 7)": {"maxed": 3},
        "Trading concentration: +1 Normal Legendary every 3 days, days 30-90 (21 total)": {"trade": True}}


def main():
    tag_injected()
    say("# Economy check V4.2.2 (income assets, sealed hidden traits, growth, zones). "
        "Generated by tools/sim/v4_2/economy_v4_2_1.py. All values PROPOSED; every input is an ASSUMPTION.")
    say("Lifecycle: spawn = species, size z, coat, single-slot visual trait; capture keeps them and the hidden trait "
        "stays sealed; first valid inspection generates and stores the hidden trait; sealed creatures get no "
        "hidden-trait bonus. Growth per creature (displayed hours, V3 x3: Common 0.75 h / 12 h ... Legendary 6 h / "
        "72 h); habitat match only on the creature's own zone; zones priced at 8 h of median Regular income. "
        f"{RUNS} paired runs per row (run k uses the same seed in every scenario). Only displayed creatures earn.")

    # zone prices from a no-zone probe (V3.2.2 rule)
    probe = [run("Regular", {}, "A. 100% inspected", 70_000 + k) for k in range(40)]
    zp = []
    for d in ZONE_DAYS:
        r = [p["rate"][d] for p in probe]
        zp.append(ZONE_HOURS * 3600 * med(r))
    say("Zone prices (8 h of median Regular income on the opening day): " +
        ", ".join(f"d{d} {p:,.0f}" for d, p in zip(ZONE_DAYS, zp)))

    say("\n## 1. Growth: realistic stages vs the all-Elder upper bound (natural collection, 100% inspected)")
    say("| Style | Income/s d7: growth / all-Elder | d30 | d180 | Displayed creatures not yet Elder, d180 |")
    say("|---|---|---|---|---|")
    for style in STYLE:
        g = [run(style, {}, "A. 100% inspected", 50_000 + k, True, zp) for k in range(RUNS)]
        e = [run(style, {}, "A. 100% inspected", 50_000 + k, False, zp) for k in range(RUNS)]
        cells = []
        for d in (7, 30, 180):
            a, b = med([x["rate"][d] for x in g]), med([x["rate"][d] for x in e])
            cells.append(f"{a:,.0f} / {b:,.0f} ({a / b - 1:+.0%})")
        say(f"| {style} | " + " | ".join(cells) + f" | {med([x['young'] for x in g]):.0%} |")

    say("\n## 2. Inspection rate (hidden traits sealed until inspected), natural collection, growth on")
    say("| Inspection scenario | Casual income/s d180 | Regular | Dedicated | Regular vs A |")
    say("|---|---|---|---|---|")
    base_reg = None
    for name in INSPECT:
        rr = {s: med([run(s, {}, name, 50_000 + k, True, zp)["rate"][180] for k in range(RUNS)]) for s in STYLE}
        base_reg = base_reg or rr["Regular"]
        say(f"| {name} | {rr['Casual']:,.0f} | {rr['Regular']:,.0f} | {rr['Dedicated']:,.0f} | "
            f"{rr['Regular'] / base_reg - 1:+.1%} |")
    say("Only three hidden traits touch income (Homebody +5%, Herdmate +2% zone, Thrifty +20%), so skipping "
        "inspection costs little income; it costs combat and capture traits instead.")

    say("\n## 3. Progression and concentration (growth on, 83.6% inspected, zones on)")
    res = {}
    for sname, scen in SCEN.items():
        for style in STYLE:
            res[(sname, style)] = [run(style, scen, "B. 83.6% inspected (60/80/95% by style)", 50_000 + k, True, zp,
                                       alt=True) for k in range(RUNS)]
    for sname in SCEN:
        say(f"\n### {sname}")
        say("| Style | First upgrade | 12 spots | First zone | Habitat L10 | Everything maxed | Bench T2 / T3 "
            "(placeholder prices) | Income/s d30 | d180 | Spots+zones / level d180 | Displayed on own habitat | "
            "Top creature share | Injected assets' share |")
        say("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for style in STYLE:
            r = res[(sname, style)]
            say(f"| {style} | {dd(med([x['first_up'] for x in r]), r, 'first_up')} | "
                f"{dd(med([x['d12'] for x in r]), r, 'd12')} | {dd(med([x['dzone'] for x in r]), r, 'dzone')} | "
                f"{dd(med([x['hab10'] for x in r]), r, 'hab10')} | {dd(med([x['full'] for x in r]), r, 'full')} | "
                f"d{med([x['bench']['T2'] for x in r]):.0f} / d{med([x['bench']['T3'] for x in r]):.0f} | "
                f"{med([x['rate'][30] for x in r]):,.0f} | {med([x['rate'][180] for x in r]):,.0f} | "
                f"{med([x['spots'] + 4 * x['zones'] for x in r]):.0f} / {med([x['hab'] for x in r]):.0f} | "
                f"{med([x['matched'] for x in r]):.0%} | {med([x['top'] for x in r]):.0%} | "
                f"{med([x['inj'] for x in r]):.0%} |")

    say("\n## 4. Casual vs Dedicated (income/s ratio; coins ratio also multiplies by earning time, x2.8)")
    say("| Scenario | d30 | d180 |")
    say("|---|---|---|")
    for sname in SCEN:
        c, d = res[(sname, "Casual")], res[(sname, "Dedicated")]
        say(f"| {sname} | x{med([x['rate'][30] for x in d]) / med([x['rate'][30] for x in c]):.1f} | "
            f"x{med([x['rate'][180] for x in d]) / med([x['rate'][180] for x in c]):.1f} |")

    say("\n## 5. Displayed vs stored, and what a new catch is worth (Regular, d180)")
    say("| Scenario | Owned / displayed | Catches in days 151-180 that entered the display | Typical (median) owned "
        "creature, if displayed, adds | +4 more spots would add | Stored creatures' income if they earned at full "
        "rate |")
    say("|---|---|---|---|---|---|")
    for sname in SCEN:
        r = res[(sname, "Regular")]
        say(f"| {sname} | {med([x['owned'] for x in r]):.0f} / {med([x['cap'] for x in r]):.0f} | "
            f"{med([x['entered'] for x in r]):.1%} | {med([x['typical'] for x in r]):.2%} | "
            f"{med([x['extra4'] for x in r]):+.1%} | {med([x['idle'] for x in r]):.0%} of displayed income |")

    say("\n## 6. Alternatives, computed but NOT applied (Regular, d180)")
    say("| Scenario | Now: top share | Alt 1, per-creature income cap 50x a plain Elder Common: top share / income lost | "
        "Alt 2, stored creatures earn 5%: income gain / a typical new catch adds |")
    say("|---|---|---|---|")
    for sname in SCEN:
        r = res[(sname, "Regular")]
        say(f"| {sname} | {med([x['top'] for x in r]):.0%} | {med([x['cap_top'] for x in r]):.0%} / "
            f"{med([x['cap_loss'] for x in r]):.0%} | {med([x['st5_gain'] for x in r]):+.1%} / "
            f"{med([x['st5_typical'] for x in r]):.3%} |")

    # self-checks
    allr = [x for v in res.values() for x in v]
    assert all(x["spots"] <= 24 and x["hab"] <= 20 and x["zones"] <= 5 for x in allr)
    c = mk("Clovertail", "Common", "Meadow", 0.0, "Standard", "none", None)
    assert stage_avg(c, 0.75 * 0.999) == STAGE[0] and abs(stage_avg(dict(c, g=13.0), 5) - STAGE[2]) < 1e-12
    assert c["own"] == 0                                        # sealed: no hidden bonus
    t = mk("Clovertail", "Common", "Meadow", 0.0, "Standard", "none", "Thrifty")
    assert abs(t["own"] - .20) < 1e-12
    R1, R2 = random.Random(5), random.Random(5)
    a, b = wild_capture(R1, 1.0), wild_capture(R2, 0.0)          # same spawn, inspected vs sealed
    assert (a["sp"], a["z"], a["coat"], a["vis"]) == (b["sp"], b["z"], b["coat"], b["vis"]) and b["hidden"] is None
    say("\nself-checks passed: caps respected; stage boundaries; sealed creatures carry no hidden bonus; inspection "
        "never changes species, z, coat or visual trait (same spawn, inspected vs sealed)")
    open(os.path.join(HERE, "economy_v4_2_1_output.txt"), "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
