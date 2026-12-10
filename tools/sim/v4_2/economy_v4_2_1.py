"""V4.2.1 income-asset economy check (PROPOSED values; every number an ASSUMPTION until playtests).

Question: do extreme income creatures (size x coat x traits, up to ~59.5x a plain creature) destabilise progression?
Model (simplified from tools/sim/v3_2/economy.py, same price curves and greedy 'buy the cheapest upgrade' rule):
  - income/s per displayed creature = base[tier] x size_income[class] x coat_income x Elder 1.25 x habitat match 1.25
    x (1 + soft-capped trait income); sanctuary total x (1 + 0.10 x habitat level)
  - spots: start 6, max 24, spot n costs 750*(n-6)^3; habitat level L costs 2250*L^3.6 (V3.2 canonical config)
  - zones (extra spot groups opened by day) are left out: spots alone are the expansion path here
  - catches/day Casual 1.3 / Regular 4 / Dedicated 12; online h/day 0.33 / 1 / 3; offline 8 h at 20%
  - creatures generated with the V4.2.1 species shares, size classes, coats, single-slot visual traits
    (Luminous +8%, Aurum +15%) and table-C hidden traits (Homebody +5%, Thrifty +20%)
  - 'advanced capture equipment' = Relic Workshop bench tiers. Their coin prices are NOT defined anywhere yet;
    placeholders 2,000 (Copper recipe) and 25,000 (Verdant recipe) are used and labelled ASSUMPTION.
Scenarios inject one or three rare income assets on day 7 (as if caught or traded) and compare progression.
Run:  python tools/sim/v4_2/economy_v4_2_1.py   -> economy_v4_2_1_output.txt   (~1 min)
"""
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
ELDER, MATCH, OFFLINE_RATE, OFFLINE_H = 1.25, CFG["habitat_match"], 0.20, 8
STYLE = {"Casual": (1.3, 0.33), "Regular": (4.0, 1.0), "Dedicated": (12.0, 3.0)}
BENCH = {"Bench T2 (Copper recipe)": 2000, "Bench T3 (Verdant recipe)": 25000}   # ASSUMPTION placeholders
DAYS, RUNS = 180, 200
TRAIT_INC = {"Luminous": .08, "Aurum": .15, "Homebody": .05, "Thrifty": .20}
_, CAPT = tv.species_shares()
SPECIES = tv.SPECIES


def soft(raw, cap=0.40):
    return cap * (1 - math.exp(-raw / cap))


def income(tier, cls, coat, traits):
    return BASE[tier] * SIZE_INC[cls] * COAT_INC[coat] * ELDER * MATCH * (1 + soft(sum(TRAIT_INC.get(t, 0) for t in traits)))


def size_class(z):
    return CLASSES[sum(1 for c in CUTS if z > c)]


def new_creature(R):
    sp = R.choices(SPECIES, weights=[CAPT[s[0]] for s in SPECIES])[0]
    cls = size_class(R.gauss(0, 1))
    coat = R.choices(list(COAT_P), weights=list(COAT_P.values()))[0]
    vis = tv.roll_visual(sp, R.random())
    tier_i = R.choices(range(6), weights=tv.TABLE_C)[0]
    hid = R.choice(tv.HIDDEN_TIER[tv.TIERS[tier_i]])
    return income(sp[1], cls, coat, [vis, hid])


ASSETS = {  # name: income/s of one injected asset (computed with the same formula)
    "Titanic Common, Aurora coat": income("Common", "Titanic", "Aurora", []),
    "Maxed Legendary: Titanic, Aurora, Aurum, Thrifty": income("Legendary", "Titanic", "Aurora", ["Aurum", "Thrifty"]),
}
SCEN = {"Natural collection only": [],
        "+1 Titanic Aurora Common on day 7": ["Titanic Common, Aurora coat"],
        "+1 maxed Legendary on day 7": ["Maxed Legendary: Titanic, Aurora, Aurum, Thrifty"],
        "+3 maxed Legendaries on day 7": ["Maxed Legendary: Titanic, Aurora, Aurum, Thrifty"] * 3}


def spot_cost(n):
    return 750 * (n - 6) ** 3


