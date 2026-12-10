# Economy final audit (V3.1)

**Status: PROPOSED, not approved.** The approved economy in [ECONOMY](../../02_GAME_DESIGN/ECONOMY.md) is unchanged.

**Script:** [economy_final.py](../../../tools/sim/v3_1/economy_final.py) writes [economy_final_output.txt](../../../tools/sim/v3_1/economy_final_output.txt).
- Median of 8 seeded runs per style. Creature supply comes from the same event model as the [size audit](SIZE_AND_SUPPLY_AUDIT.md).
- Runs take ~4 min with `python tools/sim/v3_1/economy_final.py`.

## 1. Model (all rules PROPOSED; behaviour shares are ASSUMPTIONS)
| Rule | Value |
|---|---|
| Training | **Off.** Kinship is cosmetic only and never changes income |
| Income | Base per second: C 1 / U 2 / R 4 / E 8 / L 15, × size multiplier (2.0 at the extremes, 1.0 Normal), × coat (Standard 1 / Dusk 1.3 / Gilded 1.6 / Aurora 2: the **V2-proposed compression**; the approved [PERKS_AND_MUTATIONS](../../02_GAME_DESIGN/PERKS_AND_MUTATIONS.md) values are ×1/2/5/15, still in force until the owner decides F-09), × trait 1.2, × growth stage (0.5 / 1.0 / 1.25) |
| Display | Spots 6 → 24 (cost 750·(n−6)³) + 5 zones × 4 spots = **44**; only displayed creatures earn |
| Habitat | 20 levels, +10% each, cost 2,250·L^3.6 |
| Zones | Open on days 30/60/90/120/150, each priced at ~8 h of median Regular income (17.8M, 26.3M, 27.6M, 28.5M, 31.7M) |
| Offline | 30% of income for up to 12 h |
| **Vault** | Coins stop accruing above **24 h of current income** (anti-inflation cap) |
| Storage | 150 beyond display; overflow auto-releases the lowest earner for 90 s of its base income |
| Companions | Team of 3. Rule R1 "Out exploring": team members keep earning in their spot |
| Supply | 6.1 / 16.1 / 44.2 creatures per day (Casual / Regular / Dedicated) from the event model |
| Spending policy | Upgrades bought cheapest-first as soon as affordable; cosmetics take a share of coins above 3 h of income |

**Training (rejected, not re-simulated):** V3 included a training multiplier in its "recommended" run by mistake. Training adds a second, uncapped income multiplier and a grind. It conflicts with "Kinship is cosmetic", so V3.1 does not model it.

## 2. Results, recommended model, no cosmetic spending
| Style | Day | Spots | Habitat | Income/s | Earned (cum.) | Spent on upgrades | Banked | Banked (h of income) | Lost to vault (cum.) | Claimed/day | Released/day | Storage used |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Casual | 1 | 9 | 2 | 22 | 100k | 57k | 34k | 0.4 | 0 | 6.5 | 0 | 0% |
| Casual | 7 | 17 | 5 | 115 | 5.5M | 4.5M | 0.43M | 1.1 | 0 | 6.1 | 0 | 18% |
| Casual | 30 | 26 | 12 | 411 | 91M | 85M | 9.5M | 5.3 | 0 | 6.1 | 0.4 | 98% |
| Casual | 90 | 36 | 17 | 956 | 395M | 349M | 46M | 13.5 | 249M | 6.1 | 4.1 | 97% |
| Casual | 180 | 44 | 20 | 1,769 | 834M | 682M | 152M | **24.0** | 1.6B | 6.1 | 5.0 | 100% |
| Regular | 1 | 11 | 2 | 54 | 252k | 198k | 66k | 0.4 | 0 | 16.5 | 0 | 4% |
| Regular | 7 | 20 | 7 | 249 | 15M | 13M | 1.5M | 1.6 | 0 | 15.9 | 0 | 61% |
| Regular | 30 | 28 | 15 | 695 | 182M | 177M | 18M | 6.7 | 0 | 16.2 | 10.4 | 97% |
| Regular | 90 | 36 | 20 | 1,608 | 717M | 622M | 95M | 16.8 | 609M | 16.1 | 14.0 | 97% |
| Regular | 180 | 44 | 20 | 2,332 | 881M | 682M | 199M | **24.0** | 3.4B | 16.0 | 15.0 | 100% |
| Dedicated | 1 | 11 | 3 | 69 | 394k | 316k | 86k | 0.4 | 0 | 43.0 | 0 | 22% |
| Dedicated | 7 | 23 | 8 | 374 | 29M | 27M | 2.3M | 1.7 | 0 | 43.7 | 19.3 | 99% |
| Dedicated | 30 | 28 | 18 | 1,183 | 435M | 369M | 66M | 15.7 | 16M | 44.1 | 38.4 | 97% |
| Dedicated | 90 | 36 | 20 | 2,103 | 755M | 622M | 133M | 17.6 | 1.9B | 44.2 | 42.1 | 97% |
| Dedicated | 180 | 44 | 20 | 3,311 | 968M | 682M | 286M | **24.0** | 7.6B | 44.1 | 43.1 | 100% |

**Spots + habitat maxed:** Casual day 122, Regular day 64, Dedicated day 38. Storage first full on day 28 / 11 / 4.

