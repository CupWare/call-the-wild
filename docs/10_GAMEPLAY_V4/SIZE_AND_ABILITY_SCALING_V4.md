# Size and ability scaling V4 (PROPOSED)

The size roll itself is unchanged: log-normal, σ 0.20, raw z stored at mint, immutable, never rerolled by growth (D-002 APPROVED; D-008, A-04 PROPOSED). V4 adds gameplay **roles** from size, each with its own capped formula.

Results come from [v4_balance_output.txt §1, §3](../../tools/sim/v4/v4_balance_output.txt), run in V4.

## 1. The perk value M (one number per creature, from its stored z)
| Size | z | Class | A: owner, min(1.35, 1+0.20·\|log2 s\|) | B: rarity-based | **C: class steps (recommended)** |
|---|---|---|---|---|---|
| 0.35× | −5.25 | Microscopic | 1.30 | 1.30 | 1.30 |
| 0.50× | −3.47 | Pocket | 1.20 | 1.17 | 1.25 |
| 0.75× | −1.44 | Small | 1.08 | 1.05 | 1.08 |
| 1.00× | 0 | Normal | 1.00 | 1.00 | 1.00 |
| 1.50× | +2.03 | Large | 1.12 | 1.07 | 1.08 |
| 2.00× | +3.47 | Colossal | 1.20 | 1.17 | 1.25 |
| 2.85× | +5.24 | Titanic | 1.30 | 1.30 | 1.30 |

**Share of all wild creatures that reach each level:**

| Formula | Median | ≥ 1.05 | ≥ 1.10 | ≥ 1.20 | ≥ 1.30 |
|---|---|---|---|---|---|
| A (owner start) | 1.039 | 38.6% | 8.3% | 0.05% | ~0 |
| B | 1.000 | 11.9% | 1.2% | 0.01% | ~0 |
| C | 1.000 | 30% | 2% | 0.2% | 0.02% |

**Finding:** with σ 0.20, exact sizes like 0.35× and 2.85× are 1-in-12-to-13-million rolls (the Microscopic and Titanic *classes* are 1 in 10,000 each; V4.2.2). Formula A gives the typical creature a muddy +4%, and almost nobody sees the headline values.

**Recommendation: C.**
- Each class has one readable number ("Huge: +18%"), and Normal creatures (70%) are plainly Normal.
- A 1-in-100 Huge or Tiny feels clearly different.
- The top values stay as rare as the rolls that earn them.

## 2. Two directions: small and large specialise differently
Let **k = M − 1**. **Large side** (z > 0): `big = k`, `small = 0`. **Small side** (z < 0): `small = k`, `big = 0`.

| Ability | Formula | Cap | Who benefits |
|---|---|---|---|
| Basic and special damage | tier_stat × (1 + 1.0·big) | ×1.50 total (with every other source) | Large+ |
| Knockback | 1 + 4·big → stagger chance per basic hit 0.12·(kb−1) | 80% per special | Large+ (interrupts chargers) |
| Area: targets per basic attack | 1 + min(2, ⌊10·big⌋) | 3 targets | Huge+ (2), Colossal+ (3) |
| Damage reduction from body mass | 0.3·big | 30% total with traits | Large+ |
| Hitbox (area hits taken) | × (1 + 0.6·big) | × 1.6 | Large+ (a drawback) |
| Special cooldown reduction | 1.5·small (+ Swift 0.15) | 35% | Small− |
| Evasion (chance to avoid a hit) | 1.2·small | 25% | Small− |
| Precision (ignores enemy evasion) | 2.5·small (+ Keen 0.15) | 90% | Small− |
| Environment, binary by class | Burrow passages: Small and below. Shove logs: Normal (light), Large; boulders and sealed gates: Huge+. Rope bridges and thin ice: up to Large (slow) | — | Both ends |
| Sanctuary income | V3 size_income by class (unchanged) | V3 values | Both ends |
| Visual scale | exp(0.20·z) × species base (unchanged) | clamp 0.25-4.0× | — |
| Rarity | Exact one-sided tail from z (V3.2.2) | — | — |

These six systems are computed **independently**. There's no global "size multiplier" applied to every stat.

## 3. When small beats big, and the reverse (simulated)
Common companions with no trait, mean time to win (lower is better) and damage taken:

| Encounter | Tiny (1 in 100) | Normal | Titanic (1 in 10k) | *Normal Legendary* | Best |
|---|---|---|---|---|---|
| Swarm of 3 | 14 s / 233 | 12 s / 285 | **6 s / 156** | 10 s / 211 | Big (area) |
| Evasive skirmisher | **10 s / 128** | 13 s / 209 | 10 s / 184 | 11 s / 176 | Small (precision, evasion) |
| Single brute (charger) | 21 s / 248 | 22 s / 300 | 22 s / 274 | 21 s / 296 | Even: dodging decides, not size |
| Burrow den, nook loot | only Small− | — | — | — | Small |
| Boulder gate | — | — | only Huge+ | — | Big |

**Result:**
- **Neither end wins everywhere.** A Titanic Common clears swarms faster than a Normal Legendary; a Tiny Common beats it against evasive targets.
- **Brutes reward player skill** (dodging) more than size. That's intended: fights shouldn't be decided only by what you own.

## 4. Growth stage (D-011) also scales combat
| Stage | Combat stats | Income |
|---|---|---|
| Young | ×0.80 | ×0.5 |
| Adult | ×1.00 | ×1.0 |
| Elder | ×1.10 | ×1.25 |

There's no separate XP or level system. Growth never touches z.
