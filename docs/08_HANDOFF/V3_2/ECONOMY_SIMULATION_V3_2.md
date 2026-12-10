# Economy simulation V3.2

**Status: PROPOSED.** Every number here is a **simulation result under stated assumptions**, not a forecast.
- Code: [economy.py](../../../tools/sim/v3_2/economy.py).
- Output: [economy_output.txt](../../../tools/sim/v3_2/economy_output.txt).
- Config: [balance_config.py](../../../tools/sim/v3_2/balance_config.py), see [BALANCE_CONFIGURATION_V3_2](BALANCE_CONFIGURATION_V3_2.md).
- Rebuild everything with `python tools/sim/v3_2/run_all.py` (~40 min on 16 processes). Seeds are fixed, so outputs are reproducible.

## 1. What changed from V3.1
| V3.1 problem | V3.2 model |
|---|---|
| Daily averages; creatures aged all day | **Event-level:** every creature arrives at a time from the real supply (migration bags + stateful Tracking), and grows only while displayed. Growth is v1 tier durations (C 15 min + 4 h … L 2 h + 24 h). A self-check fails if growth exceeds time owned |
| Habitats, zones and storage ignored | Habitat match ×1.25 and levels, 5 zones, storage cap, release, blocked claims, all modelled |
| The coin cap discarded active-play income | The vault is applied only to offline earnings; "active lost" is measured and must be 0 |
| Silent auto-release | Releases happen only through the player's own filter, or a manual release (an ASSUMPTION: 80% of players release manually when full; otherwise the claim is blocked) |
| 8 runs, means only | **100 paired runs per style per scenario** (common random numbers), medians, p10-p90, mean ± 95% CI, and paired ratio CIs |
| Hardcoded values | Every balance value comes from the config; each alternative is a named `scenario()` |

**Self-checks** (each run, all passed): no negative coins, unique creature IDs (no duplicate ownership), displayed ≤ spots, stored ≤ storage cap, growth ≤ time owned, Tracking charges within limits. One reward per player per herd and herd conservation are checked in [migration.py](../../../tools/sim/v3_2/migration.py).

**Behaviour assumptions** (not balance values):
- Play styles: Casual 20 min × 1 session a day, Regular 30 min × 2, Dedicated 60 min × 3.
- The player buys the cheapest upgrade first.
- Placement policy: income-greedy unless a scenario says otherwise.

## 2. Progression pacing (recommended values)
Median [p10-p90] income per second:

| Day | Casual | Regular | Dedicated |
|---|---|---|---|
| 1 | 11 [7-18] | 44 [30-70] | 122 [89-165] |
| 7 | 161 [115-225] | 402 [315-533] | 825 [647-1.0k] |
| 30 | 632 [524-798] | 1.4k [1.1k-1.7k] | 2.2k [1.9k-2.6k] |
| 90 | 1.7k [1.4k-2.0k] | 2.6k [2.3k-3.1k] | 3.7k [3.3k-4.0k] |
| 180 | 2.8k [2.4k-3.0k] | 3.7k [3.4k-4.3k] | 5.3k [4.9k-5.6k] |

Displayed spots / habitat level (median):

| Day | Casual | Regular | Dedicated |
|---|---|---|---|
| 7 | 17 / 5 | 23 / 7 | 24 / 12 |
| 30 | 24 / 12 | 28 / 17 | 28 / 20 |
| 90 | 32 / 20 | 36 / 20 | 36 / 20 |
| 180 | 44 / 20 | 44 / 20 | 44 / 20 |

**Reading:**
- Income gaps between styles shrink over time:
  - Dedicated vs Casual is 11× on day 1 and 1.9× on day 180.
  - Spots open on calendar days through zones, so nobody can buy ahead of the zone schedule.
- **Spots are gated mostly by zone days, not coins, after day 30** (Casual players are still coin-limited at day 90). Every style has 44 spots by day 180; the last zone opens on day 150. That's a deliberate pacing choice (zones are content), but it means coins pile up for spending on the endgame sink.
- Habitat maxes out at level 20 by day 30 for Dedicated players and by day 90 for everyone else.
- **The 44 spots need a device performance test** (B-10): 8 players × 44 = 352 displayed creatures per server.

### Growth
- Elders shown at day 7: Casual 88%, Regular 91%, Dedicated 88%. At day 30 it's 96% for all.
- Growth is fast relative to collection. By the end of week one the displayed set is mostly Elders, so the Elder ×1.25 multiplier is close to universal and works as a **cosmetic and trade marker**, not a pacing lever.
- If the owner wants growth to matter longer, multiply durations (e.g. ×3). That's an ASSUMPTION-free change to test in the alpha.

