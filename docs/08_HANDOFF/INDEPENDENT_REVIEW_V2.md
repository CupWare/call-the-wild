# Independent review v2: findings register

_Second-pass design review, 2026-12-10, by Claude, from the owner's "Independent design review and V2 revision" brief._

**Status: PROPOSED.** Nothing here changes an approved decision or an existing design doc. Each fix is a proposal for [OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md). No game code was written.

## What was reviewed
- Rules and state: AGENTS.md, CLAUDE.md, CURRENT_STATE.md, the [decision log](../00_FOUNDATION/DECISION_LOG.md) (D-001..D-007 and D-025 APPROVED; D-008..D-021 PROPOSED; D-022..D-024 REJECTED), and the GDD.
- Design docs: every doc in `docs/02_GAME_DESIGN`, `docs/05_BUSINESS` and `docs/03_TECHNICAL`. The map doc and SVG, and the art docs plus all 29 concept images.
- Simulations: re-ran [economy_sim.py](../../tools/sim/economy_sim.py) and checked [size_sim.py](../../tools/sim/size_sim.py) against its output file.
- New analysis scripts (the v1 scripts are untouched):
  - [size_review_v2.py](../../tools/sim/size_review_v2.py), output in [its output file](../../tools/sim/size_review_v2_output.txt).
  - [economy_review_v2.py](../../tools/sim/economy_review_v2.py), output in [its output file](../../tools/sim/economy_review_v2_output.txt).
  - Both pass their self-checks.
- Market: new dated sources S39-S45 in [SOURCES](../07_REFERENCES/SOURCES.md), all accessed 2026-12-10.

## Companion documents
| Doc | Covers |
|---|---|
| [GAME_DIRECTION_COMPARISON](GAME_DIRECTION_COMPARISON.md) | Directions A/B/C, the matrix and the recommendation |
| [GAMEPLAY_V2_PROPOSAL](GAMEPLAY_V2_PROPOSAL.md) | Improved loop, 15-min session, migration v2, Tracking, size and rarity presentation, map, art |
| [ECONOMY_REVIEW_V2](ECONOMY_REVIEW_V2.md) | Size math review and economy simulations for 1-180 days |
| [MONETIZATION_V2](MONETIZATION_V2.md) | Every item re-evaluated, three categories, policy check, revenue scenarios |
| [TECHNICAL_CONSISTENCY_AUDIT](TECHNICAL_CONSISTENCY_AUDIT.md) | Numbers that disagree between docs; data model and integrity |
| [OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md) | Questions for the owner, docs to update after approval, first 10 tasks |

## Severity scale
- **Critical:** breaks a promise to players or an approved requirement.
- **High:** wrong math or a real exploit, fairness or commercial risk.
- **Medium:** weakens the design.
- **Low:** clarity or bookkeeping.

