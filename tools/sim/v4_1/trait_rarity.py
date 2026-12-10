"""V4.1 trait rarity simulation (PROPOSED values; every number an ASSUMPTION until owner approval and playtests).

  1. hidden-trait tier distributions A/B/C: supply per 1,000 daily players, copies in circulation, chance a player
     ever owns one, share coming from events and bosses
  2. visual traits: species-independent vs species-specific pools (combos and copies per combo)
  3. power balance: effect of every trait on six jobs; no trait may dominate, higher tiers may not out-power
     lower ones by more than 25% in any job
  4. separate odds dimensions for an example creature (exact per dimension; no combined 'score' shown as odds)
Run:  python tools/sim/v4_1/trait_rarity.py   -> trait_rarity_output.txt
"""
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
L = []
say = L.append
TIERS = ["Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythical"]

# ---------------------------------------------------------------- catalogue (PROPOSED)
HIDDEN = {  # name: (tier, effect by job in %)  jobs: income, swarm, skirmish, brute, explore, capture
    "Hardy":          ("Common",    {"swarm": 3, "brute": 3}),
    "Forager":        ("Common",    {"explore": 8}),
    "Homebody":       ("Common",    {"income": 5}),
    "Steady":         ("Common",    {"skirmish": 3, "brute": 2}),
    "Keen":           ("Uncommon",  {"explore": 12, "skirmish": 5}),
    "Swift":          ("Uncommon",  {"skirmish": 6, "brute": 6, "swarm": 4}),
    "Herdmate":       ("Uncommon",  {"income": 8}),
    "Thrifty":        ("Rare",      {"income": 20}),
    "Iron Will":      ("Rare",      {"brute": 14, "swarm": 8}),
    "Pathfinder":     ("Rare",      {"explore": 20}),
    "Gentle Hands":   ("Rare",      {"capture": 12}),
    "Fortune Keeper": ("Epic",      {"explore": 18, "capture": 8}),
    "Pack Leader":    ("Epic",      {"swarm": 12, "skirmish": 8, "brute": 6}),
    "Second Wind":    ("Epic",      {"brute": 16, "swarm": 6}),
    "Eternal Bond":   ("Legendary", {"swarm": 9, "skirmish": 9, "brute": 9}),
    "Echo":           ("Legendary", {"swarm": 14, "skirmish": 6, "brute": 8}),
    "Tamer's Calm":   ("Legendary", {"capture": 15}),
    "Wildheart":      ("Mythical",  {"explore": 18, "skirmish": 6, "brute": 6}),
    "Kindred":        ("Mythical",  {"swarm": 9, "skirmish": 9, "brute": 9}),
    "Herdcaller":     ("Mythical",  {"capture": 14, "explore": 10}),
}
VISUAL = {  # name: (tier, chance per wild spawn, pool, effect)
    "Verdant":    ("Uncommon",  0.030,  "Meadow, Pine Ridge", {"explore": 12}),
    "Luminous":   ("Uncommon",  0.025,  "Meadow, Wetland",    {"income": 8, "explore": 6}),
    "Frostbound": ("Rare",      0.010,  "Pine Ridge, Wetland", {"skirmish": 8, "swarm": 6}),
    "Ironhide":   ("Rare",      0.010,  "Quad-L rigs",         {"brute": 12, "swarm": 6}),
    "Aurum":      ("Legendary", 0.0005, "all",                 {"income": 15}),
    "Astral":     ("Mythical",  0.00005, "all",                {"explore": 10, "skirmish": 8}),
}
JOBS = ["income", "swarm", "skirmish", "brute", "explore", "capture"]
DIST = {  # hidden tier distribution at inspection (every creature gets exactly one hidden trait)
    "A soft":       [0.50, 0.28, 0.14, 0.06, 0.018, 0.002],
    "B steep":      [0.60, 0.25, 0.10, 0.04, 0.009, 0.001],
    "C very steep": [0.62, 0.25, 0.095, 0.03, 0.0045, 0.0005],
}
STYLE = {"Casual": (0.50, 1.3), "Regular": (0.35, 4.0), "Dedicated": (0.15, 12.0)}   # share, catches/day (ASSUMPTION)
EVENT_SHARE = 0.05          # share of catches stamped with an event table (Epic+ weights x2)
BOSS_PER_1000 = 3.0         # Guardian captures per 1,000 daily players per day (ASSUMPTION)
BOSS_TABLE = [0, 0, 0.60, 0.28, 0.10, 0.02]   # Guardian pool: Rare floor, Mythical 2%


