# Trait rarity validation V4.2 (PROPOSED; every probability and effect value awaits owner approval)

> **V4.2.2:** the economy, size-rarity, hard-encounter and Eternal Bond corrections are in the [V4.2.2 review](FINAL_TECHNICAL_REVIEW_V4_2_2.md).
>
> **V4.2.1 corrections:** [TRAIT_VALIDATION_V4_2_1](TRAIT_VALIDATION_V4_2_1.md) fixes this report's simulation details:
> - the any-visual-trait figure is 4.69% per spawn (not 4.5%);
> - Kindred marks are per target;
> - Herdcaller is worded as an *attempt*;
> - supports add no damage, so the damage stack is +69%, not +99%;
> - the build comparison is redone with a matched baseline and paired seeds (the build table in §6 below is superseded);
> - an economy check has been added.

V4.2 validates the V4.1 trait system ([TRAIT_RARITY_SYSTEM_V4_1](TRAIT_RARITY_SYSTEM_V4_1.md)) without redesigning it. These stay as they were:
- the two categories (visual traits rolled at spawn; hidden traits generated at the first owner inspection);
- the six tiers;
- all 20 hidden and 6 visual traits.

The fixes below change rules and numbers, never concepts.

**Simulation:** [trait_validation.py](../../tools/sim/v4_2/trait_validation.py), output in [trait_validation_output.txt](../../tools/sim/v4_2/trait_validation_output.txt). It ran in V4.2 in ~12 s and its self-checks passed.

The V4.1 sim [trait_rarity.py](../../tools/sim/v4_1/trait_rarity.py) was corrected to read table C and to point to the V4.2 visual figures.

**What changed after the first V4.2 runs** (each found by the sim, not assumed):

| Found | Fix proposed |
|---|---|
| The V4.1 sim's reading quoted table B while the doc recommended C | Reading and sampler now use C |
| Visual trait chances ignored which species can carry each trait: "~7.6%" was really **4.69%** per spawn (4.83% per capture) | Spawn-weighted model (§2) |
| Ironhide at 1% was 1 in 1,343 spawns, nearly as rare as Aurum (Legendary) | Ironhide 1% → **4%** of eligible spawns (1 in 336) |
| Herdcaller (second capture in every herd): **+73% catches** | **One additional calm capture attempt per active hour** (not a guaranteed capture): +12% |
| Echo on an area special wiped a swarm of 3 in 2 s | Echo repeats on the **primary target only** |
| Kindred first draft (60 power on every target) won 3 of 4 fight types | Supports strike the **primary target for 40 power each**, and never add control |
| An 8 s control diminishing-returns window made faster cooldowns *worse* | **4 s** window, shorter than any cooldown; **one control per special** |
| Wildheart once per biome visit: **+67%** notable finds | **Once per 30 min of play:** +27% |
| Multiplying bonuses then hard-capping them made most maxed builds identical at the cap | Bonuses **add** within a stat, then a **soft cap** applies (§6) |

## 1. Corrected table C results (all captured creatures inspected)
**Table C:** Common 62%, Uncommon 25%, Rare 9.5%, Epic 3%, Legendary 0.45%, Mythical 0.05%.
- **Events** stamp 5% of catches, with Epic+ weights doubled.
- **Guardian captures** use the Guardian table (Rare floor, Mythical 2%), 3 a day per 1,000 daily players.
- **Effective chance per inspection** comes out as listed in the table below.

**Assumptions:**
- Catches per day are Casual 1.3, Regular 4 and Dedicated 12 (from the V4 relic sim).
- Play-style shares are 50/35/15%, giving **3,850 catches a day per 1,000 daily players**.
- Ownership chances ignore trading.

