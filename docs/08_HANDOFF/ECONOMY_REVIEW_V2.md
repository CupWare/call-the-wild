# Economy review v2: size math and coin economy

**Status: PROPOSED.** Nothing in [SIZE_RANDOMIZATION](../02_GAME_DESIGN/SIZE_RANDOMIZATION.md) or [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) changes until the owner approves it.

All numbers below come from scripts that ran on 2026-12-10 and pass their self-checks:
- [size_review_v2.py](../../tools/sim/size_review_v2.py) ([output](../../tools/sim/size_review_v2_output.txt))
- [economy_review_v2.py](../../tools/sim/economy_review_v2.py) ([output](../../tools/sim/economy_review_v2_output.txt))

The v1 scripts are unchanged.

## 1. Size system review
### 1.1 The ten checks from the brief
| # | Check | Result |
|---|---|---|
| 1 | Combined upper + lower tail | **v1 doc error.** "≥ 2.0× or ≤ 0.5× = 1 in 3,782" is one tail. Either tail = **1 in 1,891** (R-05). Same pattern: ≥ 2.5× or ≤ 0.4× = 1 in 216,565; ≥ 2.85× or ≤ 0.351× = 1 in 6,113,737. |
| 2 | Every percentile class | Verified analytically and by 10M Monte Carlo rolls: every class within 5 standard errors (v1 self-check, re-run). Bands per σ are listed in the output file. |
| 3 | Every reported probability | Correct as **one-tail** values: 2.0× 1 in 3,782; 2.5× 1 in 433,130; **2.85× 1 in 12,227,473** (the anchor, unchanged); 3.0× 1 in 50,629,671; 0.35× 1 in 13,085,984. |
| 4 | Effect of the 0.25-4.0 clamp | Negligible. Hitting a clamp is 1 in 480 billion per side at σ 0.20 and 1 in 68 million at σ 0.25. Keep the clamp as a safety rail. |
| 5 | Three variance levels | Mathematically fine, but **assigned backwards in the catalog** (R-07): Epic and Legendary get Low σ, Commons get High σ. See 1.3. |
| 6 | Log-normal vs fat-tailed mixtures | A mixture that keeps the 2.85× anchor changes nothing visible: P(≥ 1.5×) is 1 in 47 in both. Mixtures that boost the visible range destroy the anchor (2.85× becomes 1 in 72,000-138,000). **Keep the log-normal.** |
| 7 | Enough exciting visual discoveries? | Modest: a 15-min session sees a Huge+ creature 28% of the time and a ≥ 2.0× one 0.9% of the time. Per server, a Huge+ appears about every 0.8 h and a Colossal+ every 7.6 h. Raise excitement through **presentation and uses**, not odds ([GAMEPLAY_V2 §6](GAMEPLAY_V2_PROPOSAL.md#6-size-presentation-and-uses)). |
| 8 | Exact percentiles vs broad classes | **Both.** The class for quick reading (kids), and the exact "1 in N" for collectors. But the stored 6-decimal percentile can't express anything rarer than about 1 in 2M: 2.85× and 3.0× both store 1.000000 (R-06). **Store `z`.** |
| 9 | Understandable to players | Lead with the class name and colour, then "bigger than 91% of Clovertails", then "1 in N" under More. One σ for every species means one table to learn. |
| 10 | Supply at different DAU | Table 1.4. |

### 1.2 Precision of the stored percentile (σ 0.20)
| Size | True rarity | Stored percentile (6 dp) | Card would show |
|---|---|---|---|
| 1.9× | 1 in 1,503 | 0.999335 | top 0.0665% |
| 2.3× | 1 in 64,108 | 0.999984 | top 0.0016% |
| 2.5× | 1 in 433,130 | 0.999998 | top 0.0002% |
| 2.85× | 1 in 12,227,473 | **1.000000** | **top 0.0000%** |
| 3.0× | 1 in 50,629,671 | **1.000000** | **top 0.0000%** |

Fix: store `z` (float, 5 decimals; immutable), keep `sizeRoll` (3 dp) and `sizeClass`, and compute "1 in N" = 1/Φ(−|z|) at display time. `distVersion` stays.

### 1.3 Species variance: proposal
At 100k DAU (MVP catalog, ~9.3 claims per DAU per day):
| Species (tier, v1 variance) | Claimed/day | Titanic/month | ≥ 2.0×/month | ≥ 2.85×/year |
|---|---|---|---|---|
| Clovertail (Common, High σ .25) | 171,457 | 514 | 14,303 | **876** |
| Mossmoose (Rare, Standard σ .20) | 45,716 | 137 | 363 | 1.4 |
| Sunstag (Epic, Low σ .15) | 14,778 | 44 | 0.85 | 0 |
| Grovehorn (Legendary, Low σ .15) | 3,370 | 10 | **0.19** | 0 |

Read: a giant Legendary is almost impossible, and 2.85× Commons are routine. That is the reverse of what makes a collectible exciting.

**Proposal: σ = 0.20 for every launch species.**
- The 2.85× anchor (1 in 12.2M) then holds for every species. A Legendary Titanic is 2.10×+ and genuinely huge.
- Keep the variance field for deliberately marketed event species only (e.g. a seasonal "wild-size" Common), and never for Epic or Legendary.
- Nothing has launched yet, so this needs no `distVersion` bump. After launch, any change bumps `distVersion` and old creatures keep their stored values.

### 1.4 Supply at different DAU (σ 0.20 for all species, per species)
Claims per DAU per day ≈ 9.3 (about 40 min of play: 8 Followers + ~1.3 Leader wins). Tracking would add up to ~1× more Common-Rare supply; it is not included here (task T-02).
| DAU | Common species/day | Titanic Common/month | Titanic Legendary/month | ≥ 2.85× of one Rare species/year |
|---|---|---|---|---|
| 1,000 | ~1,700 | ~5 | ~0.1 | ~0.01 |
| 10,000 | ~17,000 | ~51 | ~1 | ~0.14 |
| 100,000 | ~171,000 | ~514 | ~10 | ~1.4 |
| 1,000,000 | ~1.7M | ~5,140 | ~101 | ~14 |

Interpretation: at any realistic DAU, "Titanic Common" is a monthly sight, so **the class alone isn't enough value signal**. The exact "1 in N", records and species tier carry the top end. A 2.85× of any species stays a once-per-year headline even at 100k DAU. Small sizes are symmetric: Microscopic is as rare as Titanic.

### 1.5 Value of small creatures
Income multipliers already treat extremes symmetrically. v2 adds **Pocket Pal** (a carried cosmetic display that earns nothing while carried) and smallest-per-species records. These give tiny creatures *demand*, not just rarity.

## 2. Coin economy review
### 2.1 v1 re-run (as designed, median of 20 runs)
| Style | Day | Spots | Habitat | Income/s | Coins banked | Banked in hours of income |
|---|---|---|---|---|---|---|
| Casual (20 min/d) | 1 | 13 | 4 | 42 | 40k | 0.3 |
| | 7 | 20 | 11 | 479 | 1.8M | 1.2 |
| | 30 | 26 | 15 | 2,051 | 54M | 7.6 |
| | 90 | 29 | 19 | 5,467 | 348M | 16.9 |
| | 180 | 30 | 21 | 7,560 | 2.0B | **75.8** |
| Regular (60 min/d) | 1 | 15 | 7 | 159 | 120k | 0.2 |
| | 7 | 22 | 13 | 1,344 | 9.0M | 1.8 |
| | 30 | 27 | 17 | 4,311 | 159M | 8.3 |
| | 90 | 30 | 20 | 8,553 | 1.0B | 35.7 |
| | 180 | 30 | 22 | 12,549 | 5.8B | **135.7** |
| Dedicated (180 min/d) | 1 | 18 | 8 | 459 | 437k | 0.3 |
| | 7 | 25 | 15 | 3,319 | 34M | 2.8 |
| | 30 | 30 | 19 | 8,316 | 445M | 16.0 |
| | 90 | 30 | 22 | 17,182 | 4.9B | 89.2 |
| | 180 | 30 | 24 | 20,428 | 18.1B | **245.4** |

**Diagnosis:**
- Technically nothing "inflates": supply of creatures is fixed and the sinks still exist.
- In practice, though, from about day 30 the **next purchase costs orders of magnitude more than a player can save**. Habitat 24 costs about 15B and habitat 25 about 29B, so coins pile up with nothing meaningful to buy.
- Income spans about 490× between a day-1 casual (42/s) and a day-180 dedicated player (20,428/s), which makes coin prices in trades swing wildly between new and veteran players.
- The causes:
  - Steep tier income: Legendary is 120× a Common.
  - Multiplicative size and coat bonuses: Aurora ×15, Titanic ×5.
  - +12% per habitat level up to 25 levels.
  - Exponential costs that outrun everything else.

### 2.2 v2 proposal (what changes and why)
| Lever | v1 | **v2** | Why |
|---|---|---|---|
| Base income by tier (coins/s) | 1 / 3 / 10 / 35 / 120 | **1 / 2 / 4 / 8 / 15** | Rarity drives trade and status value; income stays readable |
| Size class multiplier (both extremes) | up to ×5 | **up to ×2** (1.05 / 1.3 / 1.6 / 2) | Extremes still earn more, without runaway |
| Coat multiplier | ×2 / ×5 / ×15 | **×1.3 / ×1.6 / ×2** | Same |
| Trait (Thrifty) | ×1.3 | ×1.2 | |
| Spots | 6 → 30, 2,000 × 1.75^(n−7) | 6 → 24 base, **400 × (n−6)³**; +4 per habitat zone (5 zones arrive with updates → 44) | Polynomial: affordable goals all the way |
| Habitat levels | +12% each, cap 25, 6,000 × 1.9^(L−1) | **+10% each, cap 20, 1,500 × L^3.6** | Reachable end within the season |
| **Habitat zones** (new sink) | none | One per content update (days 30, 60, 90, 120, 150), priced at ~6 h of a typical Regular player's income on release, × 1.6 per zone | Renewable sink tied to content; each zone brings new species and +4 spots |
| **Coin cosmetics** (decor, pedestals, nameplate frames, card frames) | small catalog | Large and growing catalog; prices from 10 min to 2 days of typical income | The long-term sink; everything is optional |
| Growth | ignored by sim | Young ×0.5 (first 30 min), Adult ×1, Elder ×1.25 (after 10 h displayed) | Modelled now |
| Offline | 30% for 8 h | unchanged | |
| Trade coin burn | 5% | unchanged | |
| Release | 90 s of base income | unchanged | |

### 2.3 v2 results (median of 20 runs; decor rule: players keep ~3 h of income and spend half the rest on cosmetics)
| Style | Day | Spots | Habitat | Income/s | Banked | Banked in h of income | Spent on cosmetics |
|---|---|---|---|---|---|---|---|
| Casual | 1 | 9 | 2 | 13 | 15k | 0.4 | 0 |
| | 7 | 19 | 5 | 145 | 516k | 1.1 | 0 |
| | 30 | 24 | 12 | 477 | 9.2M | 5.5 | 24M |
| | 90 | 28 | 15 | 962 | 19M | 5.7 | 358M |
| | 180 | 32 | 17 | 1,390 | 28M | 5.7 | 1.4B |
| Regular | 1 | 11 | 2 | 36 | 25k | 0.2 | 0 |
| | 7 | 22 | 7 | 293 | 1.1M | 1.0 | 0 |
| | 30 | 28 | 15 | 853 | 8.1M | 2.7 | 54M |
| | 90 | 32 | 18 | 1,622 | 36M | 6.4 | 827M |
| | 180 | 36 | 20 | 2,334 | 54M | 6.4 | 2.8B |
| Dedicated | 1 | 13 | 3 | 71 | 76k | 0.3 | 0 |
| | 7 | 24 | 11 | 625 | 6.4M | 2.8 | 0 |
| | 30 | 28 | 18 | 1,220 | 21M | 5.6 | 189M |
| | 90 | 36 | 20 | 2,395 | 40M | 4.6 | 2.1B |
| | 180 | 44 | 20 | 3,785 | 114M | 8.4 | 7.4B |

**The same v2 run without any cosmetic spending** (worst case: nobody buys decor):
| Style | Day 30 banked (h of income) | Day 90 | Day 180 |
|---|---|---|---|
| Casual | 13M (6.6 h) | 194M (38.6 h) | 1.6B (195 h) |
| Regular | 17M (5.5 h) | 730M (117 h) | 3.1B (293 h) |
| Dedicated | 98M (19.9 h) | 2.2B (254 h) | 7.5B (557 h) |

Day when spots and habitat levels run out (base caps, before zones): v1 never within 180 days (always out of reach); **v2: Dedicated day 39, Regular day 132, Casual not within 180 days**.

### 2.4 What the simulations say (honestly)
1. **v2 fixes the early and mid game.**
   - Goals stay reachable: banked coins are 1-6 h of income through day 30 for every style.
   - Income spreads less between play styles: dedicated/casual is 2.6× at day 30 (v1: 4.1×).
   - Absolute numbers stay human-sized: hundreds to a few thousand coins/s instead of tens of thousands.
   - **Not fixed by v2:** the growth ratio within one style is similar (Regular day 1 → day 180: v1 79×, v2 65×). A new player still earns far less than a veteran; that's acceptable for passive income, and it is why creature-for-creature trading, not coins, is the main value store.
2. **No capacity curve alone stops late-game piling.** Once upgrades run out, coins accumulate in v1 and v2 alike (the no-cosmetics table). What keeps coins meaningful is **renewable, wanted sinks**: content-tied habitat zones and a coin cosmetic catalog. The decor-spending behaviour is an ASSUMPTION; soft-launch telemetry must confirm players buy coin cosmetics.
3. **Do not just raise costs exponentially.** That's what v1 did, and it turns late goals into unreachable numbers.
4. **Trading:** creature-for-creature trades are unaffected by coin levels. The 5% coin burn and v2's bounded balances keep coin sweeteners meaningful. Market medians in the trade UI need ≥ 5 trades per bucket per week. At low DAU most buckets won't have that, so the rarity-band fallback is necessary.

### 2.5 Model limitations
- Players are modelled by playtime only; real behaviour comes from alpha telemetry.
- Tracking supply is not simulated yet (T-02). It adds Common-Rare creatures and will fill spots faster: re-tune spot costs after.
- The habitat-match bonus is a flat average (×1.2, plus 0.05 per zone). Purchases are ignored (capacity passes are removed in [MONETIZATION_V2](MONETIZATION_V2.md), so they shouldn't matter).
- Zone prices are calibrated from a probe run of Regular players, so they move slightly between runs.
