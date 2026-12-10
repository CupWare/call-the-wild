"""V3.1 size and supply audit. Writes its own output to size_supply_audit_output.txt (next to this file).

1. Exact (analytic) class bounds, one-in-N values, tails and clamp effects for sigma .15/.20/.25.
2. A 10,000,000-roll Monte Carlo check of every class and of the visible tails.
3. Size-gate access: how many creatures a player needs before owning one that opens each gate.
4. Creature supply from the shared event model (migration_model.py): spawned vs visible vs claimed,
   Follower / Straggler / Leader / Tracking rewards, per session and per DAU, per species at DAU levels.

Run:  python tools/sim/v3_1/size_supply_audit.py      (numpy + scipy; ~1-2 min)
"""
import os
import sys
from statistics import mean

import numpy as np
from scipy.stats import norm

sys.path.insert(0, os.path.dirname(__file__))
import migration_model as mm  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "size_supply_audit_output.txt")
_lines = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    _lines.append(s)


MIN_SIZE, MAX_SIZE = 0.25, 4.0
SIGMAS = {"Low .15": .15, "Standard .20": .20, "High .25": .25}
BOUNDS = [0, 1e-4, 1e-3, 1e-2, .15, .85, .99, .999, .9999, 1]


def one_in(p):
    return f"1 in {1 / p:,.0f}" if p > 0 else "never"


def analytic():
    say("## 1. Exact size classes (analytic). Percentile = P(size <= x).")
    for name, s in SIGMAS.items():
        say(f"\n### sigma {name}")
        say("| Class | Percentile band | Size band | Share | One in |")
        say("|---|---|---|---|---|")
        for i, cls in enumerate(mm.CLASSES):
            lo, hi = BOUNDS[i], BOUNDS[i + 1]
            a = MIN_SIZE if lo == 0 else np.exp(s * norm.ppf(lo))
            b = MAX_SIZE if hi == 1 else np.exp(s * norm.ppf(hi))
            share = hi - lo
            say(f"| {cls} | {lo:.4%}-{hi:.4%} | {a:.3f}-{b:.3f}x | {share:.4%} | {one_in(share)} |")
        say(f"  clamp: P(roll beyond 4.0x) = {one_in(norm.sf(np.log(MAX_SIZE) / s))} per side")
    s = .20
    say("\n### One-in-N at sigma .20 (reproducible: P = Phi(-|ln x| / sigma))")
    say("| Size | Upper tail P(>= x) | Matching small size | Lower tail P(<= 1/x) | Either tail |")
    say("|---|---|---|---|---|")
    for x in (1.5, 2.0, 2.5, 2.85, 3.0):
        up = norm.sf(np.log(x) / s)
        say(f"| {x}x | {one_in(up)} | {1 / x:.3f}x | {one_in(norm.cdf(np.log(1 / x) / s))} | {one_in(2 * up)} |")
    assert abs(1 / norm.sf(np.log(2.85) / s) - 12_227_473) < 1e3          # owner's anchor
    assert round(1 / (2 * norm.sf(np.log(2.0) / s))) == 1891               # both tails of 2.0x
    say("\n### Classification checks (sigma .20)")
    for x in (0.41, 0.475, 0.48, 0.54, 1.75, 2.10):
        p = norm.cdf(np.log(x) / s)
        cls = mm.CLASSES[int(np.searchsorted(BOUNDS[1:-1], p, side="right"))]
        say(f"  {x}x -> percentile {p:.6%} -> {cls}")
    assert mm.CLASSES[int(np.searchsorted(BOUNDS[1:-1], norm.cdf(np.log(.41) / s), side="right"))] == "Microscopic"