def hab_cost(lv):
    return 2250 * lv ** 3.6


def run(style, scen, seed):
    catches, online_h = STYLE[style]
    R = random.Random(seed)
    owned, spots, hab, coins, earned = [], 6, 0, 0.0, 0.0
    first_up = day12 = hab10 = None
    afford = {k: None for k in BENCH}
    rate_at, top_share = {}, None
    secs = online_h * 3600 + min(OFFLINE_H, 24 - online_h) * 3600 * OFFLINE_RATE
    carry = 0.0
    for day in range(1, DAYS + 1):
        carry += catches
        while carry >= 1:
            owned.append(("n", new_creature(R)))
            carry -= 1
        if day == 7:
            owned += [("asset", ASSETS[a]) for a in SCEN[scen]]
        shown = sorted((v for _, v in owned), reverse=True)[:spots]
        rate = sum(shown) * (1 + 0.10 * hab)
        coins += rate * secs
        earned += rate * secs
        for k, price in BENCH.items():
            if afford[k] is None and earned >= price:
                afford[k] = day
        while True:                                  # V3.2 rule: buy the cheapest affordable upgrade
            opts = []
            if spots < 24:
                opts.append((spot_cost(spots + 1), "s"))
            if hab < 20:
                opts.append((hab_cost(hab + 1), "h"))
            if not opts:
                break
            cost, k = min(opts)
            if cost > coins:
                break
            coins -= cost
            if k == "s":
                spots += 1
            else:
                hab += 1
            first_up = first_up or day
        if spots >= 12 and day12 is None:
            day12 = day
        if hab >= 10 and hab10 is None:
            hab10 = day
        if day in (7, 30, 90, 180):
            rate_at[day] = rate
        if day == DAYS:
            top_share = shown[0] / sum(shown)
            # marginal value of a typical new catch: income added if it replaced the weakest displayed creature
            typical = st.median(new_creature(R) for _ in range(201))
            marginal = max(0.0, typical - shown[-1]) / sum(shown) if len(shown) >= spots else typical / sum(shown)
            rest_share = 1 - sum(v for k, v in owned if k == "asset") / sum(shown) if SCEN[scen] else 1.0
    return dict(first_up=first_up, day12=day12, hab10=hab10, afford=afford, rate=rate_at, top=top_share,
                spots=spots, hab=hab, marginal=marginal, rest=rest_share)


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def fmt_day(x, n_none):
    return ("never" if x is None else f"d{x:.0f}") + (f" ({n_none} never)" if n_none else "")


