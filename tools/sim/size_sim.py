"""Size-roll simulation for Call the Wild.

Model (PROPOSED, see docs/02_GAME_DESIGN/SIZE_RANDOMIZATION.md):
  size = clamp(exp(sigma * z), MIN, MAX), z ~ N(0,1)   (log-normal, median 1.00x)
  Size Class comes from the roll's percentile, so every species shares one rarity table.

Run:  python tools/sim/size_sim.py   (needs numpy + scipy)
"""
import numpy as np
from scipy.stats import norm

MIN_SIZE, MAX_SIZE = 0.25, 4.0
N = 10_000_000
rng = np.random.default_rng(20261210)

# Percentile bands (lower bound inclusive). Symmetric in log-space.
CLASSES = [
    ("Microscopic", 0.0, 0.0001),
    ("Pocket", 0.0001, 0.001),
    ("Tiny", 0.001, 0.01),
    ("Small", 0.01, 0.15),
    ("Normal", 0.15, 0.85),
    ("Large", 0.85, 0.99),
    ("Huge", 0.99, 0.999),
    ("Colossal", 0.999, 0.9999),
    ("Titanic", 0.9999, 1.0),
]


def size_at(p, sigma):
    return float(np.clip(np.exp(sigma * norm.ppf(p)), MIN_SIZE, MAX_SIZE))


def thresholds(sigma):
    print(f"\n### sigma = {sigma}")
    print("| Class | Percentile band | Odds (1 in N) | Size range |")
    print("|---|---|---|---|")
    for name, lo, hi in CLASSES:
        lo_s = MIN_SIZE if lo == 0 else size_at(lo, sigma)
        hi_s = MAX_SIZE if hi == 1 else size_at(hi, sigma)
        print(f"| {name} | {lo*100:.2f}%-{hi*100:.2f}% | {1/(hi-lo):,.0f} | {lo_s:.2f}x-{hi_s:.2f}x |")
    for target in (2.0, 2.5, 2.85, 3.0, 0.5, 0.35):
        z = np.log(target) / sigma
        p = norm.sf(z) if target > 1 else norm.cdf(z)
        print(f"P(size {'>=' if target > 1 else '<='} {target}x) = 1 in {1/p:,.0f}")


def monte_carlo(sigma):
    z = rng.standard_normal(N)
    sizes = np.clip(np.exp(sigma * z), MIN_SIZE, MAX_SIZE)
    pct = norm.cdf(z)
    print(f"\nMonte Carlo, sigma={sigma}, N={N:,}")
    for name, lo, hi in CLASSES:
        got = np.mean((pct >= lo) & (pct < hi))
        exp = hi - lo
        print(f"  {name:12s} expected {exp:.6f} got {got:.6f}")
        # self-check: within 5 standard errors (the 1-in-10,000 bands have ~1,000 samples)
        se = np.sqrt(exp * (1 - exp) / N)
        assert abs(got - exp) < 5 * se + 1e-9, name
    print(f"  max={sizes.max():.2f}x min={sizes.min():.2f}x median={np.median(sizes):.3f}x")


def uniform_comparison():
    # Why NOT uniform 0.5-3.0: a 2.85x would be about 1 in 17 - worthless.
    p = (3.0 - 2.85) / (3.0 - 0.5)
    print(f"\nUniform 0.5-3.0x: P(>=2.85x) = 1 in {1/p:.0f}  (rare sizes become common)")


def supply(rolls_per_day):
    print(f"\nExpected daily supply at {rolls_per_day:,} rolls/day (all species combined):")
    for name, lo, hi in CLASSES:
        print(f"  {name:12s} {rolls_per_day*(hi-lo):,.1f}/day")


if __name__ == "__main__":
    for s in (0.15, 0.20, 0.25):
        thresholds(s)
    monte_carlo(0.20)
    uniform_comparison()
    supply(1_000_000)
    print("\nself-check passed")