def event_table(d):
    w = [p * (2 if i >= 3 else 1) for i, p in enumerate(d)]
    s = sum(w)
    return [x / s for x in w]


def part1():
    say("## 1. Hidden trait tiers: supply per 1,000 daily players")
    catches = sum(n * c for n, c in STYLE.values()) * 1000
    say(f"Catches per day per 1,000 daily players: {catches:,.0f} (Casual 1.3, Regular 4, Dedicated 12 per player; "
        f"ASSUMPTION from the V4 relic sim). Events stamp {EVENT_SHARE:.0%} of catches; Guardians add "
        f"{BOSS_PER_1000:.0f}/day. Every creature gets one hidden trait at its first inspection.")
    for name, d in DIST.items():
        e = event_table(d)
        per_day = [catches * ((1 - EVENT_SHARE) * d[i] + EVENT_SHARE * e[i]) + BOSS_PER_1000 * BOSS_TABLE[i]
                   for i in range(6)]
        n_traits = {t: sum(1 for v in HIDDEN.values() if v[0] == t) for t in TIERS}
        say(f"\n### Distribution {name}: " + ", ".join(f"{t} {p:.2%}" for t, p in zip(TIERS, d)))
        say("| Tier | New per day | Of which events / bosses | Copies after 180 d | Copies of ONE trait after 180 d | "
            "P(Casual owns >= 1 by d180) | P(Regular) | P(Dedicated) |")
        say("|---|---|---|---|---|---|---|---|")
        for i, t in enumerate(TIERS):
            ev = catches * EVENT_SHARE * e[i]
            bo = BOSS_PER_1000 * BOSS_TABLE[i]
            p_one = (1 - EVENT_SHARE) * d[i] + EVENT_SHARE * e[i]
            own = {s: 1 - (1 - p_one) ** (c * 180) for s, (_, c) in STYLE.items()}
            say(f"| {t} | {per_day[i]:,.1f} | {(ev + bo) / per_day[i]:.0%} | {per_day[i] * 180:,.0f} | "
                f"{per_day[i] * 180 / n_traits[t]:,.0f} | {own['Casual']:.0%} | {own['Regular']:.0%} | {own['Dedicated']:.0%} |")
        if name.startswith("C"):  # the recommended table (V4.2 fix: was B)
            keep = (own_by := {s: [1 - (1 - ((1 - EVENT_SHARE) * d[i] + EVENT_SHARE * e[i])) ** (c * 180)
                                   for i in range(6)] for s, (_, c) in STYLE.items()}, per_day)
    own_by, per_day_b = keep
    say(f"\nReading (C, recommended): by day 180 a Regular player owns at least one Legendary trait with chance "
        f"{own_by['Regular'][4]:.0%} and a Mythical with {own_by['Regular'][5]:.0%}; Casual {own_by['Casual'][4]:.0%} / "
        f"{own_by['Casual'][5]:.0%}. Each Mythical trait has ~{per_day_b[5] * 180 / 3:,.0f} copies per 1,000 daily "
        f"players after 180 days. Hoarding sealed creatures for events gains nothing: the table is stamped at capture.")


def part2():
    say("\n## 2. Visual traits: species-independent vs species-specific pools")
    say("| Trait | Tier | Chance per spawn | Pool (specific) | Species able, independent / specific | "
        "Copies per species after 180 d (independent / specific) |")
    say("|---|---|---|---|---|---|")
    catches = sum(n * c for n, c in STYLE.values()) * 1000 * 180
    hab = {"Meadow": 4, "Wetland": 4, "Pine Ridge": 4}
    for name, (tier, p, pool, _) in VISUAL.items():
        if pool == "all":
            k = 12
        elif pool == "Quad-L rigs":
            k = 4
        else:
            k = sum(hab[h.strip()] for h in pool.split(","))
        # specific pools keep the same overall chance among eligible species (so the trait is denser there)
        say(f"| {name} | {tier} | {p:.3%} | {pool} | 12 / {k} | {catches * p / 12:,.0f} / {catches * p / k:,.0f} |")
    say("V4.2 correction: the per-species column above splits copies evenly over eligible species, and the ~7.6% total "
        "ignores eligibility. tools/sim/v4_2/trait_validation.py has the spawn-weighted figures (4.7% with Ironhide at 4%).")
    say("Reading: species-specific pools create 'impossible combos' (no Frostbound Sunstag) that give each biome "
        "its own trait identity and make cross-biome trades meaningful; Aurum and Astral stay universal so every "
        "species can carry a crown jewel. Total visual-trait chance ~7.6% per wild spawn.")


