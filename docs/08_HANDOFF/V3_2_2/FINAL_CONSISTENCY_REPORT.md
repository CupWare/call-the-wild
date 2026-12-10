# Final consistency report (V3.2.2)

**Status: PROPOSED. Nothing here is approved.** This pass corrects maths, simulation and gameplay inconsistencies before the owner approves Stage 0.5. It adds no new direction and no Luau code.

**What's fresh and what's historical**
- **Fresh (run in V3.2.2):**
  - [rarity.py](../../../tools/sim/v3_2_2/rarity.py): self-tests passed; output in [rarity_output.txt](../../../tools/sim/v3_2_2/rarity_output.txt).
  - [economy.py](../../../tools/sim/v3_2_2/economy.py): unit tests passed, then 14 scenarios × 100 paired runs × 3 styles, same seeds in every scenario. Every per-run self-check passed. Output in [economy_output.txt](../../../tools/sim/v3_2_2/economy_output.txt).
    - Scenarios F and G were re-run after one fix (§6), using the same seeds.
  - `tools/sim/v3_2/migration.py`: re-run to write provenance. Its `migration_output.txt` and `supply_bags.json` came out **byte-identical** to V3.2 (SHA-1 checked), so every V3.2 result that depends on them still stands.
- **Historical (not re-run):** the V3.2 tracking, size, trading and economy outputs, and the V3.2.1 economy output. The V3.2.1 docs carry "Corrected in V3.2.2" pointers.

## 1. Rarity methodology
**Choice: A.** Mint odds are now the exact probability of one defined generation event for *every* creature, typical sizes included. V3.2.1 multiplied Normal-size creatures by 1, so their "odds" were conditional; that is fixed.

- **Mint odds** = P(tier | the actual spawn table) ÷ species in that tier × P(coat) × P(trait, or no trait = 89.67%) × **P(size event)**.
- **Size event:**
  - "Normal class" (15th–85th percentile), with P = **0.70**, if the creature is Normal-sized;
  - otherwise "at least this large" or "at least this small", with P = Φ(−|z|).
- Every factor is an independent server draw, so the product is exact.
- **Attribute rarity index** (renamed from "collectible index"): the same product with the population-weighted species share. It ranks creatures and sets the trade warning. **It's never shown as a chance.**
- Kept separate, all from the stored z: size percentile, one-sided tail, two-sided extremeness, coat odds, trait odds, species probability and source. The directional "Among the largest/smallest X%" text is unchanged, and z stays immutable.

| Creature | Source (actual table) | Mint odds V3.2.2 | V3.2.1 | Attribute index |
|---|---|---|---|---|
| Clovertail 1.02× Standard | Follower | 1 in 7.9 | 1 in 5.6 | 1 in 9.6 |
| Clovertail 1.942× Gilded Thrifty (ART-24b) | Follower | 1 in 128.4M | 1 in 128.4M (unchanged: not Normal) | 1 in 155.5M |
| Grovehorn 1.0× | Grand, 5 pledgers | 1 in 13.7 | 1 in 9.6 | 1 in 412 |
| Grovehorn 1.0× | Grand, 1 pledger (low-population table) | 1 in 41.0 | 1 in 28.7 | 1 in 412 |
| Grovehorn 1.0× | Normal herd, 4 pledgers | 1 in 81.9 | 1 in 57.4 | 1 in 412 |

## 2. Actual source provenance
- `migration.py` now writes `supply_bags_prov.json` alongside the unchanged bags. It records no extra random draws, and the code asserts the tiers match the bags session for session.
- **Every reward records:**
  - herd id (`seed:herd`);
  - Grand or normal;
  - its actual source: `follower`, `straggler`, `leftover` (a pledger who lost the draw), `leader_normal` or `leader_grand`.
- **Every Leader herd also records:** pledgers at the draw, the low-population factor and **the exact tier table used**. That's 38,684 Leader herds in total.
- The economy passes that table straight into `rarity.mint()`. The V3.2.1 Bayes guess (`leader_src`) is gone.
- **Why it mattered:** 24% of Grand draws and 39% of normal draws used the *reduced* low-population table. The V3.2.1 guess always assumed the full table, so it overstated rarity for those creatures.

