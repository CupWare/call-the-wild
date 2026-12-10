# Balance configuration V3.2 (canonical table)

**Status: PROPOSED. No balance value in this repository is owner-approved.**
- The owner-approved decisions (D-001…D-007, D-025) set **no numbers**. They fix the principles:
  - collectibles;
  - permanent server-rolled size;
  - shared migration;
  - original IP;
  - no combat, survival, crafting or workers;
  - Roblox/Luau;
  - docs as the source of truth;
  - low-poly art.
- The "baseline" values in the original design docs (D-008…D-021) are **PROPOSED**, not approved.
- This table makes one canonical **recommendation** per value. It becomes canonical game data only when the owner approves it (decision [B-01](PRODUCTION_APPROVAL_PLAN.md#6-owner-decisions-for-v32)).

**Single source in code:** [tools/sim/v3_2/balance_config.py](../../../tools/sim/v3_2/balance_config.py).
- Every V3.2 simulation imports it.
- A simulation that tests something else must use `scenario(name, **changes)`, and the scenario name is printed in its output.
- The table below is **generated** from that file (`python tools/sim/v3_2/balance_config.py`), so the doc and the code can't drift.
- Behaviour values (arrival rate, pledge choice, Tracking use, placement habits) are **not** balance values. They are labelled ASSUMPTION in each simulation and varied in its sensitivity tables.

## 1. How each value was chosen
| Area | Recommendation | Evidence | Owner approval |
|---|---|---|---|
| Tier income | **1 / 2 / 5 / 12 / 30**, between v1 (1/3/10/35/120) and V3.1 (1/2/4/8/15) | Simulated all three with costs rescaled to the same pacing. The table mostly changes **concentration**: the top 3 creatures earn 30% of a Regular sanctuary under v1, 24% under V3.2 and 19% under V3.1. Plain Commons are not displayed at day 30 under any of them. The middle table keeps a Legendary worth 30 Commons (a reason to chase) without one creature dominating ([economy §5](ECONOMY_SIMULATION_V3_2.md#5-tier-coat-and-size-income-compared)) | Required |
| Coat income | **1 / 1.5 / 2.5 / 5** | v1 ×15 Aurora makes one Aurora Common out-earn three Rares, but Auroras are 1 in 4,000, so the economy-wide effect is small (+6.6% Regular income vs REC). V3.1 ×2 makes coats almost cosmetic. The middle keeps coats visible in income without one lucky roll deciding a sanctuary | Required |
| Size income | **1 / 1.1 / 1.35 / 1.75 / 2.5** | v1 (max 5×) vs V3.1 (max 2×) changes income by under 2% each way, because extremes are rare. The choice is about desirability: 2.5× makes a Titanic visibly worth displaying while tier and coat still lead ([SIZE_RARITY_FINAL §4](SIZE_RARITY_FINAL.md#4-size-income-how-much-should-size-pay)) | Required |
| σ | **One σ 0.20** for launch species | [SIZE_RARITY_FINAL §2](SIZE_RARITY_FINAL.md#2-one-σ-vs-species-variance) | Required |
| Growth | v1 tier durations, only while displayed | Fixes the V3.1 bug (flat clocks, ageing for the whole day) | No (from the design docs) |
| Habitat match | +25% (v1) | V3.1 ignored habitats; now modelled | Required |
| Spots and habitat | V3 package: spots to 24 + 5 zones × 4 = 44; habitat 20 levels at +10% | Pacing compared in [economy §2](ECONOMY_SIMULATION_V3_2.md). The 44 spots (352 displayed creatures per server) **needs a performance test** | Required (F-05) |
| Storage | **Hard block stays.** Add an **opt-in auto-release filter** (plain-coat, no-trait Small/Normal/Large Commons and Uncommons only) and **coin storage upgrades** (+50 × 6) | Blocked claims by day 180 (Regular): block only 507, filter 143, upgrades 448, both together **84**. Nothing valuable is ever released without the player's own setting | Required |
| Offline | **30% for 8 h**; **remove the Long Rest pass** | 12 h adds only ~5% Regular income; 8 h keeps the come-back-after-sleep rhythm (taste call). The Long Rest pass is pay-for-progress (+11% Regular income at day 30) and leaky: a Dedicated holder has 39% of earnings discarded by the cap | Required |
| Vault | **Offline-only cap at 24 h** of income; active play is **never** discarded | With the endgame sink, Casual and Regular players never reach the cap (Regular banks ~7 h); without a sink, Regular savings reach ~500 h. **The sink, not the vault, prevents inflation.** Hard/soft/diminishing caps all discard 3-5% of Dedicated active income; offline-only discards none | Required |
| Endgame sink | **Journal Mastery**: 12 species × 10 ranks, 20M × 1.35^r coins, bought only when no spot, habitat or zone upgrade is available | The first version (5 ranks from 5M, always available) starved normal progression (Regular: 24 spots / habitat 11 at day 30, against 28 / 17 now) | Required |
| Tracking | 720 s recharge, 1 banked, 1 daily free that does not stack, account-level state | [TRACKING_STATE_MODEL](TRACKING_STATE_MODEL.md) | Required |
| Leader low population | Scale by pledgers at the draw, full at 3 | [MIGRATION_VALIDATION §2](MIGRATION_VALIDATION.md#2-leader-low-population-adjustment) | Required |
| Trading | v1 rules; the rarity score uses exact size rarity | [CREATURE_COLLECTION_AND_TRADING](CREATURE_COLLECTION_AND_TRADING.md) | Required |

## 2. Still unresolved (not hidden)
1. **Spot total (44) and its performance cost:** needs a device test before approval.
2. **Pledge consolation:** losing pledgers get a leftover. This makes pledging popular (53-67%) and Leftover Commons the largest source of herd rewards. Options are in [MIGRATION_VALIDATION §3](MIGRATION_VALIDATION.md#3-pledge-as-a-player-choice).
3. **Legendary frequency:** 1 in 252 owned creatures, so most Regular players own one within a month (a hook, but low trade value).
4. **Late Dedicated sink exhaustion:** Dedicated players buy all 120 Mastery ranks by day 180, after which 7.5% of their offline income is capped. Live-ops must add ranks before then.
5. **Showcase vs income:** showing your rarest creatures cuts income to 45%. Proposed fix: Showcase pedestals outside the earning spots (not yet simulated).
6. **Behaviour assumptions:** placement habits, Tracking use, the pledge model, the style mix and DAU levels are all unmeasured until the alpha.
7. ~~Trait odds text~~ **Corrected in V3.2.1:** the odds sum to **10.33%** (1/30 + 1/40 + 1/40 + 1/50), so PERKS "~10%" was right and the 7.83% stated here was wrong ([SIZE_RARITY_CORRECTIONS](../V3_2_1/SIZE_RARITY_CORRECTIONS.md#1-errors-corrected)).

## 3. Full table (generated)
Columns:
- **Baseline:** original design docs, PROPOSED.
- **Review proposals:** v2/V3/V3.1.
- **Conflict:** where the repo disagrees with itself.
- **V3.2 recommended.**
- **Owner approval:** whether it's required.

| Parameter | Baseline (design docs, PROPOSED) | Review proposals | Conflict | **V3.2 recommended** | Owner approval |
|---|---|---|---|---|---|
| follower_tiers | Common 0.62; Uncommon 0.3; Rare 0.08 | same in v2/V3/V3.1 | - | **Common 0.62; Uncommon 0.3; Rare 0.08** | required |
| leader_tiers_normal | Rare 0.78; Epic 0.2; Legendary 0.02 | same | - | **Rare 0.78; Epic 0.2; Legendary 0.02** | required |
| leader_tiers_grand | Epic 0.88; Legendary 0.12 | same | - | **Epic 0.88; Legendary 0.12** | required |
| leader_lowpop | none | V3: Epic/Legendary x players/6 below 6 players; for Grand both scale, so the renormalised Epic:Legendary ratio is unchanged (no effect: bug) | V3 rule is a no-op for Grand herds | **full_at_pledgers 3** (Scale Epic+Legendary (normal) and Legendary (Grand) by min(1, pledgers/3); the removed share goes to the next tier down. Caps one pledger's expected Legendary per Grand at 0.12/3 = 0.04 (stops 1-2 player servers farming Leaders)) | required |
| trail_tiers | none (Tracking is new in V3) | Common 0.7; Uncommon 0.25; Rare 0.05 | - | **Common 0.7; Uncommon 0.25; Rare 0.05** | required |
| trail_tiers_matched | none | Common 0.55; Uncommon 0.35; Rare 0.1 | - | **Common 0.55; Uncommon 0.35; Rare 0.1** | required |
| base_income | Common 1; Uncommon 3; Rare 10; Epic 35; Legendary 120 | V3/V3.1 Common 1; Uncommon 2; Rare 4; Epic 8; Legendary 15 | CREATURE_SYSTEM 1/3/10/35/120 vs V3.1 sims 1/2/4/8/15 | **Common 1; Uncommon 2; Rare 5; Epic 12; Legendary 30** (Middle table: keeps a Legendary worth chasing (30x) without making Commons worthless) | required |
| sigma_mode | variance per species Low .15 / Standard .20 / High .25 | v2/V3.1: one sigma .20 for all launch species | CREATURE_SYSTEM assigns High to Commons, Low to Epic/Legendary; V3.1 sims used .20 for all | **single** (See SIZE_RARITY_FINAL: one rule players can learn; 2.85x stays 1 in 12.2M for every species) | required |
| sigma_values | Low 0.15; Standard 0.2; High 0.25 | same | - | **Low 0.15; Standard 0.2; High 0.25** (Kept for future event species only) | no (derived/technical) |
| size_clamp | 0.25 / 4 | same | - | **0.25 / 4** | no (derived/technical) |
| class_percentiles | 0.0001 / 0.001 / 0.01 / 0.15 / 0.85 / 0.99 / 0.999 / 0.9999 | same | - | **0.0001 / 0.001 / 0.01 / 0.15 / 0.85 / 0.99 / 0.999 / 0.9999** | no (derived/technical) |
| size_income | 5 / 2.5 / 1.5 / 1.1 / 1 / 1.1 / 1.5 / 2.5 / 5 | V3/V3.1 2 / 1.6 / 1.3 / 1.05 / 1 / 1.05 / 1.3 / 1.6 / 2 | SIZE_RANDOMIZATION up to 5x vs V3.1 up to 2x | **2.5 / 1.75 / 1.35 / 1.1 / 1 / 1.1 / 1.35 / 1.75 / 2.5** | required |
| coat_probs | Standard 0.9722; Dusk 0.025; Gilded 0.0025; Aurora 0.00025 | same | - | **Standard 0.9722; Dusk 0.025; Gilded 0.0025; Aurora 0.00025** | required |
| coat_income | Standard 1; Dusk 2; Gilded 5; Aurora 15 | V2/V3.1 Standard 1; Dusk 1.3; Gilded 1.6; Aurora 2 | PERKS 1/2/5/15 vs V3.1 sims 1/1.3/1.6/2 | **Standard 1; Dusk 1.5; Gilded 2.5; Aurora 5** | required |
| traits | Thrifty 0.03333 / x1.3 own; Herdmate 0.025 / +4% zone, max +20%; Night Glow 0.025 / x1.6 at night (~40%); Keen Caller 0.02 / Call -0.5 s | V3.1 sims: 10% of creatures x1.2 (simplification) | V3.1 sims used a flat 10% x1.2. (V3.2 wrongly said the PERKS odds sum to 7.83%; they sum to 10.33%, matching PERKS '~10%'. Corrected in V3.2.1) | **Thrifty 0.03333 / 1.3; Herdmate 0.025 / 0.04; Night Glow 0.025 / 1.24; Keen Caller 0.02 / 1** (Night Glow as its day-average 1 + 0.6 x 0.4 = 1.24; total trait chance 10.33%) | required |
| growth_hours | Common 0.25 / 4; Uncommon 0.3333 / 6; Rare 0.5 / 10; Epic 1 / 18; Legendary 2 / 24 | V3.1 sims: 0.5 h / 10 h for every tier, aged for the whole day (bug) | - | **Common 0.25 / 4; Uncommon 0.3333 / 6; Rare 0.5 / 10; Epic 1 / 18; Legendary 2 / 24** ((Young->Adult, Adult->Elder) hours while DISPLAYED, online and offline) | no (derived/technical) |
| stage_income | Young 0.5; Adult 1; Elder 1.25 | same | - | **Young 0.5; Adult 1; Elder 1.25** | no (derived/technical) |
| habitat_match | 1.25 | V3.1 sims: omitted | V3.1 economy ignored habitats | **1.25** | required |
| habitat_levels | max 25; per_level 0.12; cost 6000*1.9**(L-1) | V3 max 20; per_level 0.1; cost 2250*L**3.6 | - | **max 20; per_level 0.1; cost 2250*L**3.6** | required |
| spots | start 6; max 30; pass 6; cost 2000*1.75**(n-7); zones 0; zone_spots 0 | V3 start 6; max 24; cost 750*(n-6)**3; zones 5; zone_spots 4 | DATA_MODEL 6..30(+6) vs V3 44 total; 352 displayed per server needs a perf test | **start 6; max 24; cost 750*(n-6)**3; zones 5; zone_spots 4** | required |
| zone_layout | 3 habitat zones, 2 spots each at start | V3 extra zones add 4 spots | - | **spots dealt round-robin Meadow, Wetland, Pine Ridge; each extra zone adds 4 more the same way** | no (derived/technical) |
| zone_open_days | n/a | 30 / 60 / 90 / 120 / 150 | - | **30 / 60 / 90 / 120 / 150** | required |
| zone_price_hours | n/a | 8 | - | **8** (Each zone costs ~8 h of median Regular income on its opening day) | required |
| storage | free 150; pass 350; full blocks claiming, prompt to release | V3.1 sims auto-released the lowest earner (conflict) | V3.1 economy silently released creatures; the design blocks claiming | **free 150; full blocks claiming; filter tiers Common / Uncommon; classes Small / Normal / Large; coat Standard; trait None; upgrade slots 50; max 6; cost 25000*4**n** | required |
| release_reward_s | 90 s of the creature's own income before sanctuary multipliers | V3.1 sims: 90 s of tier base income only | - | **90** | no (derived/technical) |
| offline | rate 0.3; hours 8; long_rest rate 0.5; hours 16 | V3 rate 0.3; hours 12; long_rest None | SANCTUARY 8 h + Long Rest vs V3 12 h for all | **rate 0.3; hours 8; long_rest None** (Keep 8 h; remove the Long Rest pass: it is pay-for-progress (+11% Regular income at day 30) and leaky (a Dedicated holder has 39% of earnings discarded by the cap)) | required |
| vault | none | V3/V3.1 24 h hard cap on all income | V3.1 discarded active-play income above 24 h | **mode offline_only; hours 24** (Only offline income stops at 24 h of banked income; active play is never discarded. Plus endgame sinks) | required |
| endgame_sinks | decor catalog 500-5M (pure cosmetic) | V3.1 open issue F-08 | - | **journal_mastery species 12; ranks 10; cost 2e7*1.35**r; only_when_maxed True** (Endgame only: bought when no spot/habitat/zone upgrade is available. Ranks unlock Journal pages, habitat decor and signature VFX (progression, not income). Every rank costs less than ~24 h of late income so the offline cap never blocks it. First run (5 ranks from 5M, always available) starved normal progression and ran dry by day 180) | required |
| cycle_s | 300 | V3 360 | - | **360** | required |
| grand_every | every 8th migration (~40 min) | V3 slot % 5 == 0 (:00 and :30) | - | **5** | required |
| windows | v1: herd 0-105 s, Calling Circle 90-110 s, draw at 110 | V3.1: visibility -30..178, pledge -30..20, claim start 20..158, claims close 161, Leader draw 178, Straggler needs 60 s present | - | **visible -30 / 178; pledge -30 / 20; claim_start 20 / 158; claim_end 161; draw 178; hold_s 3; straggler_min_s 60** (Seeing the preview gives no eligibility) | required |
| followers_per_herd | clamp(players + 2, 6, 10) | v2/V3 10 | - | **10** | required |
| bond | start 1; step 0.25; max 3 | V3 Pledge replaces Trust; Bond unchanged | - | **start 1; step 0.25; max 3** | required |
| tracking | none | V3: 1 charge per 12 min, 1 banked, +1 free per day | V3.1 sim granted 1 banked + 1 free on EVERY session (bug) | **recharge_s 720; max_banked 1; daily_free 1; free_stacks False** | required |
| trail | none | 3 clues + den, 3 s Call | - | **clues 3; abandon_timeout_s 600; duration_s 90** | no (derived/technical) |
| trading | scope same server; max_items 9; coins True; coin_burn 0.05; rank 5; playtime_h 1; account_age_d 7; lopsided_warning summed rarity < 1/3 | unchanged in reviews | - | **scope same server; max_items 9; coins True; coin_burn 0.05; rank 5; playtime_h 1; account_age_d 7; lopsided_warning summed log-rarity < 1/3 (exact size rarity)** (Rarity score now uses exact size rarity (SIZE_RARITY_FINAL)) | required |
