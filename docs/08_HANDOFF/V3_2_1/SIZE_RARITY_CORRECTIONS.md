# Size and rarity corrections (V3.2.1)

> **Corrected in V3.2.2** ([FINAL_CONSISTENCY_REPORT](../V3_2_2/FINAL_CONSISTENCY_REPORT.md)): the mint-odds formula below multiplied Normal-size creatures by 1, so it was not the probability of a whole generation event. V3.2.2 includes P(Normal class) = 0.70, renames the population-weighted number to **attribute rarity index**, and records each Leader's real spawn table. The text below is kept as the V3.2.1 record.

**Status: PROPOSED.** This replaces the rarity score in [SIZE_RARITY_FINAL §5](../V3_2/SIZE_RARITY_FINAL.md) and the "1 in N" on the v1 card. The size model itself is unchanged (σ 0.20, stored z, class from percentile).
- Code: [rarity.py](../../../tools/sim/v3_2_1/rarity.py), the one shared rarity module. The V3.2.1 economy imports it.
- Output: [rarity_output.txt](../../../tools/sim/v3_2_1/rarity_output.txt). It was freshly generated, and every self-test passed.

## 1. Errors corrected
| # | Error | Where | Correction |
|---|---|---|---|
| 1 | **Trait total stated as 7.83%.** The real total is 1/30 + 1/40 + 1/40 + 1/50 = **10.333%** | V3.2 balance table note, BALANCE_CONFIGURATION_V3_2 §2 item 7 | Corrected in the V3.2.1 docs; `rarity.py` asserts the total. PERKS ("~10%") was right. The V3.2 rows are kept as history with a pointer here |
| 2 | **Named species ignored.** The score used the tier share ("Common, 1 in 2"), but there are 3 Commons, 3 Uncommons, 3 Rares, 2 Epics and 1 Legendary | `size_rarity.py` §5, `economy.py` | P(species) = P(tier from this source) ÷ species in that tier |
| 3 | **Tier odds hardcoded twice** (2 / 3.8 / 5.5 / 27 / 252) | `size_rarity.py`, `economy.py` | One module reads the canonical config. Nothing is duplicated |
| 4 | **Acquisition source ignored.** A Grand Leader and a Tracking find got the same odds | all of the above | Each creature stores its **spawn table**. Mint odds are exact for that table (§3) |
| 5 | **Size odds were two-sided and "1 at the median"**, mixed into a product that wasn't the probability of any real event | `size_rarity.py` §5 | Mint odds use the one-sided tail on the creature's own side, and only when the size is outside the Normal class (§3). Two-sided extremeness is kept as a separate number |
| 6 | **ART-24 card "1 in 888,800"** = 2 (Common share) × 1,111 (the Colossal *class* share, not the exact size) × 400 (Gilded) | CREATURE_SYSTEM example, UI_UX_DESIGN, ART-24 | It dropped the trait (×30), the named species (×3) and the source. The correct figure for that creature as a Follower roll is **1 in 128.4M**. Corrected sample: ART-24b (§5) |
| 7 | ART-24 said "Top 0.06% of Clovertails" for 1.942× | ART-24 | At σ 0.20, 1.942× is **among the largest 0.045%** |
| 8 | The card text used "bigger/smaller than 99.99…%" | V3.2 `size_rarity.py` | This wasn't arithmetically wrong (the code printed "smaller than 99.992%" for 0.47×), but it was hard to read and rounded badly near 100%. It's now **"Among the largest/smallest X%"**, from the stored z |