| Tier | Chance per inspection | Copies/day | Copies after 180 d | Per trait after 180 d | Casual owns ≥ 1 by 30 / 90 / 180 d | Regular | Dedicated |
|---|---|---|---|---|---|---|---|
| Common | 61.9% | 2,383 | 428,934 | 107,233 (4 traits) | 100 / 100 / 100% | 100 / 100 / 100% | 100 / 100 / 100% |
| Uncommon | 25.0% | 961 | 172,957 | 57,652 (3) | 100 / 100 / 100% | 100 / 100 / 100% | 100 / 100 / 100% |
| Rare | 9.48% | 367 | 66,048 | 16,512 (4) | 98 / 100 / 100% | 100 / 100 / 100% | 100 / 100 / 100% |
| Epic | 3.14% | 122 | 21,910 | 7,303 (3) | 71 / 98 / 100% | 98 / 100 / 100% | 100 / 100 / 100% |
| Legendary | 0.471% | 18.4 | 3,318 | 1,106 (3) | 17 / 42 / 67% | 43 / 82 / 97% | 82 / 99 / 100% |
| Mythical | 0.052% | 2.1 | 373 | **124 (3)** | **2 / 6 / 12%** | **6 / 17 / 31%** | **17 / 43 / 68%** |

**Reading:**
- A Mythical trait is a genuine find: one in three Regular players and one in eight Casual players has one after six months.
- A Legendary trait reaches most active players by month six. Its value comes from what it sits on.
- **Copies per 1,000 daily players scale linearly.** At 10,000 daily players, each Mythical trait has ~1,240 copies after 180 days.

## 2. Visual trait probabilities (spawn-weighted)
**Spawn model (ASSUMPTION; V4 defines timers but not spawn shares):**
- Every biome has 8 Common, 4 Uncommon and 3 Rare spawn points, with respawn 60/120/300 s after the creature leaves and ~120 s average occupancy.
- Epics spawn 3 an hour per biome; the Grovehorn 1 an hour per server.
- Captures follow player time per biome (Meadow 45%, Wetland 30%, Pine Ridge 25%).

Resulting **spawn shares:**

| Tier | Share of all spawns per species |
|---|---|
| Common | 21.5% |
| Uncommon | 8.1% |
| Rare | 3.5% |
| Epic | 0.40% |
| Grovehorn | 0.13% |

| Visual trait | Tier | Chance if eligible | Eligible species | Eligible share of spawns | **Global chance per spawn** |
|---|---|---|---|---|---|
| Verdant | Uncommon | 3.0% | 8 (Meadow, Pine Ridge) | 66.6% | 2.00% (1 in 50) |
| Luminous | Uncommon | 2.5% | 8 (Meadow, Wetland) | 66.8% | 1.67% (1 in 60) |
| Frostbound | Rare | 1.0% | 8 (Pine Ridge, Wetland) | 66.6% | 0.67% (1 in 150) |
| Ironhide | Rare | **4.0%** (was 1%) | 4 (large four-legged) | 7.4% | 0.30% (1 in 336) |
| Aurum | Legendary | 0.05% | 12 | 100% | 0.05% (1 in 2,000) |
| Astral | Mythical | 0.005% | 12 | 100% | 0.005% (1 in 20,000) |
| **Any** | | | | | **4.69%** (≈ 1 in 21 wild creatures) |

**The card shows both odds:** "Ironhide: 1 in 25 Mossmoose; 1 in 336 of all creatures". The tier label follows the chance within eligible species.

## 3. Per-species trait supply (180 days, per 1,000 daily players, 693,000 captures)
| Species | Captures | Verdant | Luminous | Frostbound | Ironhide | Aurum | Astral |
|---|---|---|---|---|---|---|---|
| Clovertail | 200,616 | 6,019 | 5,015 | — | — | 100 | 10 |
| Bumbleboar | 75,231 | 2,257 | 1,881 | — | — | 38 | 3.8 |
| Dandelynx | 32,242 | 967 | 806 | — | — | 16 | 1.6 |
| Sunstag | 3,762 | 113 | 94 | — | 151 | 1.9 | 0.2 |
| Reedwhistle | 133,744 | — | 3,344 | 1,337 | — | 67 | 6.7 |
| Lilypaw | 50,154 | — | 1,254 | 502 | — | 25 | 2.5 |
| Mossmoose | 21,495 | — | 537 | 215 | 860 | 11 | 1.1 |
| Tidewing | 2,508 | — | 63 | 25 | — | 1.3 | 0.1 |
| Pinecub | 112,357 | 3,371 | — | 1,124 | — | 56 | 5.6 |
| Barkbeak | 42,134 | 1,264 | — | 421 | — | 21 | 2.1 |
| Ridgehorn | 18,057 | 542 | — | 181 | 722 | 9.0 | 0.9 |
| Grovehorn | 702 | 21 | — | 7.0 | 28 | 0.4 | 0.04 |