## Findings
| ID | Sev. | Area | Finding | Affected files | Proposed resolution |
|---|---|---|---|---|---|
| R-01 | Critical | Migration | The "everyone gets a Follower" promise can break. The Follower count `clamp(players+2, 6, 10)` is fixed when the herd is created, so players who join after that can outnumber the Followers. Example: 4 players means 6 Followers; if 8 players are present at herd time, 2 get nothing. Contested picks also mean a slow player can arrive to find nothing left. | MIGRATION_EVENTS §2, D-012, GDD §Migration | Fixed 10 Followers (server cap 8 + 2), plus a **Straggler guarantee**: an eligible player who claimed nothing gets an unclaimed Follower at herd exit. With 10 ≥ 8 + 2 there is always one left. See [GAMEPLAY_V2 §3](GAMEPLAY_V2_PROPOSAL.md#3-migration-v2-exact-rules). |
| R-02 | High | Migration fairness | In a contested claim the first to finish wins. The server starts the clock when it receives `CallStart`, so the player with lower ping wins ties: typically mobile and far-region players lose. | MIGRATION_EVENTS §2/§6, SERVER_CLIENT_ARCHITECTURE | 1.0 s **contest window**. Anyone who starts calling the same Follower within 1.0 s of the first caller joins a contest that is resolved at random. After that window the Follower is locked to the caller, and the lock is shown to everyone. |
| R-03 | Medium | Migration fairness | The herd walks at 12 studs/s and players at 16, so a player behind the herd closes in at only 4 studs/s. Plots on the far side of the ring reach the herd later. | MIGRATION_EVENTS §1, MAP §4 | Keep 12 studs/s and add **4 grazing stops** of 9 s each at the N/E/S/W spokes. Claims are allowed at any time. Every plot gate is within about 9 s of a stop. |
| R-04 | Medium | Leader | The Calling Circle is a waiting lottery: hold 5 s, then wait. Players make no decision. | MIGRATION_EVENTS §3 | **Trust**: time spent escorting the Leader during the herd walk (server-measured, capped) raises your draw weight. That competes with claiming the best Follower first, which creates a real choice. Robux never affects it. |
| R-05 | High | Size math | "≥ 2.0× or ≤ 0.5× = 1 in 3,782" is **one tail**. Either tail is **1 in 1,891**. The 2.85× anchor (1 in 12,227,473, one tail) is correct and stays. | SIZE_RANDOMIZATION §3 | Correct the table to show one-tail and both-tail columns. |
| R-06 | High | Size storage | Percentile is stored to 6 decimals, so everything rarer than about 1 in 2,000,000 is stored as 1.000000. A 2.85× and a 3.0× would both show "top 0.0000%", which wipes out the number for the rarest finds. | SIZE_RANDOMIZATION §3/§6, CREATURE_SYSTEM §1, DATA_MODEL | Store the raw roll `z` (float, 5 decimals) and compute "1 in N" from `z`. Keep the class. |
| R-07 | High | Size design | The species variance is assigned backwards. Epic and Legendary species are Low variance (σ 0.15), so a ≥ 2.0× Grovehorn appears about **0.2 times a month even at 100k DAU**. Commons are High variance, so 2.85× Clovertails appear about **876 a year** at 100k DAU. The promise that "2.85× is exceptional" only holds for Standard species. | CREATURE_SYSTEM §3, SIZE_RANDOMIZATION §3 | One σ = 0.20 for every launch species: one rule players can learn, and the anchor holds everywhere. Keep the variance field for deliberately marketed event species, never for Epic or Legendary. |
| R-08 | Medium | Size excitement | At σ 0.20 a 15-minute session shows a Huge+ creature only 28% of the time, and a ≥ 2.0× creature 0.9% of the time. A fat-tailed mixture **cannot** fix this without breaking the 2.85× anchor (simulated). | SIZE_RANDOMIZATION §2 | Keep the log-normal. Raise excitement through presentation (size callouts, "biggest in herd" crown, scale-aware footsteps and shadows) and through uses for extremes (Pocket Pal, records). |
| R-09 | Medium | Rarity display | The "1 in N" score multiplies tier, class, coat and trait odds. It uses a factor of 1 for Normal, Standard and no trait; it uses tier odds rather than species odds; and it ignores which source generated the creature. So it is not a real spawn probability. Trades also **sum** these scores, which is meaningless: the sum is dominated by the single largest number. | CREATURE_SYSTEM §5, TRADING_SYSTEM, ECONOMY §8 | "1 in N spawns" = P(species from the actual source mix) × P(size this extreme or more) × P(coat) × P(trait), from the generator's real tables. Trade warnings use market medians from the trade log, with rarity bands as the fallback. |
| R-10 | High | Economy | Balances reach 0.35-5.4 B coins by day 90 and 2-18 B by day 180, which is **17-245 hours of income** sitting in the bank. The next habitat level costs far more than any player could save (level 25 costs about 29 B). Goals feel unreachable and coin prices in trades inflate. | ECONOMY §5, economy_sim.py | v2 economy: flatter income multipliers, habitat cap 20 at +10% per level, polynomial costs, and renewable sinks (habitat zones arriving with content, coin cosmetics). See [ECONOMY_REVIEW_V2](ECONOMY_REVIEW_V2.md). |
| R-11 | Medium | Sim correctness | The "late-game sinks ON" mode in economy_sim.py never triggers, because no style reaches habitat 25 within 90 days. Its second table is just run-to-run noise. The sim's blended Leader table (Rare 75 / Epic 22 / Legendary 3) also differs from the design's (68.25 / 28.5 / 3.25). | economy_sim.py, ECONOMY §6 | v2 script uses the exact normal and Grand tables. Note the limitation in ECONOMY.md after approval. |
| R-12 | High | Consistency | The spot cap disagrees between docs. DATA_MODEL says 6..30 (+6 pass); SANCTUARY and GDD say 6 → 30; MONETIZATION says 30 → 36; MAP says 30 × 8 = 240 displayed; PERFORMANCE says 8 × 36 = 288. | listed | One cap table in config, checked by a unit test. See [audit](TECHNICAL_CONSISTENCY_AUDIT.md). |
| R-13 | High | Policy | The Stampede Horn is a paid random item under the current policy, which explicitly covers indirect purchases and probability modifiers [S39]. Whether creatures that **other players** get from a horn-triggered herd are "paid-origin" is unverified. | MONETIZATION, TRADING_SYSTEM | Remove it from the launch plan. Replace it with a non-random **Festival Horn** (cosmetic celebration). Reconsider only after written confirmation from Roblox. |
| R-14 | Medium | Monetization | Bigger Sanctuary, Long Rest and Growth Tonic sell earning power or progression speed, which conflicts with our "no exclusive power" principle. Bigger Sanctuary also exceeds the spot cap (R-12). | MONETIZATION | Replace Bigger Sanctuary with a display-only Showcase Wing (no income). Long Rest extends the offline cap only, not the rate. Drop Growth Tonic. See [MONETIZATION_V2](MONETIZATION_V2.md). |
| R-15 | High | Market | The #1 Roblox game of 2026 by average players, "Steal an Egg" [S42], already combines collected pets, passive income and **per-server egg sizes and mutations** [S44] (fan-guide source, VERIFY in game). Size on its own is no longer a distinct hook. | MARKET_RESEARCH, COMPETITOR_ANALYSIS | Differentiate on **permanent individual identity** (exact size, provenance, records), the **shared migration moment** and **calm discovery** (Tracking), not on size alone. |
| R-16 | Medium | Retention | Recommendations now weigh **28-day retention** and finer play-through signals [S40], and first-play bounce counts against a game [S41]. In the current design a new player may wait up to 5 minutes for the first herd. | CORE_GAMEPLAY_LOOP, PROGRESSION_SYSTEM (onboarding) | A **Welcome Stray** claimable within 30 s of joining, then a tutorial track. Session and long-term goals aimed at D7-D28, not only D1. |
| R-17 | Medium | Loop depth | The loop is fully understood in about 15 minutes, and half of each 5-minute cycle has nothing self-directed to do. | CORE_GAMEPLAY_LOOP, MIGRATION_EVENTS §1 | **Tracking** between herds: clues in the existing biome wedges lead to personal Wild Encounters, with conditions (time, weather, place) that give players something to learn for months. |
| R-18 | Medium | Value | Small creatures have value only through the income multiplier. Nothing makes a tiny creature *useful* or showable. | SIZE §7, SOCIAL_SYSTEMS | **Pocket Pal**: Pocket and Microscopic creatures can ride on the owner's avatar. This is cosmetic display; the creature is not playable. |
| R-19 | Medium | Art pipeline | Leo's traced-pets kit targets 3k-8k triangles (fillers 500-1k); our budget is ≤ 1,500 (D-025). The Lilypaw and Pinecub sheets stand upright, which doesn't fit the Quad-S rig. Uniform scaling makes giants look like "a normal animal, bigger". | CREATURE_ART_GUIDELINES, ASSET_PIPELINE, ANIMATION_GUIDELINES | Use the kit's filler route (≤ 1,500 tris). Redraw upright sheets in a four-legged stance. Add giant presentation without heavy VFX ([GAMEPLAY_V2 §8](GAMEPLAY_V2_PROPOSAL.md#8-art-pipeline-and-giant-presentation)). |
| R-20 | Low | Economy doc | "Supply ≈ (8 Followers + 1 Leader) × 12/h" assumes every player claims every herd. | ECONOMY §4 | State it as an upper bound; v2 uses measured participation once alpha telemetry exists. |
| R-21 | Low | IP | The class names Huge and Titanic may overlap with another game (IP-06, Q-07). Still open. | SIZE §9 | Owner decision. Placeholder alternatives are in OWNER_DECISIONS_V2. |
| R-22 | Low | Review accuracy | The brief quotes casual day-90 balances of ~325 M while ECONOMY.md shows 401 M. Both come from economy_sim.py (sinks ON vs OFF tables, see R-11). They are the same model with different run noise. | ECONOMY §5 | No action beyond R-11. |

## What should stay (strong as designed)
- Permanent, server-rolled, immutable size with versioning (D-002 approved). The log-normal and the 2.85× anchor are mathematically sound.
- The shared migration as the social heartbeat (D-003 approved); the Follower/Leader split; Bond pity; population scaling of Leader odds.
- No coin packs and no sale of odds (D-014, D-016).
- The write-ahead trade journal, server authority and same-server trading for the MVP.
- The Ring Trail map core: fair and compact. Low-poly art (D-025): cheap, readable at every size, and it holds up when scaled to 3×.

## What should change (summary)
See the "Proposed resolution" column above. Grouped by area:
1. **Migration:** fixed Followers + Straggler, contest window, grazing stops, Leader Trust, Grand Migration on a global clock.
2. **Loop:** add Tracking between herds and a Welcome Stray on join.
3. **Size:** one σ for all launch species; store `z`; show the exact "1 in N"; better giant presentation; Pocket Pal.
4. **Rarity:** honest "1 in N spawns", wishlist-based "Wanted" signals, and market-median trade comparison.
5. **Economy:** v2 constants and renewable sinks.
6. **Monetization:** cosmetic- and social-first; Horn replaced; no capacity or growth sales.
