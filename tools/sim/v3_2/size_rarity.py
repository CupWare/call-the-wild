"""V3.2 size rarity: exact per-creature rarity, single-sigma vs species-variance comparison, size-income tables,
10M-roll Monte Carlo per sigma (only for events 10M rolls can resolve). Writes size_rarity_output.txt.
Run:  python tools/sim/v3_2/size_rarity.py      (~1-2 min)
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from balance_config import CFG, ALT, SPECIES, CLASSES, N, Z_CUTS, size_tail  # noqa: E402
import supply  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
L = []
say = L.append


def one_in(p):
    if p <= 0:
        return "never"
    n = 1 / p
    return f"1 in {n:,.0f}" if n >= 100 else f"1 in {n:,.1f}"


def exact():
    say("## 1. Exact rarity of an individual creature")
    say("Stored at birth: z (the normal draw, full double precision). size = clamp(exp(sigma*z)). Then:")
    say("- upper tail (big side) = P(Z >= z); lower tail (small side) = P(Z <= z); one-sided tail on its own side = Phi(-|z|)")
    say("- size extremeness (both sides) = 2*Phi(-|z|); size odds in the rarity score = 1 / (2*Phi(-|z|)), which is 1 for the median")
    say("\n| Creature (sigma .20) | Size | Class | Percentile (6 dp, v1 storage) | One-sided: '1 in N this big/small' | Both sides | Card text |")
    say("|---|---|---|---|---|---|---|")
    for x in (2.11, 2.30, 2.50, 2.85, 3.00, 0.47, 0.41, 0.351, 1.25, 1.00):
        z = math.log(x) / .20
        cls = CLASSES[int(np.searchsorted(Z_CUTS, z, side="right"))]
        pc = N.cdf(z)
        side = "bigger" if z > 0 else "smaller"
        t = size_tail(z)
        card = f"{side} than {1 - t:.6%} of its species" if abs(z) > 1 else "typical size"
        say(f"| example | {x}x | {cls} | {pc:.6f} | {one_in(t)} | {one_in(2 * t)} | {card} |")
    z285 = math.log(2.85) / .2
    assert round(N.cdf(z285), 6) == 1.0, "6-decimal percentile cannot represent 2.85x"
    assert abs(1 / size_tail(z285) - 12_227_473) < 2e3
    say("\nThe v1 6-decimal percentile stores 2.85x as 1.000000, the same as 2.5x and 4.0x: it cannot rank the rarest "
        "creatures. Store z (or the log of the tail) instead; the class stays derived and stored as before.")


def variance_compare(dau_tier):
    say("\n## 2. Option A (one sigma .20) vs option B (species variance Low .15 / Standard .20 / High .25)")
    say("Classes are percentile-based in both, so the share of Titanics is the same (1 in 10,000) for every species. "
        "What changes is how big the extremes look and how rare a given size number is.")
    say("\n| Species | Tier | B variance | Titanic starts (A / B) | P(>= 2.0x) A / B | P(>= 2.85x) A / B | "
        "Rolls per year at 100k DAU | >= 2.85x per year A / B | >= 2.0x per year A / B |")
    say("|---|---|---|---|---|---|---|---|---|")
    sv = CFG["sigma_values"]
    for sp in SPECIES:
        sB = sv[sp[4]]
        n_tier = sum(1 for s in SPECIES if s[1] == sp[1])
        rolls = dau_tier[sp[1]] / n_tier * 100_000 * 365
        pa2, pb2 = N.cdf(-math.log(2) / .2), N.cdf(-math.log(2) / sB)
        pa, pb = N.cdf(-math.log(2.85) / .2), N.cdf(-math.log(2.85) / sB)
        say(f"| {sp[0]} | {sp[1]} | {sp[4]} | {math.exp(.2 * Z_CUTS[-1]):.2f}x / {math.exp(sB * Z_CUTS[-1]):.2f}x | "
            f"{one_in(pa2)} / {one_in(pb2)} | {one_in(pa)} / {one_in(pb)} | {rolls:,.0f} | {rolls * pa:,.2f} / {rolls * pb:,.1f} | "
            f"{rolls * pa2:,.0f} / {rolls * pb2:,.0f} |")


def size_income():
    say("\n## 3. Size income tables")
    shares = [1e-4, 9e-4, 9e-3, .14, .70, .14, 9e-3, 9e-4, 1e-4]
    say("| Table | Normal / Small-Large / Tiny-Huge / Pocket-Colossal / Micro-Titanic | Mean multiplier | "
        "Titanic Common vs Normal Rare (base table) | Titanic vs Normal |")
    say("|---|---|---|---|---|")
    for name, tab in (("v1 SIZE_RANDOMIZATION", ALT["size_income"]["v1"]), ("V3.1", ALT["size_income"]["v31"]),
                      ("V3.2 recommended", CFG["size_income"])):
        m = sum(s * x for s, x in zip(shares, tab))
        say(f"| {name} | {tab[4]} / {tab[5]} / {tab[6]} / {tab[7]} / {tab[8]} | {m:.4f} | "
            f"{tab[8] * CFG['base_income']['Common']:.1f} vs {CFG['base_income']['Rare']} | {tab[8]}x |")


def monte_carlo(n=10_000_000):
    say(f"\n## 4. Monte Carlo: {n:,} rolls per sigma (seed 2032). Only events with >= 30 expected hits are tested.")
    say("| sigma | worst class |z| | >= 1.5x expected / observed | >= 2.0x expected / observed | >= 2.5x | >= 2.85x |")
    say("|---|---|---|---|---|---|")
    rng = np.random.default_rng(2032)
    cuts = np.array(Z_CUTS)
    shares = np.diff([0] + CFG["class_percentiles"] + [1])
    for s in (.15, .20, .25):
        counts = np.zeros(9, dtype=np.int64)
        hits = {}
        for _ in range(n // 1_000_000):
            z = rng.standard_normal(1_000_000)
            counts += np.bincount(np.searchsorted(cuts, z, side="right"), minlength=9)
            size = np.clip(np.exp(s * z), *CFG["size_clamp"])
            for x in (1.5, 2.0, 2.5, 2.85):
                hits[x] = hits.get(x, 0) + int((size >= x).sum())
        zs = (counts - n * shares) / np.sqrt(n * shares * (1 - shares))
        assert np.abs(zs).max() < 5
        cells = []
        for x in (1.5, 2.0, 2.5, 2.85):
            e = n * N.cdf(-math.log(x) / s)
            if e >= 30:
                assert abs(hits[x] - e) < 5 * math.sqrt(e) + 1, (s, x)
                cells.append(f"{e:,.0f} / {hits[x]:,}")
            else:
                cells.append(f"exp. {e:.2f}: exact value only")
        say(f"| {s} | {np.abs(zs).max():.2f} | " + " | ".join(cells) + " |")


def rarity_score():
    say("\n## 5. Rarity score with exact size odds (all one-in-N, multiplied)")
    say("N = tier odds x size odds (1 / two-sided tail, 1 at the median) x coat odds x trait odds")
    tier_odds = {"Common": 2.0, "Uncommon": 3.8, "Rare": 5.5, "Epic": 27, "Legendary": 252}
    say("| Creature | Tier odds | Size | Size odds | Coat | Trait | Score |")
    say("|---|---|---|---|---|---|---|")
    for sp, tier, x, coat, codds, trait, todds in (
            ("Clovertail", "Common", 1.02, "Standard", 1, "-", 1), ("Clovertail", "Common", 2.11, "Standard", 1, "-", 1),
            ("Clovertail", "Common", 2.85, "Standard", 1, "-", 1), ("Lilypaw", "Uncommon", 1.70, "Dusk", 40, "-", 1),
            ("Grovehorn", "Legendary", 1.0, "Standard", 1, "-", 1), ("Grovehorn", "Legendary", 0.62, "Gilded", 400, "Thrifty", 30)):
        z = math.log(x) / .2
        so = 1 / (2 * size_tail(z))
        say(f"| {sp} | {tier} 1 in {tier_odds[tier]} | {x}x | {so:,.1f} | {coat} | {trait} | "
            f"1 in {tier_odds[tier] * so * codds * todds:,.0f} |")
    say("(Tier odds are the V3.2 owned-creature shares from supply.py: rounded.)")


if __name__ == "__main__":
    say("# Size rarity output (V3.2). Generated by tools/sim/v3_2/size_rarity.py")
    _, dau = supply.daily()
    exact()
    variance_compare(dau)
    size_income()
    rarity_score()
    monte_carlo()
    say("\nself-check passed")
    p = os.path.join(HERE, "size_rarity_output.txt")
    open(p, "w", encoding="utf8").write("\n".join(L) + "\n")
    assert os.path.getsize(p) > 1500
    print("\n".join(L))