**Reading:**
- An **Astral Grovehorn** appears about once per 4,500 days per 1,000 daily players: a true grail.
- A Clovertail with Aurum (100 copies) is rarer than any Mythical hidden trait (124 copies each), which shows why rarity has to be read per dimension.
- The hidden-trait supply in §1 is species-independent. Each species gets its capture share of every hidden trait.

## 4. Hidden trait inspection assumptions
- **§1 assumes every captured creature is inspected.** Inspection is free and fast, so most will be. But players may stop inspecting duplicate Commons, or keep creatures sealed to trade them.
- **Partial-inspection scenario (ASSUMPTION):** Casual players inspect 60% of catches, Regular 80%, Dedicated 95%. Then 3,220 of 3,850 daily catches are inspected, and **630 a day stay sealed**. Results:
  - Mythical by day 180: Casual 7% (instead of 12%), Regular 26% (instead of 31%), Dedicated 66% (instead of 68%);
  - Legendary: Casual 48%, Regular 93%, Dedicated 100%.
- **Sealed creatures are latent supply.** Their traits don't exist yet, so they can't be counted as supply until someone inspects them. The tier table was stamped at capture, so the eventual distribution is the same whoever inspects.
- **Telemetry needed:** inspection rate per play style, and the delay from capture to inspection. These are prototype metrics, because the partial-inspection numbers are guesses.

## 5. The four unique mechanics, simulated as mechanics
The V4.1 percentage check is **not** evidence for these traits. V4.2 simulates each mechanic directly, and keeps four questions separate: stat balance, mechanic balance, economic impact and trading value.

### Herdcaller (Mythical): extra migration capture
| Rule | Casual | Regular | Dedicated | Economic impact |
|---|---|---|---|---|
| V4.1: second calm capture in every herd | +74% catches | +73% | +73% | Inflates supply; the best trait in the game for migration players |
| **Proposed: one additional calm capture attempt per active hour** | **+12%** | **+12%** | **+12%** | Bounded and equal for every play style; costs one relic per attempt |

**Model:**
- A herd passes every 6 minutes; players join 60% of herds while online.
- Calm capture odds are 49% per attempt (Field Relic, herd bonus).
- Only active play counts. "Active" means movement or an action in the last 2 minutes, so idling can't bank extra captures.

**Trading value:** independent of the creature carrying it. A Herdcaller Clovertail is worth about as much as a Herdcaller Grovehorn *as a tool*.

### Echo (Legendary): special repeats at 40% after 1 s
| Fight | No trait | Echo V4.1 (every target) | **Echo proposed (primary target only)** | Iron Will (Rare) |
|---|---|---|---|---|
| Brute: damage taken | 232 | 231 | 227 (−2%) | 199 (−14%) |
| Swarm of 3 (area special) | 77 | **0: wipes the swarm in 2 s** | 72 (−6%) | 66 |
| Boss: time to win / damage taken | 104 s / 2,338 | 91 s / 2,047 | **91 s / 2,057 (−12%)** | 104 s / 2,011 (−14%) |

**Echo is a boss and single-target trait.** On bosses it's comparable to Iron Will, but it helps by shortening fights rather than by soaking damage.

### Kindred (Mythical): supports join the special
| Fight | No trait | **Kindred (Glow + Shove)** | Kindred (Sniff + Dig) | Kindred + CDR 35% | CDR 35% alone |
|---|---|---|---|---|---|
| Brute: damage taken | 232 | 238 (+3%) | 223 (−4%) | **114 (−51%)** | 182 (−21%) |
| Swarm of 3 | 77 | 40 (−49%) | 39 (−49%) | 40 | 78 |
| Boss: time / damage taken | 104 s / 2,338 | **90 s / 2,064 (−12%)** | 90 s / 2,063 (−12%) | 73 s / 1,536 (−34%) | 87 s / 1,795 (−23%) |

**Proposed rules:**
- Each support strikes the primary target for 40 power when the special lands. Glow and Sniff also mark the target (+10% damage taken for 4 s).
- **Supports never add a second control**: one control per special.