def part3():
    say("\n## 3. Power balance across six jobs (effect in %; capped by the V4 combat caps)")
    allt = {**{k: (v[0], v[1], "hidden") for k, v in HIDDEN.items()},
            **{k: (v[0], v[3], "visual") for k, v in VISUAL.items()}}
    say("| Job | Top 3 traits (tier, %) | Best Common/Uncommon | Best Rare/Epic | Best Legendary/Mythical | Top tier / mid tier |")
    say("|---|---|---|---|---|---|")
    tops = {}
    for j in JOBS:
        ranked = sorted(allt.items(), key=lambda kv: -kv[1][1].get(j, 0))
        top3 = [(k, v[0], v[1].get(j, 0)) for k, v in ranked[:3] if v[1].get(j, 0) > 0]
        for k, _, _ in top3[:1]:
            tops[k] = tops.get(k, 0) + 1
        best = lambda tiers: max([v[1].get(j, 0) for v in allt.values() if v[0] in tiers] or [0])
        lo, mid, hi = best(("Common", "Uncommon")), best(("Rare", "Epic")), best(("Legendary", "Mythical"))
        ratio = hi / mid if mid else float("inf")
        say(f"| {j} | " + ", ".join(f"{k} ({t[0]}, {x})" for k, t, x in top3) + f" | {lo} | {mid} | {hi} | {ratio:.2f} |")
        assert ratio <= 1.25 + 1e-9, f"top tier dominates {j}"
    assert max(tops.values()) <= 2, "one trait is best at more than two jobs"
    assert all(max(e.values()) <= 25 for _, e, _ in allt.values()), "a trait exceeds +25% in a job"
    say("Checks passed: in every job the best Legendary/Mythical is at most 1.25x the best Rare/Epic; no trait is "
        "the single best at more than two jobs; no trait exceeds +25% in any job. Higher tiers are broader or "
        "unique (two jobs, synergy, new mechanic), not stronger.")


def part4():
    say("\n## 4. Example inspection card: separate dimensions (exact per dimension, never multiplied into a 'score')")
    say("| Dimension | Value | Odds (exact for that dimension) |")
    say("|---|---|---|")
    for row in (("Species", "Pinecub (Common)", "from its spawn table (example)"),
                ("Size", "1.62x, Huge", "Among the largest 0.80% of Pinecubs"),
                ("Coat", "Dusk", "1 in 40"),
                ("Visual trait", "Frostbound (Rare)", "1 in 100 per wild spawn in its pool"),
                ("Hidden trait (revealed)", "Iron Will (Rare)", "table C: Rare tier 9.5%, 1 of 4 Rare traits: 1 in 42"),
                ("Temperament", "Territorial", "from the species temperament table"),
                ("Provenance", "Wild capture, Copper Relic, 22% HP, attempt 2, Pine Ridge", "-")):
        say(f"| {row[0]} | {row[1]} | {row[2]} |")
    say("The collectible index (ranking only) may combine dimensions; the card labels it 'Collectible rank', never 'odds'.")


if __name__ == "__main__":
    say("# Trait rarity output (V4.1). Generated by tools/sim/v4_1/trait_rarity.py. All values PROPOSED.")
    for p in (part1, part2, part3, part4):
        p()
    for d in DIST.values():
        assert abs(sum(d) - 1) < 1e-9 and abs(sum(event_table(d)) - 1) < 1e-9
    assert abs(sum(BOSS_TABLE) - 1) < 1e-9
    # inspection-time generation from the table stamped at capture: sampled tiers match the table
    R = random.Random(1)
    d = DIST["C very steep"]
    counts = [0] * 6
    N = 400000
    for _ in range(N):
        counts[R.choices(range(6), weights=d)[0]] += 1
    for i in range(4):  # common tiers: sampling error well under 0.5 points
        assert abs(counts[i] / N - d[i]) < 0.005, (TIERS[i], counts[i] / N)
    say(f"\nself-checks passed: tier tables sum to 1 (base, event, boss); power-balance asserts (section 3); "
        f"sampler matches table C ({N:,} draws)")
    out = os.path.join(HERE, "trait_rarity_output.txt")
    open(out, "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))