## 3. Display choices change the economy
Regular day-30 income relative to income-greedy placement (paired ratio, mean ± 95% CI):

| Placement | Ratio | Top-3 share of income | Mean log10 rarity shown | Plain Commons shown |
|---|---|---|---|---|
| Income-greedy (REC assumption) | 1.000 | 24% | 2.32 | 0% |
| Mixed (half income, half rarest) | 0.808 ± 0.013 | 28% | 2.86 | 7% |
| Showcase (rarest first) | **0.446 ± 0.016** | 42% | 3.16 | 29% |
| Random | 0.145 ± 0.009 | 38% | 1.13 | 50% |
| V3 companion rule (3 rarest earn nothing) | 0.922 ± 0.015 | 22% | 2.19 | 0% |

**Finding:** a player who shows off their rarest creatures earns **less than half**. That puts collecting and earning in direct conflict.
- Proposed fix (not yet simulated): **Showcase pedestals**, 3-5 display-only slots outside the earning spots.
- The V3.1 rule (companions keep earning while "Out exploring") is right: the V3 rule costs 8%.
- The prototype's showcase task ([PROTOTYPE_REVISED §3.4](PROTOTYPE_REVISED.md#34-showcase-choice)) measures which placement real players use.

## 4. Storage A, B, C compared
Blocked claims by day 180 (a claim is blocked when storage is full and the player doesn't release anything) and releases per day, all median:

| Storage option | Casual blocked | Regular blocked | Dedicated blocked | Regular released/day | Regular d30 income ratio |
|---|---|---|---|---|---|
| A. Hard block only (150) | 163 | 507 | 1,536 | 11.2 | 0.940 ± 0.012 |
| B. Opt-in filter only | 26 | 143 | 495 | 13.2 | 1.012 ± 0.009 |
| C. Coin upgrades only (+50 × 6) | 102 | 448 | 1,476 | 9.9 | 1.000 ± 0.000 |
| **REC: B + C** | **0** | **84** | **436** | 11.9 | 1.000 |
| V3.1 silent auto-release | 0 | 0 | 0 | 14.0 | 1.013 ± 0.009 |

- **Recommended: B + C.** Upgrades give room; the filter removes only plain-coat, no-trait Small/Normal/Large Commons and Uncommons, and **only if the player turns it on**.
- Blocked claims are about 3% of a Regular player's claims and 6% of a Dedicated player's. They happen when storage is full of creatures the player chose to keep. A blocked claim shows "Storage full: release or upgrade", never a silent loss.
- V3.1's silent auto-release has the fewest blocks but violates the brief: nothing valuable may be released without an explicit player setting.

## 5. Tier, coat and size income compared
Tier-table scenarios rescale all coin costs so that pacing matches (median Regular income at day 7). Raw coin totals therefore differ by scale; **pacing and concentration** are what to compare.

| Scenario | Regular d30 ratio | Mastery ranks d180 (Casual / Regular) | Top-3 share d30 (Casual / Regular / Dedicated) |
|---|---|---|---|
| Tier v1 1/3/10/35/120 | 2.902 ± 0.043 (coin scale) | 52 / 99 | 32% / 30% / 24% |
| **Tier REC 1/2/5/12/30** | 1.000 | 52 / 95 | 25% / 24% / 20% |
| Tier V3.1 1/2/4/8/15 | 0.660 ± 0.009 (coin scale) | 50 / 89 | 22% / 19% / 17% |
| Coat v1 1/2/5/15 | 1.066 ± 0.016 | 54 / 97 | |
| Coat V3.1 1/1.3/1.6/2 | 0.982 ± 0.006 | 52 / 94 | |
| Size v1 (max 5×) | 1.015 ± 0.006 | 53 / 95 | |
| Size V3.1 (max 2×) | 0.983 ± 0.004 | 52 / 94 | |

**Reading:**
- **Tier tables** barely change pacing once costs are scaled. What they change is **how much a single creature matters**.
  - Under v1, the 3 best creatures earn 30% of a Regular sanctuary.
  - Under V3.1, 19%.
  - The REC middle (24%) keeps a Legendary worth 30 Commons without one roll deciding the sanctuary.
- **Coat and size tables** change total income by under 7%. Extremes are rare, so the choice is about how a single lucky creature *feels*, not about the economy. The REC values (Aurora ×5, Titanic ×2.5) make lucky rolls visibly worth showing.
- **Plain Commons are never displayed** after the first week under any table (0% at day 30). They are collectibles and companions, not earners. See the Common surplus in [CREATURE_COLLECTION_AND_TRADING §6](CREATURE_COLLECTION_AND_TRADING.md#6-will-commons-flood-the-market).

## 6. Offline, vault and the endgame sink
| Scenario | Regular d30 ratio | Banked h d180 (Cas / Reg / Ded) | Lost to cap d180 (Cas / Reg / Ded) | Active income lost (Ded) |
|---|---|---|---|---|
| **REC: 8 h offline, offline-only 24 h vault, Mastery sink** | 1.000 | 3.3 / 6.6 / 68.5 | 0% / 0% / 7.5% | 0% |
| Offline 12 h (V3) | 1.054 ± 0.008 | 4.8 / 7.9 / 104.7 | 0.1% / 0% / 15.1% | 0% |
| 8 h + Long Rest pass holder (v1) | 1.110 ± 0.010 | 11.1 / 35.7 / 186.9 | 6.3% / 16.5% / 39.0% | 0% |
| Vault none | 1.000 | 3.3 / 6.6 / 136.0 | 0% | 0% |
| Vault hard 24 h (V3.1) | 1.000 | 3.4 / 6.6 / 24.0 | 0% / 0% / 12.6% | **5.1%** |
| Vault soft (25% above 24 h) | 1.000 | 3.3 / 6.6 / 51.9 | 0% / 0% / 9.4% | 3.9% |
| Vault diminishing | 1.000 | 3.3 / 6.6 / 77.2 | 0% / 0% / 6.5% | 2.7% |
| No endgame sink | 1.000 | 31.9 / 99.4 / 329.4 | 57.6% / 71.2% / 57.1% | 0% |
| No sink, no vault | 1.000 | 193.5 / 504.4 / 828.1 | 0% | 0% |

**Reading:**
1. **The sink controls inflation, not the vault.**
   - Without a sink, a Regular player banks 500 hours of income by day 180.
   - With Journal Mastery (bought only when nothing else is available), Casual and Regular players never reach the cap.
2. **Only the offline-only vault keeps active income at 0% lost.** Hard, soft and diminishing caps all discard some active-play coins (2.7-5.1%) for Dedicated players, which the brief rules out.
3. **The Long Rest pass is pay-for-progress and leaky.** It gives +11% Regular income at day 30 and 1.8× the Regular endgame spending by day 180. Yet a Dedicated holder has 39% of earnings discarded by the cap.
   - Recommendation (B-05): **remove it.** If a paid offline product is wanted, make it cosmetic or convenience only.
4. **Offline 12 h vs 8 h** is a small difference (+5% Regular income). 8 h is recommended to keep the "come back after sleeping" rhythm; it's a taste call for the owner.
5. **The Dedicated sink runs dry:** all 120 Mastery ranks are bought by day 180, and 7.5% of offline income is capped after that. New species and seasonal ranks (live-ops) must refill the sink before then.

## 7. The two complete packages
Each package uses its own coin costs, not rescaled.

| | Regular d30 ratio | Regular banked h d180 | Regular lost to cap | Regular active lost | Dedicated blocked claims |
|---|---|---|---|---|---|
| v1 design docs (tier 1/3/10/35/120, coat ×15, block storage, no vault, no sink) | 3.304 ± 0.060 | 153.8 | 0% | 0% | 1,538 |
| V3.1 (flat 1/2/4/8/15, hard 24 h vault, silent auto-release, no sink) | 0.634 ± 0.008 | 24.0 (capped) | **84.2%** | **13.9%** | 0 |
| **REC** | 1.000 | 6.6 | 0% | 0% | 436 |

- **v1** inflates: coins pile up with nothing to buy, and claims are blocked once storage is full.
- **V3.1** discards most income, including 14% of active play (32% for Dedicated players), and releases creatures silently.
- **REC** fixes both, at the cost of two new systems: the Mastery sink and the storage filter.

## 8. Limits of this model
- All behaviour inputs are ASSUMPTIONS (play-style lengths, upgrade order, placement, manual-release rate). Only the alpha can measure them.
- Trading isn't modelled in the economy. Trades move creatures between players but create none; the 5% coin burn is a small sink not counted here.
- Monetisation isn't modelled: no purchases, no premium currency.
- Server population is fixed by the migration model. Low-population servers give fewer Followers per herd ([MIGRATION_VALIDATION](MIGRATION_VALIDATION.md)).