## 2. Size card text (directional, from the stored z)
| Size shown | Class | Percentile P(Z ≤ z) | One-sided "1 in N" | Card text |
|---|---|---|---|---|
| 0.351× | Microscopic | 0.0000000826 | 1 in 12.1M | Among the smallest 0.00000826% of Clovertails |
| 0.41× | Microscopic | 0.0000041366 | 1 in 241,746 | Among the smallest **0.000414%** of Clovertails |
| 0.47× | Microscopic | 0.0000799676 | 1 in 12,505 | Among the smallest **0.008%** of Clovertails |
| 1.0× | Normal | 0.5 | (none) | Typical size for a Clovertail |
| 1.25× | Large | 0.8677 | 1 in 7.6 | Among the largest 13% of Clovertails |
| 2.11× | Titanic | 0.9999056 | 1 in 10,589 | Among the largest 0.00944% of Clovertails |
| 2.5× | Titanic | 0.9999977 | 1 in 433,130 | Among the largest 0.000231% of Clovertails |
| 2.85× | Titanic | 0.99999992 | 1 in 12.2M | Among the largest **0.00000818%** (larger than ~99.999992%) |
| 3.0× | Titanic | 0.99999998 | 1 in 50.6M | Among the largest 0.00000198% of Clovertails |
| 0.25× (clamped, z = −7.5) | Microscopic | 3.2 × 10⁻¹⁴ | 1 in 3.13 × 10¹³ | Among the smallest 0.0000000000032% |
| 4.00× (clamped, z = +7.5) | Titanic | 1 − 3.2 × 10⁻¹⁴ | 1 in 3.13 × 10¹³ | Among the largest 0.0000000000032% |

**Rules:**
- The text always comes from the stored z, never from the rounded size.
- Clamping changes only how big the creature looks. Two clamped creatures still rank correctly.
- Normal class (15th-85th percentile) shows "Typical size". Showing "among the largest 40%" would be noise.
- The UI shows 3 significant digits. Anything rarer than 1 in 10¹² shows "fewer than 1 in a trillion".

**Tested** (asserts in `rarity.py`):
- upper tail = 1 − P(Z ≤ z) for 1.25×, 2.11×, 2.5×, 2.85× and 3.0×;
- lower tail = P(Z ≤ z) for 0.351×, 0.41× and 0.47×;
- the three owner examples to within 2%;
- the clamp cases.

## 3. Separate rarity quantities
| # | Quantity | Formula | Shown where |
|---|---|---|---|
| 1 | Size percentile (species-conditioned) | P(Z ≤ z) | Bell-curve bar on the card |
| 2 | One-sided size rarity | Φ(−\|z\|) | "Among the largest X%" |
| 3 | Two-sided extremeness | 2Φ(−\|z\|) | Records board ("most extreme Pinecub") |
| 4 | Coat probability | config `coat_probs` | "Gilded · 1 in 400" |
| 5 | Trait probability | config `traits` (no trait = 89.67%) | "Thrifty · 1 in 30" |
| 6 | Species probability | P_source(tier) ÷ species in tier | Inside mint odds |
| 7 | Acquisition source | Follower, Straggler, Leftover, Leader (Normal or Grand), Tracking (matched or not), Welcome Stray | Provenance line |
| 8 | **Mint odds** (exact) | P(species \| source) × P(coat) × P(trait) × [Φ(−\|z\|) if outside Normal, else 1] | Card: "1 in N (Follower roll)" |
| 9 | **Collectible index** (ranking) | Same product, with the species share from the whole supply mix | Records, sorting, trade lopsidedness warning. **Never shown as a drop chance** |

