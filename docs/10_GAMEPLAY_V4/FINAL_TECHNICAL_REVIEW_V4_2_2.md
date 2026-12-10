# Final technical review V4.2.2 (PROPOSED; nothing here is approved)

This pass fixes how the simulations model things before implementation starts. It adds no creatures, traits, tiers or systems, and it changes no approved decision. It's the last documentation pass: the next milestone is a playable Roblox build (§9).

**Simulations (both ran in V4.2.2, and their self-checks passed):**
- [economy_v4_2_1.py](../../tools/sim/v4_2/economy_v4_2_1.py), output in [economy_v4_2_1_output.txt](../../tools/sim/v4_2/economy_v4_2_1_output.txt), ~3.5 min.
- [trait_validation.py](../../tools/sim/v4_2/trait_validation.py), output in [trait_validation_output.txt](../../tools/sim/v4_2/trait_validation_output.txt), ~35 s.

**What these can't prove:** Python checks rules and arithmetic. It does **not** test Roblox security, networking, saving, or whether attacks are readable and dodgeable on a phone.

## 1. Hidden traits in the economy sim now follow the real lifecycle
**What was wrong:** V4.2.1's `new_creature()` rolled the hidden trait at capture and always applied it.

**Now:**

| Moment | What's generated or kept |
|---|---|
| Wild spawn | Species, size z (stored), coat, single-slot visual trait. Temperament isn't an income input |
| Capture | Everything above is kept; the hidden trait stays **sealed** |
| First valid inspection | Hidden trait generated once and kept |
| Reinspection | Returns the stored trait |
| Never inspected | Stays sealed and gets **no** hidden-trait bonus |

A self-check confirms that the same spawn, inspected or not, keeps an identical species, z, coat and visual trait.

**Inspection scenarios** (ASSUMPTION; inspection on the capture day):

| Scenario | Rates by style (Casual / Regular / Dedicated) | Overall |
|---|---|---|
| A | 100% / 100% / 100% | 100% |
| B | 60% / 80% / 95% | 83.6% |
| C | 30% / 50% / 80% | 46.5% |

**Result:** Regular income on day 180 is 1,462 / 1,458 / 1,444 coins/s under A / B / C, so scenario C costs only **−1.2%**. Only Homebody, Herdmate and Thrifty touch income. Skipping inspection costs players combat and capture traits, not coins.

## 2. Growth, habitat match and zones
**What was wrong:** V4.2.1 treated every creature as an Elder on its own habitat from day 1, and left zones out.

**Now:**
- **Growth:** each creature has its own displayed-hours clock: Young ×0.5 → Adult ×1.0 → Elder ×1.25. The durations are the V3 hours ×3, as V3.2.2 recommended (Common 0.75 h / 12 h … Legendary 6 h / 72 h).
- **Habitat:** spots are dealt round-robin to the Meadow, Wetland and Pine Ridge zones. Only a creature on its own habitat's zone gets ×1.25.
- **Zones:** the five extra zones open on days 30 to 150, each priced at 8 h of median Regular income.

**Income per second, growth vs the all-Elder upper bound** (natural collection):

| Style | Day 7 | Day 30 | Day 180 |
|---|---|---|---|
| Casual | 31 vs 32 (−5%) | 138 vs 141 (−2%) | 958 vs 958 (0%) |
| Regular | 84 vs 89 (−6%) | 334 vs 340 (−2%) | 1,462 (0%) |
| Dedicated | 191 vs 203 (−6%) | 641 vs 649 (−1%) | 2,216 (0%) |

**Findings:**
- **Growth barely matters.** Even ×3 durations make a Common an Elder after 12.75 displayed hours. The all-Elder shortcut overstated only the first week.
- **Habitat match is 82–89%, not 100%**, and 73–77% for a display full of traded Legendaries, which are all Pine Ridge.
- **Zones are bought on day 30–32** (Regular and Dedicated). A Regular has everything maxed (24 spots, 5 zones, habitat level 20) by **day 150**; most Casual runs don't get there by day 180.
- **The ladder is still short** (V4-18 stands): 12 spots on day 3 and habitat level 10 on day 30 for a Regular.

## 3. Size class rarity vs exact-size rarity
**Correction:** V4.2 and V4.2.1 called the Microscopic/Titanic builds "1-in-10-million rolls". That was wrong.

