"""Second-pass size review (CTW review v2). Does NOT change the v1 model in size_sim.py.

Checks: tail sums, class bands per sigma, reported odds, clamp effects, percentile storage
precision, log-normal vs fat-tailed mixtures, what players actually see per session,
and supply per species at several DAU levels.
Output feeds docs/08_HANDOFF/ECONOMY_REVIEW_V2.md and INDEPENDENT_REVIEW_V2.md.

Run:  python tools/sim/size_review_v2.py   (numpy + scipy)
"""
import numpy as np
from scipy.stats import norm

MIN_SIZE, MAX_SIZE = 0.25, 4.0
SIGMAS = {"Low": 0.15, "Standard": 0.20, "High": 0.25}
BANDS = [("Microscopic", 0, 1e-4), ("Pocket", 1e-4, 1e-3), ("Tiny", 1e-3, 1e-2), ("Small", 1e-2, .15),
         ("Normal", .15, .85), ("Large", .85, .99), ("Huge", .99, .999), ("Colossal", .999, .9999),
         ("Titanic", .9999, 1)]


def p_ge(size, s):  # P(size >= x) for x > 1, P(size <= x) for x < 1 (one tail)
    z = np.log(size) / s
    return norm.sf(z) if size > 1 else norm.cdf(z)


def one_in(p): return f"1 in {1/p:,.0f}" if p > 0 else "never"


def tails():
    print("## 1. Single tail vs both tails (sigma 0.20)")
    s = 0.20
    for big in (1.5, 2.0, 2.5, 2.85, 3.0):
        up, lo = p_ge(big, s), p_ge(1 / big, s)
        print(f"  >= {big}x: {one_in(up)} | <= {1/big:.3f}x: {one_in(lo)} | either: {one_in(up+lo)}")
    # the v1 doc row ">= 2.0x or <= 0.5x = 1 in 3,782" is ONE tail; both tails are:
    both = 2 * p_ge(2.0, s)
    assert round(1 / both) == 1891, 1 / both
    assert abs(1 / p_ge(2.85, s) - 12_227_473) < 1e3  # owner's anchor unchanged


def bands_and_clamp():
    print("\n## 2. Class bands, reported odds and clamp, per sigma")
    for name, s in SIGMAS.items():
        rows = []
        for cls, lo, hi in BANDS:
            a = MIN_SIZE if lo == 0 else np.exp(s * norm.ppf(lo))
            b = MAX_SIZE if hi == 1 else np.exp(s * norm.ppf(hi))
            rows.append(f"{cls} {a:.2f}-{b:.2f}x")
        clamp = norm.sf(np.log(MAX_SIZE) / s)
        print(f"  {name} sigma={s}: " + " | ".join(rows))
        print(f"    P(roll hits a clamp, each side) = {one_in(clamp)};  2.85x = {one_in(p_ge(2.85, s))};"
              f"  0.35x = {one_in(p_ge(0.35, s))}")


def precision():
    print("\n## 3. Storage precision: percentile stored to 6 decimals")
    s = 0.20
    for size in (1.9, 2.1, 2.3, 2.5, 2.85):
        z = np.log(size) / s
        pct = round(norm.cdf(z), 6)
        shown = f"top {100*(1-pct):.4f}%"
        print(f"  {size}x true {one_in(norm.sf(z))}, stored pct {pct:.6f} -> card shows '{shown}'")
    # everything rarer than ~1 in 2M stores 1.000000: 2.85x and 3.0x get the same "top 0.0000%"
    assert round(norm.cdf(np.log(2.85) / s), 6) == round(norm.cdf(np.log(3.0) / s), 6) == 1.0


def mixtures():
    print("\n## 4. Log-normal vs fat-tailed mixtures (all keep median 1.00x)")
    print("  model | P>=1.5x | P>=2.0x | P>=2.5x | P>=2.85x")
    models = {"LN sigma .20 (v1)": [(1.0, .20)],
              "LN sigma .22": [(1.0, .22)],
              "mix 97% .19 + 3% .30": [(.97, .19), (.03, .30)],
              "mix 99% .195 + 1% .35": [(.99, .195), (.01, .35)],
              "mix 99.97% .20 + .03% .30 (2.85x held)": [(.9997, .20), (.0003, .30)]}
    out = {}
    for name, comps in models.items():
        ps = [sum(w * p_ge(x, s) for w, s in comps) for x in (1.5, 2.0, 2.5, 2.85)]
        out[name] = ps
        print(f"  {name:40s} " + " | ".join(one_in(p) for p in ps))
    # holding the 2.85x anchor leaves the visible 1.5-2x range almost unchanged:
    held, v1 = out["mix 99.97% .20 + .03% .30 (2.85x held)"], out["LN sigma .20 (v1)"]
    assert held[0] / v1[0] < 1.01 and 1 / held[3] > 5e6
    return out


def what_players_see():
    print("\n## 5. What players see (sigma .20, 8-player server, 10 Followers + 1 Leader / herd)")
    per_herd = 11
    for mins in (15, 45):
        herds = mins // 5
        n = herds * per_herd
        for cls, p in (("Large+", .15), ("Huge+", .01), ("Colossal+", .001), (">=2.0x", p_ge(2, .2))):
            print(f"  {mins}-min session ({n} creatures seen): P(at least one {cls}) = {1-(1-p)**n:.1%}")
    per_hour = 12 * per_herd
    for cls, p in (("Huge+", .01), ("Colossal+", .001), ("Titanic", 1e-4), (">=2.5x", p_ge(2.5, .2))):
        print(f"  per server: one {cls} every {1/(p*per_hour):,.1f} h")


def supply():
    print("\n## 6. Supply per species (claimed creatures, MVP catalog of 12)")
    # owned creatures per DAU per day: ~40 min avg -> 8 Followers + ~1.3 Leader wins (1 in 6 entrants)
    per_dau = 8 + 8 / 6
    # share of all claimed creatures by tier (Followers 8/9 of supply, Leaders 1/9; Grand every 8th)
    f, l = 8 / 9, 1 / 9
    leg_l = (7 * .02 + .12) / 8
    epi_l = (7 * .20 + .88) / 8
    tier = {"Common": f * .62, "Uncommon": f * .30, "Rare": f * .08 + l * (1 - leg_l - epi_l),
            "Epic": l * epi_l, "Legendary": l * leg_l}
    assert abs(sum(tier.values()) - 1) < 1e-9
    species = {"Clovertail (C, High)": (tier["Common"] / 3, .25), "Sunstag (E, Low)": (tier["Epic"] / 2, .15),
               "Mossmoose (R, Std)": (tier["Rare"] / 3, .20), "Grovehorn (L, Low)": (tier["Legendary"], .15)}
    for dau in (1_000, 10_000, 100_000, 1_000_000):
        rolls = dau * per_dau
        print(f"  DAU {dau:,} -> {rolls:,.0f} claims/day")
        for sp, (share, s) in species.items():
            n = rolls * share
            print(f"    {sp:22s} {n:>10,.0f}/day | Titanic {n*1e-4*30:>8,.1f}/month | "
                  f">=2.0x {n*p_ge(2,s)*30:>9,.2f}/month | >=2.85x {n*p_ge(2.85,s)*365:>8,.3f}/year")
    return tier


if __name__ == "__main__":
    tails()
    bands_and_clamp()
    precision()
    mixtures()
    what_players_see()
    t = supply()
    print("\ntier shares of claimed creatures:", {k: f"1 in {1/v:,.1f}" for k, v in t.items()})
    print("\nself-check passed")
