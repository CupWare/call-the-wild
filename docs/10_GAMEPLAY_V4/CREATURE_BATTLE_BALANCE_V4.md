# Creature battle balance V4 (PROPOSED; every value an ASSUMPTION until playtested)

**Source:** [v4_balance.py §3](../../tools/sim/v4/v4_balance.py), a duel model with 400 fights per cell. It ran in V4 and its self-checks passed.

**What the model includes:** auto-attacks every 1.2 s, special every 10 s × (1 − CDR), enemy telegraphs dodged at the player's dodge rate, evasion, damage reduction, knockback stagger, and area targets.

## 1. Base stats
| Stat | Value | Notes |
|---|---|---|
| Tier stat (damage and health factor) | Common 1.00, Uncommon 1.04, Rare 1.08, Epic 1.14, Legendary 1.20 | Deliberately narrow: individuals matter more than tier |
| Companion health | 700 × tier × growth stage | |
| Basic hit | 45 × damage factor, every 1.2 s | |
| Special | 200 × damage factor, 10 s cooldown | |
| Player health | 500 | Enemies split hits between player and companion |
| Growth stage | Young 0.80 / Adult 1.00 / Elder 1.10 | |

## 2. Caps (asserted in the simulation)
> **V4.2 proposed change:** within a stat, bonuses now **add** and pass through a **soft cap**, `cap × (1 − e^(−raw/cap))`. Also proposed: one control per special, a 4 s control DR window, and bosses resisting 75% of control. See [TRAIT_RARITY_VALIDATION_V4_2 §6](TRAIT_RARITY_VALIDATION_V4_2.md#6-combined-attribute-stacking). The caps themselves are unchanged.

| Quantity | Cap | Sources that stack into it |
|---|---|---|
| Damage factor | ×1.50 | Tier × size power × growth × support bonus |
| Damage reduction | 30% | Body mass (large) + Resilient + support |
| Cooldown reduction | 35% | Small size + Swift + support |
| Evasion | 25% | Small size |
| Precision | 90% of the enemy's evasion ignored | Small size + Keen |
| Capture probability | 95% / 60% / 35% | See capture doc |

The strongest combination checked (Legendary, Titanic or Microscopic, Swift) stays inside every cap.

## 3. Results: size × trait (Common companion)
Time to win (s) / damage taken. Lower is better.

| Companion | Swarm of 3: no trait | Swarm: Resilient | Skirmisher: no trait | Skirmisher: Keen | Brute: no trait | Brute: Swift |
|---|---|---|---|---|---|---|
| Tiny (1 in 100) | 14 / 233 | 14 / 196 | **10 / 128** | **9 / 120** | 21 / 248 | 20 / 215 |
| Small | 13 / 269 | 13 / 225 | 11 / 160 | 10 / 147 | 21 / 279 | 22 / 277 |
| Normal | 12 / 285 | 12 / 241 | 13 / 209 | 12 / 200 | 22 / 300 | 22 / 310 |
| Large | 10 / 235 | 10 / 199 | 12 / 192 | 11 / 182 | 21 / 287 | 19 / 269 |
| Huge (1 in 100) | 7 / 171 | 7 / 145 | 11 / 185 | 10 / 178 | 22 / 275 | 18 / 236 |
| Titanic (1 in 10k) | **6 / 156** | **6 / 129** | 10 / 184 | 10 / 185 | 22 / 274 | **18 / 231** |
| *Normal Legendary* | 10 / 211 | | 11 / 176 | | 21 / 296 | |

**What the numbers show:**
- **Combinations create reasons to collect:**
  - Titanic + Resilient is the swarm tank: least damage taken.
  - Tiny + Keen is the skirmisher hunter.
  - Titanic/Huge + Swift staggers brutes most often: fastest brute kill.
- **A Common with the right size beats a plain Legendary in its job.** Tier only adds up to 20%.
- **The weak spots, and what's needed:**
  - Against brutes, size changes time-to-win by under 20%: player dodging dominates. Intended, but brutes need one *size-specific* mechanic, or big creatures feel no different there. Proposal: Huge+ can block a charge head-on (a stagger window). Prototype-test it.
  - Swift on a Normal companion against swarms is slightly *worse* (16 s): special-first targeting splits damage. That's a targeting quirk to fix in the design, not a trait problem.
- **Losses** are 0-4% in these fights. Normal wild encounters are tuned to be won; danger comes from Elites and bosses.

## 4. Mobile vs PC
| Dodge success | Time to win | Damage taken | Losses |
|---|---|---|---|
| Mobile 70% (ASSUMPTION) | 22.3 s | 353 | 0.5% |
| Mobile with assist (0.8 s telegraphs + 0.35 s i-frames) ≈ 77% | 21.6 s | 297 | 0.1% |
| PC 80% (ASSUMPTION) | 22.0 s | 263 | 0.3% |

- **The assist is required:** without it, mobile players take a third more damage.
- **The real dodge rates per platform are unknown.** Measuring them is a prototype success criterion.

## 5. Not modelled (validate in the prototype)
Movement, positioning, terrain, latency, multi-player fights, boss phases and player error beyond dodging. The model ranks *design options*. It doesn't predict feel.