def main():
    say("# Economy check V4.2.1 (income assets). Generated by tools/sim/v4_2/economy_v4_2_1.py. All values PROPOSED.")
    say("Simplified model (see the module docstring); prices from the V3.2 canonical config; bench prices are "
        "ASSUMPTION placeholders. Paired seeds: run k uses the same seed in every scenario.")
    say("\n## 1. Income per creature (coins/s, displayed, Elder, habitat match; habitat level multiplies on top)")
    say("| Creature | Income/s | x plain Common |")
    say("|---|---|---|")
    plain = income("Common", "Normal", "Standard", [])
    rows = [("Normal Common", income("Common", "Normal", "Standard", [])),
            ("Large Common (1 in 7)", income("Common", "Large", "Standard", [])),
            ("Titanic Common (1 in 10,000)", income("Common", "Titanic", "Standard", [])),
            ("Normal Common, Gilded coat (rare, 1 in 400)", income("Common", "Normal", "Gilded", [])),
            ("Normal Common, Aurora coat (legendary, 1 in 4,000)", income("Common", "Normal", "Aurora", [])),
            ("Normal Common + Luminous (visual income)", income("Common", "Normal", "Standard", ["Luminous"])),
            ("Normal Common + Aurum (visual income, Legendary)", income("Common", "Normal", "Standard", ["Aurum"])),
            ("Normal Common + Thrifty (hidden income, Rare)", income("Common", "Normal", "Standard", ["Thrifty"])),
            ("Normal Common + Aurum + Thrifty (soft-capped)", income("Common", "Normal", "Standard", ["Aurum", "Thrifty"])),
            ("Normal Legendary (Grovehorn)", income("Legendary", "Normal", "Standard", [])),
            ("Titanic Common, Aurora coat", ASSETS["Titanic Common, Aurora coat"]),
            ("Maxed Legendary: Titanic, Aurora, Aurum, Thrifty", ASSETS["Maxed Legendary: Titanic, Aurora, Aurum, Thrifty"])]
    for n, v in rows:
        say(f"| {n} | {v:.2f} | x{v / plain:.1f} |")
    say("A level-20 sanctuary multiplies every displayed creature by 3.0. The 59.5x in V4.2 compared a maxed "
        "Titanic Aurora Elder on a level-20 habitat with a plain Adult at level 0; the maxed Legendary above is "
        f"x{ASSETS['Maxed Legendary: Titanic, Aurora, Aurum, Thrifty'] / plain:.0f} a plain Common at the same level.")
    say("\n## 2. Progression over 180 days (median of 200 paired runs per style)")
    res = {}
    for scen in SCEN:
        for style in STYLE:
            res[(scen, style)] = [run(style, scen, 50_000 + k) for k in range(RUNS)]
    for scen in SCEN:
        say(f"\n### {scen}")
        say("| Style | First upgrade | 12 spots | Habitat level 10 | Bench T2 affordable | Bench T3 affordable | "
            "Income/s d30 | Income/s d180 | Spots / level d180 | Top creature share d180 | Typical new catch adds |")
        say("|---|---|---|---|---|---|---|---|---|---|---|")
        for style in STYLE:
            r = res[(scen, style)]
            def d(key, sub=None):
                xs = [(x[key][sub] if sub else x[key]) for x in r]
                return fmt_day(med(xs), sum(1 for v in xs if v is None))
            say(f"| {style} | {d('first_up')} | {d('day12')} | {d('hab10')} | "
                f"{d('afford', 'Bench T2 (Copper recipe)')} | {d('afford', 'Bench T3 (Verdant recipe)')} | "
                f"{med([x['rate'][30] for x in r]):,.1f} | {med([x['rate'][180] for x in r]):,.1f} | "
                f"{med([x['spots'] for x in r]):.0f} / {med([x['hab'] for x in r]):.0f} | "
                f"{med([x['top'] for x in r]):.0%} | {med([x['marginal'] for x in r]):.2%} |")
    say("\n## 3. Casual vs Dedicated")
    say("| Scenario | Income/s d30, Dedicated / Casual | d180 | Coins earned by d180, Dedicated / Casual (approx.) |")
    say("|---|---|---|---|")
    for scen in SCEN:
        c, dd = res[(scen, "Casual")], res[(scen, "Dedicated")]
        r30 = med([x['rate'][30] for x in dd]) / med([x['rate'][30] for x in c])
        r180 = med([x['rate'][180] for x in dd]) / med([x['rate'][180] for x in c])
        secs_c = 0.33 * 3600 + 8 * 3600 * .2
        secs_d = 3 * 3600 + 8 * 3600 * .2
        say(f"| {scen} | x{r30:.1f} | x{r180:.1f} | ~x{r180 * secs_d / secs_c:.1f} (rate x time online) |")
    say("\n## 4. Does one extraordinary creature make normal creatures irrelevant?")
    for scen in list(SCEN)[1:]:
        r = res[(scen, "Regular")]
        say(f"- **{scen}** (Regular): the injected asset(s) earn {1 - med([x['rest'] for x in r]):.0%} of income at "
            f"d180; the other displayed creatures {med([x['rest'] for x in r]):.0%}. A typical new catch adds "
            f"{med([x['marginal'] for x in r]):.2%} of income (natural collection: "
            f"{med([x['marginal'] for x in res[('Natural collection only', 'Regular')]]):.2%}).")
    # self-checks
    assert all(x["spots"] <= 24 and x["hab"] <= 20 for v in res.values() for x in v)
    assert abs(income("Common", "Normal", "Standard", []) - ELDER * MATCH) < 1e-12
    say("\nself-checks passed: spots <= 24, habitat level <= 20; plain Common income = Elder x match (1.5625/s)")
    open(os.path.join(HERE, "economy_v4_2_1_output.txt"), "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