## 3. Complete mint record
Every simulated creature carries this record. It's frozen as a read-only map and checksummed with SHA-256 over all fields. At every report day of every run, the check confirms the checksum and that species, z, coat and trait match the live creature.

**Proposed persistent schema** (one entry per creature, immutable after minting):

| Field | Type | Example | Notes |
|---|---|---|---|
| `gen_version` | string | `v3.2.2-proposed` | Rules version used to mint |
| `species` | string id | `grovehorn` | |
| `z` | float64 | `0.0412` | Raw size roll; size, class and percentile derive from it |
| `coat`, `trait` | enum, enum or null | `Gilded`, `Thrifty` | |
| `source` | enum | `leader_grand` | follower / straggler / leftover / leader_normal / leader_grand / tracking / tracking_matched / welcome |
| `spawn_table` | map tier→p | `{"Epic":.96,"Legendary":.04}` | The exact table used, after any low-population adjustment |
| `herd_id`, `grand` | string, bool | `server42:1187`, `true` | Herd sources only |
| `pledgers_at_draw`, `lowpop_f` | int, float | `1`, `0.333` | Leaders only (the record refuses to mint a Leader without them) |
| `first_owner`, `claim_time`, `server_id` | user id, unix time, string | | Server provenance |
| `mint_odds` | float or null | `0.0244` | null for the Welcome Stray (a gift) |
| `attribute_index` | float (log10) | `2.61` | Ranking only |
| `checksum` | hex | | Detects any later edit |

Growth, location, lock state, team slot and trade history live **beside** the mint record, never inside it. In Roblox, the server writes the record once at claim and no remote can edit it (A-06; built in Stage 1, not Stage 0.5).

## 4. Companion team (corrected)
- **Design as modelled:** 3 creatures (1 lead + 2 pack), **picked only from creatures already on display**. They keep their spots, earn and grow as normal, and add no capacity.
- **Stability:** the team is pinned to its spots and changes only at the player's once-a-day review (ASSUMPTION). An acquisition can never change it; the code asserts this on every acquisition, including one test that feeds a team 60 rare, high-earning arrivals.
- **Four strategies on the recommended package (20% offline), Regular player, day 30:**

| Team strategy | Income vs no team (d30 / d180, all styles) | Team changes per day | Team's share of display income | Distinct verbs |
|---|---|---|---|---|
| Rarity-focused | 0.999–1.000 / 1.000 | 0.30 | 12.6% | 2 |
| Ability-focused (3 verbs, extreme sizes) | 1.000 / 1.000 | 0.37 | 10.3% | 3 |
| Income-focused | 1.000 / 1.000 | 0.23 | 24.7% | 1 |
| Favourites (hidden preference) | 1.000 / 1.000 | 0.33 | 10.8% | 2 |