What works:
- Progression is steady for months.
- Income per second rises 80× (Casual) to 48× (Dedicated) over 180 days.
- Dedicated players earn ~2.9× Casual at day 30, which is meaningful but not runaway.
- Zones are always bought: all styles reach 44 spots.
- With the vault, no style ever holds more than 24 h of income, so the coin supply can't inflate.

## 3. Unresolved problems (not hidden)
1. **Post-cap gap (F-08).** After spots and habitat max out, the only coin sink is a zone every 30 days.
   - Dedicated players hit that on day 38, Regular players on day 64.
   - Between zones, coins pile up to the vault and are lost: 7.6B for a Dedicated player by day 180, about 11× everything they spent on upgrades (682M).
   - A full vault every day feels bad ("my income is wasted").
   - **Options, all non-cosmetic:**
     - (a) **Journal Mastery**: spend coins to research a species (unlocks its Journal page, habitat decor variant and signature VFX upgrade). 12 species × 5 ranks.
     - (b) Habitat levels 21-30 on a steeper curve.
     - (c) Zones every 15 days instead of 30.
   - Recommended: (a) + (c). Needs a re-run of the sim before approval.
2. **Storage pressure.** Storage is full within 4 days (Dedicated) to 4 weeks (Casual). From then on, almost every new claim releases something: Dedicated players release 43 a day.
   - That creates constant "keep or release" decisions, good in moderation but fatiguing at 43 a day.
   - **Recommend:** an auto-release filter ("auto-release Normal-size Commons without a coat or trait"), set by the player, plus storage upgrades as a coin sink.
3. **No vault = inflation.** Without the vault, banked balances reach 282 / 436 / 669 h of income by day 180.
   - **The vault is required, not optional.** It is the only thing holding the 24 h line in this model.
4. **Leader pledge rate** affects Epic and Legendary supply ([size audit §5](SIZE_AND_SUPPLY_AUDIT.md#5-corrected-supply-event-model-1500-server-hours)). Not observable until alpha.

## 4. Companion opportunity cost
Compares income under the v3 rule (R0: team members are off display and earn nothing; storage refills the spot) with the V3.1 rule (R1: team keeps earning). Negative = income lost.

| Team choice | Style | Day 7 | Day 30 | Day 90 | Day 180 |
|---|---|---|---|---|---|
| **Highest earners** (the ones you want to show off) | Casual | **−28%** | −22% | −13% | −11% |
| | Regular | **−28%** | −15% | −14% | −6% |
| | Dedicated | **−23%** | −11% | −6% | −5% |
| Lowest displayed | all | −2% to −7% | −1% to −6% | 0 to −4% | ~0% |
| From storage (undisplayed) | all | −2% to +1% | −1% to 0% | −3% to 0% | 0% |
| Chosen for utility (verbs) | all | 0 to −4% | 0 to −5% | 0 to −2% | ~0% |

(Small positive values are run-to-run noise.)

**Conclusion:**
- Under the v3 rule, taking your best creatures costs a new player about a quarter of their income in the first week. Players would learn to bring their worst creatures, the opposite of the feature's purpose.
- **Rule R1 ("Out exploring") removes the cost.** It is what the recommended model uses, and it adds no exploit: income is identical with or without a team.

## 5. Cosmetic spending scenarios (the economy must work at "none")
Each cell shows banked hours, then cumulative coins spent on cosmetics. Cosmetics take 0 / 10 / 30 / 60% of coins above a 3 h reserve each day.

| Scenario | Style | Day 30 | Day 90 | Day 180 |
|---|---|---|---|---|
| none | Casual / Regular / Dedicated | 5.3 / 6.7 / 15.7 h | 13.5 / 16.8 / 17.6 h | 24 / 24 / 24 h |
| low | | 3.5 / 5.6 / 11.5 h | 12.5 / 15.2 / 16.1 h | 21.9 h (all) |
| moderate | | 6.6 / 4.4 / 9.3 h | 4.8 / 8.7 / 13.2 h | 11.8 / 13.7 / 17.7 h |
| high | | 5.4 / 1.0 / 4.6 h | 5.6 / 3.3 / 5.2 h | 5.6 / 6.1 / 7.4 h |

- The economy holds at **none**: the vault keeps balances ≤24 h with zero cosmetic spending.
- Cosmetics only lower balances; they are **not** what keeps the economy stable.
- (Moderate/high runs can show higher banked hours than "low" on some days because spending delays upgrades, which changes income. These are medians of 8 runs.)
- Coin cosmetics are a sink. Robux cosmetics are separate and covered in [MONETIZATION_REVIEW_V3](../MONETIZATION_REVIEW_V3.md).

## 6. Inflation risk summary
| Risk | Status |
|---|---|
| Coin balances grow without limit | **Controlled by the vault** (≤24 h); severe without it |
| Prices go stale as income grows | Spot and habitat costs are steep power curves; zones priced from income on release day |
| Creature oversupply | 15.3 per DAU per day; storage pressure handled by release (§3.2) |
| Wasted income after max | **Open** (§3.1, F-08) |
| Trading-coin inflation | Coins can be added to trades with a 5% burn ([ECONOMY](../../02_GAME_DESIGN/ECONOMY.md)); creature-for-creature stays the stable value store. Coin prices in trades still rise with income: not modelled here |