**Why mint odds is exact.** In the generation process, the tier (from the source's table), the species within the tier (uniform), z, the coat and the trait are **independent draws**. The event "from this source: this species, this coat, this trait, at least this far out on this side" is therefore exactly the product. A Normal-class size contributes 1, meaning size isn't part of the event, so a 1.02× creature isn't credited with "1 in 2" for being slightly above the median.

**Why there's also an index.** Mint odds depend on the source, so a plain Grovehorn is "1 in 9.6" from a Grand Leader. That's true, but it makes a Legendary look common. The population-weighted index (1 in 288 for a plain Grovehorn across all supply) ranks creatures fairly across sources. It's a **model estimate of the current supply mix**, so it's labelled "Collectible index", it's frozen at mint, and it's never phrased as a chance.

### Source tables (from the canonical config)
| Species (tier) | Follower / Straggler / Leftover | Normal Leader | Grand Leader | Tracking | Tracking, matched verb |
|---|---|---|---|---|---|
| each Common | 1 in 4.8 | never | never | 1 in 4.3 | 1 in 5.5 |
| each Uncommon | 1 in 10.0 | never | never | 1 in 12.0 | 1 in 8.6 |
| each Rare | 1 in 37.5 | 1 in 3.8 | never | 1 in 60 | 1 in 30 |
| each Epic | never | 1 in 10 | 1 in 2.3 | never | never |
| Grovehorn | never | 1 in 50 | 1 in 8.3 | never | never |

Leader tables are at full population. With fewer than 3 pledgers at the draw, the **stored** table is the adjusted one ([MIGRATION_VALIDATION §2](../V3_2/MIGRATION_VALIDATION.md#2-leader-low-population-adjustment)), so the mint odds of that Leader are correct for the draw that actually happened.

### Examples
| Creature | Source | Mint odds | Collectible index | V3.2 score (wrong) |
|---|---|---|---|---|
| Clovertail 1.02× Standard | Follower | 1 in 5.6 | 1 in 6.7 | 1 in 2.2 |
| Clovertail 1.942× Gilded Thrifty (ART-24) | Follower | **1 in 128.4M** | 1 in 155.5M | 1 in 26.5M |
| Clovertail 1.942× Gilded | Follower | 1 in 4.8M | 1 in 5.8M | 1 in 884,246 |
| Dandelynx 1.30× Dusk | Tracking, matched | 1 in 14,118 | 1 in 7,744 | 1 in 1,160 |
| Sunstag 1.0× | Normal Leader / Grand Leader | 1 in 11.5 / 1 in 2.6 | 1 in 63 | 1 in 27 |
| Grovehorn 1.0× | Grand Leader / Normal Leader | 1 in 9.6 / 1 in 57.4 | 1 in 288 | 1 in 252 |
| Grovehorn 0.62× Gilded Thrifty | Grand Leader | 1 in 11.9M | 1 in 358M | 1 in 180M |
| Welcome Stray | Gift | (no odds: shown as "Welcome Stray") | 1 in 6.7 | n/a |

## 4. Mint record: what is stored, forever
| Field | Why |
|---|---|
| `source` | Follower, Straggler, Leftover, LeaderNormal, LeaderGrand, Tracking, TrackingMatched, Welcome, Event:<id> |
| `gen_version` | Which generation rules applied (e.g. `v3.2.1`) |
| `species`, `z` (double), `coat`, `trait` | The rolls |
| `spawn_table_id` + the tier probabilities used | Includes any low-population adjustment. Lets anyone recompute the odds |
| `mint_odds` (double) and `collectible_index` (double) | Computed once at claim. **Never recomputed** |
| `server_id`, `claimed_at`, `first_owner` | Provenance (already planned) |

**A later balance change never changes the rarity of a creature already owned:**
- New creatures get the new `gen_version` and their own odds.
- Records boards can filter by generation ("Gen 1 Titanic").

This amends D-009 ("store multiplier, percentile and distribution version"): the percentile is replaced by z, and the source and spawn table are added.

## 5. Card specification (corrected)
![ART-24b corrected sample](../../../assets/concepts/ui/ART-24b_inspection_card_corrected.png)

[ART-24b](../../../assets/concepts/ui/ART-24b_inspection_card_corrected.png) is the original ART-24 with only the data rows corrected (the original is kept unchanged):

| Row | Content |
|---|---|
| Size | `1.942× COLOSSAL` (3 decimals on the card, 2 elsewhere) |
| Size bar | Bell curve with the creature's mark; text "Among the largest 0.045% of Clovertails" |
| Coat | `Gilded (1 in 400)`; Standard shows no odds |
| Trait | `Thrifty · 1 in 30 · +30% income`; no trait shows nothing |
| **Odds** (was "Rarity") | `1 in 128.4M (Follower roll)`: the mint odds with the source named. Hidden for gifts |
| Provenance | Source · first owner · date · generation |

The collectible index isn't printed on the card. It drives sorting, records and the trade warning.

**Rule: never multiply odds across creatures, and never show a price.**