**On bosses Kindred equals Echo (−12%).** The **brute + CDR −51%** is a *breakpoint*: the extra damage lets the third special kill the brute before its next charge. It's a real effect of discrete fights, and the lever is enemy health tuning, not the trait. Swarm numbers are small in absolute terms (77 → 40 health lost).

### Wildheart (Mythical): marks an existing notable creature
| Rule | Notable finds per visit | Change |
|---|---|---|
| Without | 0.232 | — |
| V4.1: once per biome visit | 0.389 | +67% |
| **Proposed: once per 30 min of play** | 0.294 | **+27%** |

**Model:**
- 15 wild creatures per biome. "Notable" means size Tiny-or-smaller, size Huge-or-larger, or a Rare+ visual trait (2.4% of spawns).
- Without help, a player spots a notable creature they pass 55% of the time, and other players take it first 30% of the time.

**Effects:**
- **No new supply:** Wildheart only points at creatures that already exist, and it shifts who finds them.
- It never marks Epic or Legendary *species* spawns, which stay announced to everyone.

## 6. Combined attribute stacking
**Proposed stacking rules (replacing multiply-then-hard-cap):**
1. **Within one stat, bonuses add.** Then a soft cap applies: `effective = cap × (1 − e^(−raw/cap))`. It's almost linear for small stacks and never reaches the cap.
2. **Traits act from the lead only.** Income traits act from the display spot. Support creatures contribute only their verb bonus (cap +30%).
3. **One control per special**, control DR with a **4 s window**, and bosses resist 75% of control duration.
4. **Capture conditions multiply but are capped at ×2.0.** The capture probability caps (95/60/35%) stay. No visual trait changes capture odds.
5. **No trait changes the odds of traits, sizes or coats.**

| Stat | Every source at maximum (raw) | Old: multiply + hard cap | **New: add + soft cap** | Cap |
|---|---|---|---|---|
| Damage | +69%: Legendary +20, Titanic +30, Elder +10, Eternal Bond +9 (V4.2 also counted Shove supports as +30 damage, but no support verb adds damage; corrected in V4.2.1) | +50% | **+37%** | +50% |
| Damage reduction | +35%: Titanic mass +9, Ironhide +12, Iron Will +14 | +30% | **+21%** | +30% |
| Cooldown reduction | +53%: Microscopic +45, Swift +8 | +35% | **+27%** | +35% |
| Evasion | +36%: Microscopic | +25% | **+19%** | +25% |
| Gathering | +50%: Verdant +12, Forager +8, Dig supports +30 | +50% | **+34%** | +60% |
| Trait income | +45%: Aurum +15, Thrifty +20, Herdmate +10 | +40% | **+27%** | +40% |

**Capture (Rare, Field Relic, full health):**