def monte_carlo(n=10_000_000, seed=2027):
    say(f"\n## 2. Monte Carlo: {n:,} rolls, sigma .20, clamp 0.25-4.0 (seed {seed})")
    rng = np.random.default_rng(seed)
    counts = np.zeros(9, dtype=np.int64)
    tails = {k: 0 for k in (">=1.5x", ">=2.0x", ">=2.5x", ">=2.85x", "<=0.5x", "<=0.4x")}
    chunk = 1_000_000
    for _ in range(n // chunk):
        size = np.clip(np.exp(.20 * rng.standard_normal(chunk)), MIN_SIZE, MAX_SIZE)
        pct = norm.cdf(np.log(size) / .20)
        counts += np.bincount(np.searchsorted(BOUNDS[1:-1], pct, side="right"), minlength=9)
        tails[">=1.5x"] += int((size >= 1.5).sum()); tails[">=2.0x"] += int((size >= 2.0).sum())
        tails[">=2.5x"] += int((size >= 2.5).sum()); tails[">=2.85x"] += int((size >= 2.85).sum())
        tails["<=0.5x"] += int((size <= .5).sum()); tails["<=0.4x"] += int((size <= .4).sum())
    say("| Class | Expected | Observed | z-score |")
    say("|---|---|---|---|")
    worst = 0
    for i, cls in enumerate(mm.CLASSES):
        p = BOUNDS[i + 1] - BOUNDS[i]
        exp, sd = n * p, np.sqrt(n * p * (1 - p))
        z = (counts[i] - exp) / sd
        worst = max(worst, abs(z))
        say(f"| {cls} | {exp:,.0f} | {counts[i]:,} | {z:+.2f} |")
    assert worst < 5, worst
    exact = {">=1.5x": norm.sf(np.log(1.5) / .2), ">=2.0x": norm.sf(np.log(2) / .2), ">=2.5x": norm.sf(np.log(2.5) / .2),
             ">=2.85x": norm.sf(np.log(2.85) / .2), "<=0.5x": norm.cdf(np.log(.5) / .2), "<=0.4x": norm.cdf(np.log(.4) / .2)}
    say("| Tail | Expected count | Observed | Note |")
    say("|---|---|---|---|")
    for k, v in tails.items():
        e = n * exact[k]
        note = "MC cannot resolve (expected < 30); use the exact value" if e < 30 else "agrees" if abs(v - e) < 5 * np.sqrt(e) + 1 else "CHECK"
        say(f"| {k} | {e:,.1f} | {v:,} | {note} |")
        assert note != "CHECK", k


def gate_access():
    say("\n## 3. Size gates: chance a player owns at least one qualifying creature")
    gates = {"Small or smaller (15%)": .15, "Large or bigger (15%)": .15, "Tiny or smaller (1%)": .01,
             "Huge or bigger (1%)": .01, "Pocket or smaller (0.1%)": .001, "Colossal or bigger (0.1%)": .001}
    owned = (10, 30, 100, 300, 1000, 3000)
    say("| Gate | " + " | ".join(f"{n} creatures" for n in owned) + " |")
    say("|---|" + "---|" * len(owned))
    for g, q in gates.items():
        say(f"| {g} | " + " | ".join(f"{1 - (1 - q) ** n:.0%}" for n in owned) + " |")


def supply(hours=1500, seed=11):
    say(f"\n## 4. Supply from the shared event model ({hours:,} server-hours, seed {seed})")
    m = mm.Model(seed)
    herds, rewards, agents = m.run_server(0, hours * 3600, warmup=1800)
    H = len(herds)
    tot = {k: sum(h[k] for h in herds) for k in ("spawned", "follower", "straggler", "leader", "unclaimed", "present", "pledgers")}
    say(f"  herds {H:,} ({H / hours:.1f}/h; Grand {sum(h['grand'] for h in herds) / H:.0%}), mean players present {tot['present'] / H:.2f}")
    say(f"  per herd: spawned 11 | claimed {(tot['follower'] + tot['straggler'] + tot['leader']) / H:.2f} "
        f"(Follower {tot['follower'] / H:.2f}, Straggler {tot['straggler'] / H:.2f}, Leader {tot['leader'] / H:.3f}) "
        f"| unclaimed {tot['unclaimed'] / H:.2f} | pledgers {tot['pledgers'] / H:.2f}")
    assert abs(H / hours - 10) < 0.05
    assert all(h["follower"] + h["straggler"] + h["leader"] + h["unclaimed"] == 11 for h in herds)  # conservation
    assert all(h["leader"] <= 1 for h in herds)
    # per-session rewards by style (agents fully inside the window)
    by = {}
    for a in agents:
        if a["join"] < 1800 or a["leave"] > hours * 3600 - 1800:
            continue
        by.setdefault(a["style"], []).append(len(rewards[a["id"]]))
    say("| Style | Session | Herd rewards / session (mean) | Herds per session (one reward each, max) |")
    say("|---|---|---|---|")
    per_session = {}
    for s, (sh, n, mins) in mm.STYLES.items():
        per_session[s] = mean(by[s])
        say(f"| {s} | {mins} min | {per_session[s]:.2f} | {(mins * 60 + 208) / 360:.2f} visible |")
    # tracking yield per session
    trail = {}
    for s, (sh, n, mins) in mm.STYLES.items():
        first = mean(len(m.trails(mins, True)) for _ in range(20000))
        later = mean(len(m.trails(mins, False)) for _ in range(20000))
        trail[s] = first + (n - 1) * later
    # per DAU per day
    herd_day = sum(sh * n * per_session[s] for s, (sh, n, mins) in mm.STYLES.items())
    trail_day = sum(sh * trail[s] for s, (sh, n, mins) in mm.STYLES.items())
    say(f"\n  Per DAU per day: herd rewards {herd_day:.2f} + Tracking {trail_day:.2f} = {herd_day + trail_day:.2f} creatures")
    for s, (sh, n, mins) in mm.STYLES.items():
        say(f"    {s}: {n} x {mins} min -> herds {n * per_session[s]:.1f} + tracks {trail[s]:.1f} = {n * per_session[s] + trail[s]:.1f}/day")
    # tier shares (herd rewards by source and tier, from the server run)
    src = {}
    for a in agents:
        for c in rewards[a["id"]]:
            src[(c["src"], c["tier"])] = src.get((c["src"], c["tier"]), 0) + 1
    herd_total = sum(src.values())
    tiers = {t: 0.0 for t in mm.BASE}
    for (s_, t), v in src.items():
        tiers[t] += herd_day * v / herd_total
    tr_mix = {t: 0.0 for t in mm.BASE}
    for t, p in zip(mm.TRAIL_T[0], mm.TRAIL_T[1]):
        tr_mix[t] += p * (1 - m.team_cover)
    for t, p in zip(mm.TRAIL_T_MATCHED[0], mm.TRAIL_T_MATCHED[1]):
        tr_mix[t] += p * m.team_cover
    for t in tiers:
        tiers[t] += trail_day * tr_mix[t]
    total = sum(tiers.values())
    say("  tier shares of owned creatures: " + ", ".join(f"{t} 1 in {total / v:,.1f}" for t, v in tiers.items()))
    say("  sources: " + ", ".join(f"{k[0]}/{k[1]} {v / herd_total:.1%}" for k, v in sorted(src.items())))
    n_sp = {"Common": 3, "Uncommon": 3, "Rare": 3, "Epic": 2, "Legendary": 1}
    s = .20
    say("\n| DAU | Owned/day (all) | Per Common species/day | Titanic Common/month | Titanic Legendary/month | >=2.0x Legendary/month | >=2.85x one Rare species/year |")
    say("|---|---|---|---|---|---|---|")
    for dau in (1_000, 10_000, 100_000, 1_000_000):
        day = dau * total
        c = dau * tiers["Common"] / 3
        lg = dau * tiers["Legendary"]
        r = dau * tiers["Rare"] / 3
        say(f"| {dau:,} | {day:,.0f} | {c:,.0f} | {c * 1e-4 * 30:,.1f} | {lg * 1e-4 * 30:,.2f} | "
            f"{lg * norm.sf(np.log(2) / s) * 30:,.2f} | {r * norm.sf(np.log(2.85) / s) * 365:,.3f} |")
    return total


def visible(hours=400, seed=5):
    say("\n## 5. What one player sees (visible herd creatures + own Tracking dens), random join times")
    m = mm.Model(seed)
    for mins in (15, 45):
        seen, huge, col, two = [], 0, 0, 0
        N = 4000
        for i in range(N):
            t0 = m.R.uniform(0, 3600 * 24)
            k0 = int((t0 - mm.VIS[1]) // mm.CYCLE) + 1
            k1 = int((t0 + mins * 60 - mm.VIS[0]) // mm.CYCLE)
            herds = max(0, k1 - k0 + 1)
            dens = len(m.trails(mins, False))
            n = herds * 11 + dens
            seen.append(herds)
            zs = [m.R.gauss(0, 1) for _ in range(n)]
            huge += any(z >= norm.ppf(.99) for z in zs)
            col += any(z >= norm.ppf(.999) for z in zs)
            two += any(z >= np.log(2) / .2 for z in zs)
        say(f"  {mins} min: herds visible {mean(seen):.2f} | P(>=1 Huge+) {huge / N:.1%} | P(>=1 Colossal+) {col / N:.1%} | P(>=1 >=2.0x) {two / N:.2%}")


if __name__ == "__main__":
    analytic()
    gate_access()
    monte_carlo()
    total = supply()
    visible()
    say("\nself-check passed")
    with open(OUT, "w", encoding="utf8") as f:
        f.write("\n".join(_lines) + "\n")
    assert os.path.getsize(OUT) > 1000, "output file is empty"