**Result:** a team drawn from the display costs **no income** under any strategy (V3.2.1's 2-3% came from forcing non-earners onto display).

**Tests**, run as unit tests and as per-run assertions:
1. No extra spots: displayed ≤ capacity.
2. No double earning: the rate is recomputed from scratch and must match.
3. No income lost by being on the team: the rate with the team equals the rate with the same display and no team, and zones are dealt in score order, so a team slot never moves a creature.
4. Acquisitions never change the team.
5. All 3 members are owned.
6. No creature fills two slots.

## 5. Donation safety
- **One guarded entry point:** `give(creature, via)`. It refuses a creature that is:
  - the species' best (the incoming creature counts);
  - displayed, or on the team;
  - Rare or above;
  - outside Small–Large;
  - coated or traited;
  - notable (attribute index ≥ 4, rarer than 1 in 10,000);
  - locked by the player.
- **Consent is two separate states:**
  - `via="manual"` needs the player's confirmation;
  - `via="filter"` needs **both** filter ON and "send filter matches to Research" ON.
- **Unit tests** try every protected case on **both** entry paths and assert refusal. They also check: no donation without confirmation, no filter donation without both opt-ins, and that an incoming species-best is protected on the filter path (the V3.2.1 bug).
- **In 4,200 simulated runs** the guard refused 0 donations, because callers pre-filter. Notable creatures lost: 0, including the maximum over all runs.

## 6. Archive and filter
**The filter is now explicit and OFF by default.** V3.2.1 had silently simulated it ON.

Regular player, day 180 (medians; growth ×3, 30% offline):

| Scenario | Storage decisions (forced prompts) | Blocked claims | Filter-released | Donated (manual / filter) | Research ranks d180 |
|---|---|---|---|---|---|
| A. No filter, no Research, no archive | **2,226** | 443 | 0 | 0 | 0 |
| B. Filter ON, no Research | 474 | 93 | 1,755 | 0 | 0 |
| C. Research ON (confirmed at the desk), filter OFF | 1,530 | 306 | 0 | 680 / 0 | 34 |
| D. Research ON + filter feeding Research | 474 | 96 | 569 | 722 / 466 | 58 |
| E. As D, Research turned OFF on day 60 | 474 | 96 | 1,238 | 520 / 0 | 26 (frozen) |
| F. Archive 5,000, filter OFF | **0** | 0 | 0 | 0 | 0 |
| G. Archive stress (cap 500), filter OFF | 1,726 when the archive is full | 348 | 0 | 0 | 0 |
| **Package:** archive 5,000 + Research + filter (both opt-ins ON) | **0** | 0 | 570 | 718 / 464 | 58 |

**Reading:**
- **The archive is what removes forced decisions.** Research alone halves them at best.
- **Dedicated players do hit the 5,000 cap** when the filter is off (scenario F: 2,353 storage decisions by day 180; the cap is reached around day 125, estimated from the overflow rate). With the package (filter + Research) their archive is 2,327 at day 180, so the cap arrives around day 380.
  - V3.2.1's line "not reached in the first year" is therefore true **only with the filter on**. With the filter off it is wrong.
- **When the archive is full,** the player gets a deliberate storage decision: release a creature they pick, or skip this claim. Nothing is deleted silently.
  - Locked, team and notable creatures can't be picked.
  - The released creature may come from the archive; the next-least-kept stored creature then moves into it.
  - **Bug found and fixed in this pass:** that last step was missing, so the active inventory overflowed in scenario G. A new per-run assertion (active ≤ capacity + storage) now guards it; F and G were re-run.
- **Unlimited archive:** V3.2.1's unlimited archive was a modelling simplification. **The proposal is a 5,000 cap.**
- **Filter coins:** at 30% offline, filter releases add up to ~5% income over "no filter" (release rewards, and claims no longer blocked).

## 7. Offline income: 10 / 20 / 30%
All three rates use 8 h per UTC day, counted on the login's day. Medians:

| Rate | Offline share of coins, Casual / Regular / Dedicated | Earned by d180 vs 30% (Cas / Reg / Ded) | Income/s d30, Casual | Income/s d180 (all) | Sinks spent by d180, Casual |
|---|---|---|---|---|---|
| 30% | **88% / 70% / 44%** | 1.00 | 628 | 2.8k / 3.8k / 5.5k | 1.89B |
| **20%** | 83% / 61% / 35% | 0.69 / 0.76 / 0.85 | 584 | same | 1.03B |
| 10% | 70% / 44% / 21% | 0.36 / 0.52 / 0.70 | 500 (−20%) | same | 0.15B |

Day-30 coins, Regular player:

| Rate | Active | Offline | Total |
|---|---|---|---|
| 30% | 71.7M | 168.5M | 240.5M |
| 20% | 67.7M | 105.5M | 173.5M |
| 10% | 61.8M | 48.5M | 110.4M |

**Reading:**
- **Upgrades aren't coin-limited.** Every style buys every upgrade by day 180 at every rate (~860M), and day-180 income is identical across rates, because zone openings are gated by day.
- **The offline rate moves only two things:** early income for Casual players, and how much reaches the endgame sinks.
- **At 30%,** a Casual player's coins are 88% offline, so playing barely matters to their economy.
- **At 10%,** Casual income at day 30 is 20% lower and their sinks almost stop.
- **An hour of play is worth 1 ÷ rate hours offline:** 3.3 h at 30%, **5 h at 20%**, 10 h at 10%.

**Recommendation: 20%** (owner decision A-14). Offline is still the majority of a Casual player's coins, so the idle fantasy holds, but active play is worth 5× per hour, and the Regular player's offline share falls from 70% to 61%. Confirm it with alpha data; it's one config value.

**UTC midnight** (unit test):

| Event | Gap | Paid |
|---|---|---|
| Out 16:00, in 23:59 | 7.98 h | 7.98 h (day 1) |
| Out 00:00, in 08:00 | 8 h | 8 h (day 2) |
| Out 08:30, in 23:00 | 14.5 h | **0** (day 2 already used) |
| Out 23:10, in 23:50 | 0.7 h | 0 |

So a player can collect 16 h in one stretch across midnight, but never more than 8 h per UTC day on average. A 60-day random-login test asserts this.

## 8. Corrected economic outputs
[economy_output.txt](../../../tools/sim/v3_2_2/economy_output.txt) now reports, per style and per scenario:
- **Coins:** balance, total earned (active, offline and release rewards, asserted to add up), spent on upgrades, spent on endgame sinks, active coins, offline coins.
- **Creatures:** active and archived counts, donations (manual and filter), filter releases, manual releases, storage and archive-full decisions, blocked claims, notable creatures lost.
- **Rates:** income rate at day 30 and 180.
- **Paired ratios** with 95% CIs from the same seeds. The recommended package (P20) has 100 paired runs per style.

**Recommended package (P20), day 180:**

| Style | Earned | Spent upgrades / sinks | Balance | Active / archived | Forced decisions |
|---|---|---|---|---|---|
| Casual | 1.91B | 0.86B / 1.03B | 21.9M | 404 / 0 | 0 |
| Regular | 4.02B | 0.86B / 3.11B | 55.9M | 494 / 472 | 0 |
| Dedicated | 10.44B | 0.86B / 9.53B | 147M | 494 / 2,327 | 0 |

## 9. Remaining blockers
| Blocker | Owner of the fix | Blocks |
|---|---|---|
| A-01…A-05 unanswered | Owner | Stage 0.5 |
| Team review cadence, lock rate (3%), Research adoption, release-at-prompt rate (80%): all ASSUMPTIONS | Measured in Stage 0.5 and Stage 1 | Final tuning only |
| Archive data size (~150 B per record ASSUMPTION; 5,000 records ≈ 0.75 MB): **VERIFY** against the current Roblox DataStore per-key limit; plan a separate archive key | Engineer, Stage 1 | Stage 1 persistence |
| Offline rate 20% is a recommendation, not data | Alpha | Stage 2 |
| Retention can't be simulated; the D1/D7 claims wait for a live test | — | Production go |

## 10. Stage 0.5 implementation checklist
Starts only after A-01…A-05 are approved. 14 person-days, as in [PROTOTYPE_SCOPE_REVIEW](../V3_2_1/PROTOTYPE_SCOPE_REVIEW.md).

**The experiment tests six things players should love:**

| Moment | What players do in the greybox | Signal |
|---|---|---|
| The herd arriving | A Follower herd crosses the area every 3 min | Players stop and watch |
| Competing to claim | Hold-to-claim (3 s) on individual creatures | Contested claims; players say "mine!" |
| Unusual sizes | A server roll with a visible scale, plus the "Among the largest X%" card | Players compare and show off |
| Taking a favourite exploring | Pick 1 companion from your 4 display spots; it follows you | Who players pick, and why |
| Using an ability | Shove (Large+ only) moves a log to reach a hidden spot | Players seek out large creatures |
| Showing the collection | Visit another player's 4-spot sanctuary; compare cards | Visits, and size talk |

**Build list:**
1. Greybox area, 3 species recoloured on 1 rig, 4 sanctuary spots, 1 hidden spot behind a log.
2. Server size roll: store z and the mint record (species, z, source, first owner, claim time, server id; the frozen fields from §3 are enough).
3. Follower herd on a 3 min cycle, using the server-side tier table and the 3 s hold-to-claim.
4. Inspection card: size text from z, size class, "1 in N" mint odds with the source named, plus the compare view.
5. Sanctuary: 4 spots with a live income counter. No offline income, no storage beyond 20, no Research: out of scope for 0.5.
6. One companion from the display (follows the player, keeps its spot) with Shove for Large+.
7. Visit another player's sanctuary (same server).
8. Telemetry: claims, contested claims, card opens, companion picks, Shove uses, visits.
9. Test script and consent for 12 testers, 2 sessions; a usability pass, then a separate stated-preference survey.
10. Go/change/stop report against the signals above, then the Stage 1 approval request.

**Not in 0.5:** Leaders, pledges, Tracking, trading, offline income, donation, archive, monetisation.