| Conditions | P(catch) |
|---|---|
| None | 20% |
| Bait | 27% |
| Bait + Tamer's Calm | 30% |
| Bait + unaware + dazed (with or without Tamer's Calm) | 33% (cap ×2.0 reached) |

**Income:**
- A plain creature earns ×1.0.
- A maxed Titanic Aurora Elder on a level-20 habitat earns ×46.9 from the V3 multipliers. Traits add at most +27% on top (×59.5).
- **The income outliers are coat and size (V3.2.2), not traits.**

**Is any build best at everything?** *(Superseded by [V4.2.1 §4](TRAIT_VALIDATION_V4_2_1.md#4-combat-builds-matched-baseline-paired-seeds-pareto-comparison): that version uses a matched baseline, paired seeds, no support damage and a Pareto comparison. The table and the "4 builds win 7 jobs" claim below are kept as history only.)* Every combat build below is a Legendary Elder with two Adult supports; only size, visual trait, hidden trait and support verbs differ. Damage taken (lower is better), 200 fights each:

| Build | Brute | Swarm | Skirmisher | Boss | Gathering | Capture | Income |
|---|---|---|---|---|---|---|---|
| Titanic + Echo, Shove supports | 113 | 105 | 81 | 1,327 | — | 27% | ×3.1 |
| Titanic, no hidden trait | 146 | 104 | 121 | 1,512 | — | 27% | ×3.1 |
| Microscopic + Kindred, Glow + Sniff | **94** | 124 | **58** | **1,033** | — | 31% | ×3.1 |
| Microscopic, no hidden trait | 120 | 124 | 66 | 1,337 | — | 31% | ×3.1 |
| Microscopic + Echo | 131 | 127 | 67 | 1,077 | — | 31% | ×3.1 |
| Tiny + Swift | 130 | 149 | 68 | 1,398 | — | 31% | ×1.7 |
| Huge + Ironhide + Iron Will | 127 | 103 | 109 | 1,456 | — | 27% | ×1.7 |
| Normal + Verdant + Pathfinder, Dig supports | 191 | 194 | 141 | 1,870 | **+30%** | 27% | ×1.25 |
| Colossal + Aurum + Thrifty, Aurora (display) | 152 | **100** | 121 | 1,654 | — | 27% | **×13.5** |
| Small + Tamer's Calm | 196 | 177 | 102 | 1,394 | — | **33%** | ×1.4 |

**Results:**
- **4 different builds win the 7 jobs**, and none wins more than 3.
- **Legendary/Mythical traits are not universally superior.** Each adds 12-23% in its fights, about the same as Iron Will's 14%. The gathering, capture and income winners use Uncommon, Rare and Legendary traits.
- **Risk:** the small extreme (Microscopic) wins three of the four fight types.
  - Even with no hidden trait, it takes 10-20% less damage than Titanic in single-target fights, because cooldown, evasion and precision all apply there. Big creatures win swarms.
  - Both extremes are 1-in-10,000 size *classes* (V4.2.2 correction: exact sizes like 0.35x and 2.85x are 1 in 12-13 million, but under formula C they fight the same as any member of their class).
  - **Lever if the prototype confirms it:** small-side cooldown coefficient 1.5 → 1.2.

## 7. Visual traits in the wild: one consistent rule
**Proposed rule:**
- **Body effects** (how the creature looks, fights, moves and is seen) apply **in the wild exactly as when owned**.
- **Owner effects** (income, gathering, node reveals, the player's stealth) apply **only when owned**.
- **No visual trait changes capture odds.**

Wild creatures therefore teach players what each trait does before they own one.

| Trait | Appearance in the wild | Effect in the wild (body) | Effect when owned |
|---|---|---|---|
| Verdant | Leaf and moss clusters | Camouflaged: shows on the minimap only within 20 studs | Same camouflage as lead; Skittish creatures detect *you* at −25%; +12% fibre and sap |
| Luminous | Glowing markings | Seen from twice as far at night | Lights caves and Glow mechanics; +8% income (night bonus) |
| Frostbound | Frost crystals, pale tint | **Its hits Slow you for 1 s** | Its hits Slow enemies for 1 s |
| Ironhide | Armour plates | Takes −12% from charges and area hits | Same |
| Aurum | Golden crystal growths | None (sparkle only) | +15% own income; trophies shimmer |
| Astral | Star-field coat, light trail | Star trail visible (easy to track) | Reveals rare material nodes at night; special leaves a 3 s star trail |

## 8. Catalogue review (no traits added or removed)
| Question | Answer from the sims | Recommendation |
|---|---|---|
| Most desirable | Combat: Echo, Kindred (bosses −12%, more with cooldown). Economy: Herdcaller (+12% catches), Wildheart (+27% notable finds), Thrifty (best income). Visual: Aurum (display), Astral (grail) | Keep. These anchor the trading economy |
| Underused | Steady (few enemies apply Stagger/Slow to companions), Hardy (+3% health), Homebody (+5%): mild by design as Commons. Swift on small creatures is mostly lost to the cooldown soft cap | Keep the Commons as mild fillers; note that **Swift is best on Normal/Large** creatures, which lack cooldown reduction (a trading signal, not a flaw) |
| Overlap | **Gentle Hands vs Tamer's Calm:** both raise capture conditions, and with bait + unaware + daze the ×2.0 cap makes both worthless. Forager / Verdant / Fortune Keeper all add gathering (the soft cap handles it) | **Change Gentle Hands:** "a failed capture keeps the relic 25% of the time". Rare/Field: 5 → 4 relics per catch (−20%). Different job, no overlap |
| Excess power (found and fixed) | Herdcaller (+73%), Echo on area specials, Kindred's first draft, Wildheart (+67%) | Rules in §5 |
| Rarity mislabel | Ironhide 1% on 7.4% of spawns was nearly Legendary-rare | 4% (§2) |
| Interesting trading combinations | Echo or Kindred on Microscopic/Titanic; Huge + Ironhide + Iron Will (tank); Colossal+ Aurum on an Aurora coat (display ×13.5); Astral Grovehorn (grail); a sealed Guardian capture (Guardian table, 2% Mythical) | Show these combos in Journal "records" boards |

## 9. Final proposed trait catalogue (V4.2)
Only the rows that changed in V4.2 are listed; every other trait is as in [TRAIT_RARITY_SYSTEM_V4_1 §2-3](TRAIT_RARITY_SYSTEM_V4_1.md#2-hidden-trait-catalogue-proposed).

| Trait | Category / tier | V4.1 | **V4.2 proposal** |
|---|---|---|---|
| Gentle Hands | Hidden / Rare | Bait ×2 duration; full-health condition ×1.12 | Bait ×2 duration; **a failed capture keeps the relic 25% of the time** |
| Echo | Hidden / Legendary | Special repeats at 40% after 1 s | Same, **primary target only** |
| Kindred | Hidden / Mythical | Each support adds its verb effect | **Each support strikes the primary target for 40 power; Glow/Sniff mark +10% for 4 s; never adds control** |
| Herdcaller | Hidden / Mythical | 2 calm captures per herd | **One additional calm capture attempt per active hour** |
| Wildheart | Hidden / Mythical | Once per biome visit | **Once per 30 min of play**; size and visual-trait notables only |
| Ironhide | Visual / Rare | 1% of Quad-L spawns | **4%** of Quad-L spawns |
| All visual traits | — | "Visual traits act in the wild" | **The body/owner rule (§7)** |
| Stacking | — | Multiply, hard caps | **Add, soft caps; traits from the lead only (§6)** |

## 10. Remaining balance risks
1. **Catches per day (1.3 / 4 / 12) drive every supply number.** They come from the V4 relic sim, not from play. The prototype must measure them.
2. **The spawn model is an assumption.** V4 gives timers but no spawn shares, so the species shares and visual-trait supply are only as good as it is.
3. **Fight breakpoints:** discrete fights produce jumps (Kindred + cooldown −51% against brutes). Enemy health tuning must check them.
4. **Small-extreme lean** in single-target fights (§6).
5. **Swarms are trivial for strong teams** (≤ 105 damage taken). That's fine for low-stakes content, but swarms can't be the danger in Elite dens.
6. **The economy hasn't been re-simulated with capture-based supply and trait income.** The V3.2.2 economy assumes herd claims (already flagged in [SANCTUARY_ECONOMY_INTEGRATION_V4](SANCTUARY_ECONOMY_INTEGRATION_V4.md#3-economy-effect-needs-a-new-sim-before-the-vertical-slice)).
7. **No market model:** trading value is argued from supply and uniqueness, not from simulated prices.
8. **Inspection behaviour is unknown** (§4).
9. The duel model ignores movement, positioning, latency and multiplayer. It ranks options; it doesn't predict feel.

## 11. Remaining owner decisions
| ID | Decision | Recommendation |
|---|---|---|
| V4-04 | Trait system | Two categories, six tiers, **table C**, table stamped at capture, save-then-show (V4.1) |
| V4-14 | Trait catalogue and effects | V4.1 catalogue **with the V4.2 changes in §9** |
| V4-15 | Event and Guardian tables | Event: Epic+ ×2; Guardian: Rare floor, Mythical 2% |
| **V4-16** | Stacking rules | Add + soft caps; traits from the lead only; one control per special; 4 s control DR; bosses resist 75% |
| **V4-17** | Visual traits in the wild | Body effects in the wild; owner effects only when owned; no capture-odds effects |

The immediate decisions V4-01…V4-05 (budget, deployment and IP, size formula, trait system, migration) are unchanged; see [OWNER_DECISIONS_V4](OWNER_DECISIONS_V4.md).