| What | Rule (σ 0.20, stored z) | Rarity |
|---|---|---|
| Microscopic class | z < −3.72 (below 0.475×) | **1 in 10,000** |
| Titanic class | z > +3.72 (above 2.104×) | **1 in 10,000** |
| Exact 0.35× or smaller | z ≤ −5.25 | **1 in 13.1 million** (the brief's "~1 in 10 million" rounds this down) |
| Exact 2.85× or larger | z ≥ +5.24 | **1 in 12.2 million** |

**Separate comparisons from the stored z** (typical class member at z ∓3.89 vs the exact sizes):
- **Under formula C** (recommended), combat stats depend only on the class. An ordinary Microscopic and an exact 0.35× give **identical** results in every fight, and so do an ordinary Titanic and an exact 2.85×. A self-check asserts this.
- **Exact sizes** change only visual scale, the rarity score and trade value.
- **Under formula A** the exact sizes would also fight better, which is another reason to choose C.

## 4. Combat validation: a harder fight, and the dodge limitation
**Limitation (labelled in the sim):** dodging is a random roll per telegraph at a chosen skill level, not timed thumb input.
- The earlier fights' 100% survival shows only that those encounters were easy; it says nothing about balance or challenge.
- Python can't show whether 0.8–1.2 s telegraphs are readable on a phone. The prototype measures that (CTW-0090, CTW-0098, CTW-0100).

**New test encounter: Elite Ridgehorn.**
- **Health:** 2,000 (the Brute has 1,400).
- **Attacks** every 2.8 s, or 2.0 s once below 30% health:

  | Attack | Telegraph | Damage | Hits |
  |---|---|---|---|
  | Horn Sweep (arc) | 1.0 s | 130 | Player and companion |
  | Charge (line) | 1.2 s | 180 | Player only |
  | Stomp quake (ring) | 0.8 s | 90 | Player and companion |

- **Combatants:** the player has 600 HP and the companion 700 × tier × growth. The companion hops clear of area attacks 55% of the time (ASSUMPTION), less if its hitbox is bigger.
- **Loss:** the fight is lost if either reaches 0. Four missed attacks can end it.
- **Tuning:** health was **lowered**, not raised, until a Common Adult at the assumed mobile skill wins about half the time.

**Win rate** (400 paired fights; ±4–5 points):

| Build | Dodge skill 0.50 | 0.70 | 0.85 |
|---|---|---|---|
| Common Adult, Normal (reference) | 10% | 50% | 83% |
| Legendary Elder, Normal, no traits (matched baseline) | 23% | 75% | 98% |
| Titanic + Echo | 58% | 90% | 98% |
| Microscopic + Kindred | 68% | 93% | 100% |
| Huge + Ironhide + Iron Will | 34% | 82% | 98% |
| Normal + Eternal Bond | 25% | 79% | 97% |

**Reading:**
- Failure is now possible, and **skill dominates**: from 0.50 to 0.85 skill, the matched baseline goes from 23% to 98%.
- **Rare builds mostly carry weak dodgers.** At 0.50, Microscopic + Kindred wins 68% against the baseline's 23%. Whether that's acceptable is a prototype question.

## 5. Eternal Bond: the description is narrowed to what the sim models
- **Old description:** "up to +9% all combat stats".
- **The sim only ever applied** +9% damage and +9% companion health.
- **New description (PROPOSED):** "Grows with time as your lead: up to **+9% damage and +9% health** after 10 h in total."

It's the weakest Legendary effect in every test: +4 points of win rate at skill 0.70 in the hard fight, and about 0 in the easy fights. Turning it into a mechanic instead of a percentage stays an owner option after playtests. Nothing else is changed.

## 6. Passive income concentration
**Only displayed creatures earn.** Stored creatures are not shown and earn nothing (SANCTUARY_SYSTEM). The V3.2 and V4.2.1 sims already assumed this.

**Results** (day 180, 83.6% inspected, growth and zones on, Regular player):

| Scenario | Income/s | Top creature's share | Injected assets' share | Casual vs Dedicated income/s |
|---|---|---|---|---|
| Natural collection | 1,458 | 8% | — | ×2.3 |
| +1 maxed Legendary (day 7) | 3,612 | **60%** | 60% | ×1.4 |
| +3 maxed Legendaries | 7,924 | 27% each | **82%** | ×1.2 |
| Trading concentration (21 Normal Legendaries, days 30–90) | 3,676 | 4% | **75%** | ×1.3 |

V4.2.1 reported 70% for the first scenario. That was with all-Elder and no zones; with 44 spots it's 60%.

**Full capacity and new catches** (Regular, day 180):
- **Full capacity:** 44 displayed out of ~720 owned.
- **New catches:** 10.8% of catches in the last 30 days entered the display.
  - A typical (median) owned creature would add **0.35%** income if displayed.
  - Four more spots would add **+6.5%**.
  - If the ~676 stored creatures earned at full rate, they'd earn 2.7× the display (they earn nothing).

**Is "a typical new catch adds ~0% income" intended?** Partly.
- The display is a "best of" shelf: a new catch earns money only if it beats the weakest displayed creature.
- Ordinary catches have value through the Journal, Research, the combat team and trading, not income.
- **The risk is real:** once the shelf fills, most catches feel economically pointless.
- **One trade-made outlier** can supply 60–80% of a player's income and erase the Casual/Dedicated gap. Natural odds make that practically impossible (about 3 × 10⁻¹⁶ per capture), so only trading can concentrate it.

**Alternatives** (computed, **not applied**; owner decision V4-18):

| Option | Effect (Regular, day 180) | Trade-off |
|---|---|---|
| 0. Keep as is | Top share 60% with one maxed asset | Simple; trading outliers dominate their owner's income |
| 1. Per-creature income cap at 50× a plain Elder Common | Top share 60% → 14% | That owner loses 54% of income; caps hurt the "jackpot" fantasy and trade value |
| 2. Stored creatures earn 5% | +13.6% income; a typical new catch adds 0.016% | Doesn't fix the feeling (still ~0); adds idle income with no decisions |
| 3. Species-set bonus (e.g. +1% per distinct species displayed) | Not simulated | Gives new *species* value, not new copies; more UI |
| 4. Lengthen the ladder (price spots and levels in hours of own income) | Not simulated | Fixes the short ladder; doesn't touch concentration |

**Recommendation:** ship the prototype with option 0. Decide V4-18 after the prototype measures real capture supply and trading.

## 7. Rarity: per inspection is not per player
**Per inspection** (table C, including 5% event catches):

| Outcome | Chance |
|---|---|
| Any Legendary-tier trait | 0.47% |
| Any Mythical-tier trait | 0.052% |
| One particular Mythical trait (e.g. Kindred) | 0.017%, 1 in 5,733 |

**Per player** the chance grows with their own inspections: P = 1 − (1 − p)^inspections. Own catches only, no trading.

| Inspected | Style | Any Legendary, days 30 / 90 / 180 | Any Mythical | One particular Mythical |
|---|---|---|---|---|
| 100% | Casual | 17% / 42% / 67% | 2.0% / 5.9% / 11.5% | 0.7% / 2.0% / 4.0% |
| 100% | Regular | 43% / 82% / 97% | 6.1% / 17% / 31% | 2.1% / 6.1% / 11.8% |
| 100% | Dedicated | 82% / 99% / 100% | 17% / 43% / 68% | 6.1% / 17% / 31% |
| 83.6% | Regular | 36% / 74% / 93% | 4.9% / 14% / 26% | 1.7% / 4.9% / 9.6% |
| 46.5% | Regular | 25% / 57% / 82% | 3.1% / 9.0% / 17% | 1.0% / 3.1% / 6.1% |

The full table for all styles is in the output, §1b.

**Table C is unchanged.** Alternatives, if the owner wants them (needs approval under V4-04):

| Mythical weight | Regular, any Mythical by day 180 | One particular Mythical | Casual / Dedicated, any Mythical | Copies a day per 1,000 players |
|---|---|---|---|---|
| **0.05% (C, current)** | 31% | 12% | 12% / 68% | 2.1 |
| 0.025% | 17% | 6% | 6% / 43% | 1.1 |
| 0.10% | 53% | 22% | 22% / 90% | 4.1 |

## 8. Documentation cleanup
| Item | Change |
|---|---|
| **D-010** ("three rarity axes: size class, coat, trait 0-1"; PROPOSED, v1) | Kept as history. Its *trait* axis is replaced in proposal by V4.1 (V4-04): up to one visual trait (rolled at spawn) **plus** exactly one hidden trait (sealed until the first inspection). Size class, coat and species tier stay. The decision log row says so |
| "Stamped at capture" | Clarified in TRAIT_RARITY_SYSTEM_V4_1, HIDDEN_TRAIT_SECURITY_V4 and the architecture doc. Capture stamps only **which table** will be used (`hiddenTable` + table version). It does **not** generate the hidden trait; generation happens only at the first valid inspection |
| Eternal Bond | Narrowed to +9% damage and +9% health (TRAIT_RARITY_SYSTEM_V4_1) |
| Size rarity | "1-in-10-million builds" corrected in the V4.2 and V4.2.1 reports |
| Status docs | README, CURRENT_STATE, HANDOFF, NEXT_ACTIONS, DECISION_LOG and OWNER_DECISIONS have one current status (V4.2.2); older status summaries are relabelled as history |

## 9. Next: the first playable Roblox build (not authorised; no spending approved)
- **Not approved:** the owner hasn't approved the prototype budget (V4-01) or the capture deployment method (V4-02). Nothing here authorises spending.
- **Tasks:** [TASK_BACKLOG → V4 first playable](../06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype), reordered to the owner's priority:
  1. Spawning, individual size and visual trait generation.
  2. Secure capture.
  3. Sealed inventory.
  4. First-inspection hidden trait.
  5. Mobile companion combat.
  6. Sanctuary income.
- **Prove the loop before adding creatures.**
