# Economy and simulation audit v3

> **V3.1 corrections (2026-12-10):** this audit double-counted Leaders, assumed one creature per Tracking charge, included training in the recommended run, and its size output file was committed empty. Corrected figures: [SIZE_AND_SUPPLY_AUDIT](V3_1/SIZE_AND_SUPPLY_AUDIT.md), [ECONOMY_FINAL_AUDIT](V3_1/ECONOMY_FINAL_AUDIT.md). Kept unchanged otherwise as the record.

**Status: PROPOSED.** The v2 scripts and [ECONOMY_REVIEW_V2](ECONOMY_REVIEW_V2.md) are kept as the record. The v3 corrections live in new scripts, so the v2 numbers stay reproducible:
- [size_review_v3.py](../../tools/sim/size_review_v3.py) ([output](../../tools/sim/size_review_v3_output.txt))
- [economy_review_v3.py](../../tools/sim/economy_review_v3.py) ([output](../../tools/sim/economy_review_v3_output.txt))

Both ran on 2026-12-10 and pass their self-checks.

## 1. What was wrong in v2
| # | v2 problem | v3 correction |
|---|---|---|
| 1 | The size session math used a 5-min clock (3 herds per 15 min) while the proposal said 6 min | 360 s global clock; sessions start at random times; a herd counts if the session overlaps its visible window (t − 30 → t + 178) |
| 2 | No Tracking supply | Tracking modelled (1 charge / 12 min, 1 banked, +1 free daily, 80% used) |
| 3 | Leader modelled as "win 1 in 6" | Pledge model: pledgers give up their Follower; Bond-weighted draw; E/L × P/6 below 6 players |
| 4 | Fixed population | Players per server sampled (3-8, mean ~6.3, ASSUMPTION) |
| 5 | Straggler ignored | Every eligible non-winner gets a Follower; losing pledgers get the lowest leftovers |
| 6 | Storage ignored | 150 storage + displayed spots; overflow released for 90 s of base income |
| 7 | Players assumed to play every herd from minute 0 | Eligibility = present ≥ 60 s inside the herd window |
| 8 | Decor spending assumed ("spend half the excess") | Four cosmetic scenarios incl. **none**; the economy must hold up with none |
| 9 | v2 schedule text: sighting-to-sighting 390 s in practice | Fixed in [GAMEPLAY_V3 §3](GAMEPLAY_V3_PROPOSAL.md#3-migration-schedule-clarified-fixes-the-v2-timeline) |
| 10 | Contest window could end before late joiners finish their 3 s hold | Resolution at t₀ + 4.0 s ([GAMEPLAY_V3 §4](GAMEPLAY_V3_PROPOSAL.md#4-claim-contest-exact-rules-fixes-the-v2-gap)) |
| 11 | Leader Trust was a free bonus, not a choice | Replaced by Pledge ([GAMEPLAY_V3 §5](GAMEPLAY_V3_PROPOSAL.md#5-leader-trust-replaced-by-pledge)) |

## 2. Size: corrected results (σ 0.20 for all species; the log-normal is kept)
No other model showed a meaningful advantage: fat-tailed mixtures either change nothing visible or break the 2.85× = 1 in 12.2M anchor ([v2 §1](ECONOMY_REVIEW_V2.md#1-size-system-review)).

| Session (random start) | Herds seen (mean) | Creatures seen (incl. own tracks) | P(≥ 1 Huge+) | P(≥ 1 Colossal+) | P(≥ 1 creature ≥ 2.0×) |
|---|---|---|---|---|---|
| 15 min | 3.08 | 36.4 | 30.6% | 3.6% | 0.96% |
| 45 min | 8.08 | 93.5 | 60.9% | 8.9% | 2.44% |

The herd mean is 3.08, not 2.5, because a herd's visible window lasts 208 s, so a session catches herds that started before it.

**Per server, herd creatures (110 per hour):**
| Event | v3 | v2 (5-min clock) |
|---|---|---|
| Huge+ | every 0.9 h | 0.8 h |
| Colossal+ | every 9.1 h | 7.6 h |
| ≥ 2.0× | every 34.4 h | 28.7 h |
| Titanic | every 90.9 h | 75.8 h |

**Supply per DAU per day: 17.7 owned creatures** (Followers 10.1, Leaders 1.7, Tracks 6.0). v2 said 9.3.
- The difference comes from the session mix: ASSUMPTION casual 50% × 1 × 20 min, regular 35% × 2 × 30 min, dedicated 15% × 3 × 60 min, so the mean is about 58 min/day against v2's 40.
- The rest is Tracking.

**Tier shares of owned creatures:** Common 1 in 1.7 · Uncommon 1 in 3.9 · Rare 1 in 8.2 · Epic 1 in 31.4 · Legendary 1 in 264.

| DAU | Per Common species/day | Titanic Common/month | Titanic Legendary/month | ≥ 2.85× of one Rare species/year | ≥ 2.0× Legendary/month |
|---|---|---|---|---|---|
| 1,000 | 3,478 | 10.4 | 0.20 | 0.02 | 0.53 |
| 10,000 | 34,780 | 104 | 2.0 | 0.21 | 5.3 |
| 100,000 | 347,802 | 1,043 | 20.1 | 2.1 | 53 |
| 1,000,000 | 3.48M | 10,434 | 201 | 21.4 | 532 |

**What this means:**
- The single-σ fix works: giant Legendaries now exist (20 Titanic Legendaries a month at 100k DAU).
- A 2.85× of any one species stays a yearly headline below about 500k DAU.
- "Titanic" alone is not rare at scale, which confirms that the exact "1 in N", records, coats and Kinship must carry top-end value.
- Tracking adds about 34% of supply, all Common to Rare. Watch Common prices in trades: if Commons flood, cut Tracking to 1 charge per 15 min.

## 3. Economy v3 results
**Constants:**
- Income: v2 values.
- Spot cost: 750 × (n − 6)³, raised ×1.5 because 12 h offline otherwise ends progression by day 23-56.
- Habitat cost: 2,250 × L^3.6 (cap 20, +10% each).
- Zones on days 30/60/90/120/150, each about 8 h of a typical Regular player's income.
- Offline: 30% for 12 h for everyone.
- Companions are excluded from income (not modelled separately; the top creatures are assumed displayed).
- Median of 12 runs per row.

### 3.1 Worst case: upgrades only, no cosmetics, no vault
| Style | Day 1 | Day 7 | Day 30 | Day 90 | Day 180 |
|---|---|---|---|---|---|
| Casual: income/s · banked (h of income) | 22 · 0.3 h | 145 · 1.7 h | 485 · 7.2 h | 1,353 · 49.5 h | 2,245 · **313 h** |
| Regular | 51 · 0.3 h | 278 · 0.8 h | 981 · 8.8 h | 1,932 · 153 h | 2,940 · **436 h** |
| Dedicated | 90 · 0.4 h | 555 · 2.5 h | 1,398 · 14.9 h | 2,536 · 282 h | 3,800 · **686 h** |

- Spots and habitat run out (before content zones) on day **74 casual, 48 regular, 31 dedicated**.
- Income gap: dedicated/casual is 2.9× at day 30.

### 3.2 Cosmetic spending scenarios (share of coins above 3 h of income spent per day)
Banked coins in hours of income:

| Scenario | Casual d30 / d90 / d180 | Regular d30 / d90 / d180 | Dedicated d30 / d90 / d180 |
|---|---|---|---|
| None | 7.2 / 49.5 / 313 | 8.8 / 153 / 436 | 14.9 / 282 / 686 |
| Low (10%) | 4.6 / 15.3 / 37.8 | 6.0 / 32.5 / 43.3 | 9.6 / 49.4 / 61.5 |
| Moderate (30%) | 6.7 / 4.8 / 12.2 | 4.0 / 8.2 / 13.7 | 7.6 / 13.7 / 18.4 |
| High (60%) | 5.5 / 1.1 / 5.6 | 2.6 / 3.1 / 6.1 | 4.6 / 5.3 / 7.4 |

Even **low** cosmetic spending stops runaway balances. Note that high spending slows upgrades: habitat 17-19 at day 180 for casual and regular players.

### 3.3 Sinks that don't need cosmetic purchases
| Variant (no cosmetics) | Banked at day 180 (h of income) | Note |
|---|---|---|
| + Companion training (3 slots × 10 levels, 4,000 × tier × L^2.5) | 286 / 415 / 683 | **Fails as a sink.** Total spent only 140-180M by day 180: 2-6% of what the same player banks in the worst case (2.5-9.4B) |
| **+ 24 h Sanctuary Vault** (passive income pauses at 24 h of income) | **24 / 24 / 24** | Bounded by construction. Progression unchanged: all styles reach 44 spots and habitat 20 |

**Income "lost" to a full vault by day 180** (compare: worst-case banked coins in 3.1):
| Style | Lost to the vault | Worst-case banked without a vault |
|---|---|---|
| Casual | 2.2B | 2.5B |
| Regular | 4.2B | 4.5B |
| Dedicated | 8.9B | 9.4B |

Nearly all the coins that would otherwise pile up are simply not earned.

- That lost income is the honest measure of how much of the late game has nothing to buy.
- The vault doesn't create goals; it only keeps balances (and coin prices in trades) sane.
- The real fix is **content cadence** (a zone and new species every ~30 days) and **wanted cosmetics**.

### 3.4 Conclusions
1. **No cost curve alone keeps an idle economy healthy after progression ends.** v1, v2 and v3 all show it. This is structural, not a tuning error.
2. **Recommended:**
   - The **24 h Vault**: bounded balances whatever players buy.
   - Content zones every 30 days.
   - A coin cosmetic catalog.
   - Kinship as cosmetic progression instead of a training sink (training as modelled is too small to matter).
3. The **vault must always exceed the dearest coin goal.** A 12 h vault blocked casual players from buying zones in a first run; 24 h does not.
4. **Supply is bigger than v2 thought** (17.7 vs 9.3 creatures per DAU per day). With storage 150, dedicated players release about 45 creatures a day, which is fine, but keep release rewards small (90 s of base income) so releasing never becomes a farm.

### 3.5 Pledge vs Follow (Leader decision)
- Player heuristic: pledge on Grand herds or when Bond ≥ 2.0. Others pledge 35% of the time (ASSUMPTION). Result: 22% of herds pledged.
- Average income value of the creature received: **Pledge 4.0/s vs Follow 2.3/s.** Pledging pays *when chosen at those moments*, at the cost of losing the Follower pick, and it gets worse the more others pledge.
- A playtest must confirm 20-60% pledge rates on Grand herds.

## 4. Assumptions (all unverified until alpha telemetry)
| Assumption | Value | Where |
|---|---|---|
| Play styles | Casual 1 × 20 min, Regular 2 × 30, Dedicated 3 × 60 | both scripts |
| DAU style mix (size supply) | 50 / 35 / 15% | size_review_v3 |
| Server population | 3-8 (weights .05 .10 .15 .20 .20 .30) | economy_review_v3 |
| Other players pledging | 35%, average Bond 1.75 | economy_review_v3 |
| Tracking use | 80% of available charges | both |
| Players keep (not spent) | 3 h of income | economy_review_v3 |
| Cosmetic spending | 0 / 10 / 30 / 60% of the excess per day | economy_review_v3 |
| Habitat match | ×1.2 + 0.05 per zone | economy_review_v3 |
| Trades | not modelled (coin transfers net out across players except the 5% burn) | — |
| Zone prices | from the median Regular income at the nearest report day (so zones 1-2 and 3-5 share a price) | economy_review_v3 |
