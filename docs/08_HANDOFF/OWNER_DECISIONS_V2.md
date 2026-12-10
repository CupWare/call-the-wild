# Owner decisions v2

**Status: waiting on the owner.** Each item gives a recommendation and its alternatives. Nothing changes in the approved or design docs until the owner answers; then each answer gets a decision-log entry and the affected docs are updated (§2).

## 1. Questions
| ID | Decision | Recommendation | Alternatives | Why it matters |
|---|---|---|---|---|
| OD-01 | Game direction | **C: Herds + Tracks, small scope** ([comparison](GAME_DIRECTION_COMPARISON.md)) | A: migration-first only · B: exploration-first (needs D-003 revisited) | Sets the scope for everything below |
| OD-02 | Follower count and guarantee (R-01) | 10 fixed Followers + Straggler guarantee | Keep clamp(P+2) and drop the guarantee promise | Keeps the "everyone gets something" promise |
| OD-03 | Contest window for contested claims (R-02) | 1.0 s window, random resolution | First-to-finish (ping wins) · preview "draft" picks without walking | Fairness for mobile and far-region players |
| OD-04 | Herd pacing | 6-min regular herd; Grand at :00/:30 global clock; 4 grazing stops | Keep 5 min / every 8th per server | Session planning, cross-server hype, room for Tracking |
| OD-05 | Leader Trust (R-04) | Yes: escort time raises draw weight (max 2×) | Keep the pure Bond lottery | Gives the Leader a decision |
| OD-06 | One size σ for all launch species (R-07) | Yes, 0.20 everywhere; variance only for marketed event species | Keep Low/Standard/High per species | Makes giant Legendaries possible and keeps the 2.85× anchor universal |
| OD-07 | Store raw roll `z` and show the exact "1 in N" (R-06) | Yes | Keep the 6-dp percentile (loses the rarest finds) | Collectors need the exact number |
| OD-08 | Rarity card and trade compare (R-09) | "1 in N spawns" + wishlist "Wanted by" + trade-log medians; never sum odds | Keep the v1 rarity score | Honest numbers for kids and traders |
| OD-09 | Pocket Pal (R-18) | Yes (cosmetic carry, earns nothing while carried) | No use for small creatures beyond income | Gives tiny creatures demand |
| OD-10 | Economy v2 constants ([review](ECONOMY_REVIEW_V2.md)) | Approve as the next tuning baseline (re-sim with Tracking first) | Keep v1 | Stops unreachable late goals |
| OD-11 | Monetization v2 ([doc](MONETIZATION_V2.md)) | Approve: no capacity, offline-rate or growth sales; Horn → Festival Horn; no paid random items at launch | Keep v1 catalog | Fairness, policy risk, payer conversion trade-off |
| OD-12 | Size class names "Huge" / "Titanic" (IP-06, Q-07) | Rename to avoid overlap, e.g. Large → **Big**, Huge → **Great**, Colossal → **Mighty**, Titanic → **Legend-size** (placeholders; any final name also needs the trademark check) | Keep and accept the risk | IP hygiene |
| OD-13 | Art: redraw upright sheets (Lilypaw, Pinecub) four-legged; use the kit's filler route at ≤ 1,500 tris | Yes | Add a fourth (bipedal) rig | Pipeline cost |
| OD-14 | Welcome Stray on first join | Yes | Tutorial waits for the first herd | First-play bounce is a ranking signal [S41] |

Still open from v1 (unchanged): title and trademark check (CTW-0007, IP-01), team size and budget (CTW-0012), approval of D-008..D-021.

## 2. Documents to update after approval
| Document | Changes (if the related OD is approved) |
|---|---|
| [DECISION_LOG](../00_FOUNDATION/DECISION_LOG.md) | New entries for each OD; D-008 (single σ, store `z`), D-012 (Followers + guarantee + contest window + Trust), D-013 (pacing) superseded |
| [GAME_DESIGN_DOCUMENT](../02_GAME_DESIGN/GAME_DESIGN_DOCUMENT.md) | Loop, Tracking section, migration summary, monetization summary |
| [CORE_GAMEPLAY_LOOP](../02_GAME_DESIGN/CORE_GAMEPLAY_LOOP.md) | v2 loop and 15-min session |
| [MIGRATION_EVENTS](../02_GAME_DESIGN/MIGRATION_EVENTS.md) | Full v2 rules (schedule, Followers, contest, Straggler, Trust, edge cases, tests, config knobs) |
| [SIZE_RANDOMIZATION](../02_GAME_DESIGN/SIZE_RANDOMIZATION.md) | Tail table (one and both tails), σ for all species, `z` storage, presentation, supply table |
| [CREATURE_SYSTEM](../02_GAME_DESIGN/CREATURE_SYSTEM.md) | Variance column, rarity formula, origins, Pocket Pal |
| [PERKS_AND_MUTATIONS](../02_GAME_DESIGN/PERKS_AND_MUTATIONS.md) | Coat and trait income multipliers (v2), condition coat modifiers |
| [SANCTUARY_SYSTEM](../02_GAME_DESIGN/SANCTUARY_SYSTEM.md) | Spots 6 → 24 + zones, habitat levels, Showcase Wing, offline |
| [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) | v2 constants, tables from economy_review_v2.py, limitations |
| [TRADING_SYSTEM](../02_GAME_DESIGN/TRADING_SYSTEM.md) | Compare UI (medians, wishlist), no summed odds |
| [PROGRESSION_SYSTEM](../02_GAME_DESIGN/PROGRESSION_SYSTEM.md) | Welcome Stray, tutorial track, Field Journal hints |
| [SOCIAL_SYSTEMS](../02_GAME_DESIGN/SOCIAL_SYSTEMS.md) | Pocket Pal, Festival Horn, wishlists, campfire |
| [MAP_AND_WORLD_DESIGN](../02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md) + [MAP_TOPDOWN.svg](../../diagrams/MAP_TOPDOWN.svg) | Grazing stops, clue nodes, Watchtower forecast, campfire |
| [MONETIZATION](../05_BUSINESS/MONETIZATION.md), [REVENUE_MODEL](../05_BUSINESS/REVENUE_MODEL.md) | v2 catalog and scenarios |
| [RETENTION_STRATEGY](../05_BUSINESS/RETENTION_STRATEGY.md), [ANALYTICS](../05_BUSINESS/ANALYTICS.md), [LIVE_OPERATIONS](../05_BUSINESS/LIVE_OPERATIONS.md) | D7-D28 focus, Tracking telemetry, condition live ops |
| [DATA_MODEL](../03_TECHNICAL/DATA_MODEL.md), [SERVER_CLIENT_ARCHITECTURE](../03_TECHNICAL/SERVER_CLIENT_ARCHITECTURE.md), [SECURITY](../03_TECHNICAL/SECURITY_AND_ANTI_EXPLOIT.md), [PERFORMANCE](../03_TECHNICAL/PERFORMANCE.md), [TESTING_STRATEGY](../03_TECHNICAL/TESTING_STRATEGY.md) | Per the [audit](TECHNICAL_CONSISTENCY_AUDIT.md) |
| [CREATURE_ART_GUIDELINES](../04_UX_AND_ART/CREATURE_ART_GUIDELINES.md), [ANIMATION_GUIDELINES](../04_UX_AND_ART/ANIMATION_GUIDELINES.md), [ASSET_PIPELINE](../04_UX_AND_ART/ASSET_PIPELINE.md), [UI_UX_DESIGN](../04_UX_AND_ART/UI_UX_DESIGN.md) | Giant presentation, size-tier attachments, card v2, trade compare, rig fix |
| [MARKET_RESEARCH](../01_RESEARCH/MARKET_RESEARCH.md), [COMPETITOR_ANALYSIS](../01_RESEARCH/COMPETITOR_ANALYSIS.md), [IP_RISK_REGISTER](../01_RESEARCH/IP_RISK_REGISTER.md) | Steal an Egg (S42, S44), discovery signals (S40, S41), class-name IP |
| [GLOSSARY](../00_FOUNDATION/GLOSSARY.md), [ASSUMPTIONS](../00_FOUNDATION/ASSUMPTIONS.md) | Straggler, Trust, Tracking, Pocket Pal; new assumptions (decor demand, tracking use) |
| [MASTER_ROADMAP](../06_PRODUCTION/MASTER_ROADMAP.md), [TASK_BACKLOG](../06_PRODUCTION/TASK_BACKLOG.md), [MILESTONES](../06_PRODUCTION/MILESTONES.md), [TEST_PLAN](../06_PRODUCTION/TEST_PLAN.md) | Tracking tasks, v2 tests, re-estimates |
| [CONCEPT_GALLERY](../04_UX_AND_ART/CONCEPT_GALLERY.md) | Redraw ART-07 and ART-10 four-legged; card mockup ART-24 v2 |
| GDD diagrams ([GAMEPLAY_FLOW](../../diagrams/GAMEPLAY_FLOW.md), [MIGRATION_FLOW](../../diagrams/MIGRATION_FLOW.md), [ECONOMY_FLOW](../../diagrams/ECONOMY_FLOW.md)) | v2 loop, migration timeline, sinks |

## 3. First 10 tasks after approval
IDs are assigned when added to the backlog (next free numbers from CTW-0082).

| # | Task | Owner | Effort (ASSUMPTION) | Done when |
|---|---|---|---|---|
| T-01 | Record the OD answers in the decision log; update the docs in §2 | Claude | 2-3 d | Every listed doc matches; link check passes |
| T-02 | Re-simulate the economy and rarity shares **with Tracking supply**; finalise spot and zone prices | Claude | 1 d | Tables in ECONOMY.md regenerated by script; self-checks pass |
| T-03 | Config module spec (all limits in one place) + cross-check test list | Claude | 0.5 d | Audit §1 values in one table |
| T-04 | Migration v2 greybox (CTW-0013 updated): contest window, Straggler, grazing stops, Trust, global Grand clock | Dev | 4 d | Test criteria 1-4 in GAMEPLAY_V2 §3.8 measured |
| T-05 | Tracking greybox in one biome (8 clue nodes, 3 conditions) | Dev | 3 d | 30-60 s tracks; supply cap enforced; playtest notes |
| T-06 | "1 in N" shared module design + unit tests against size_review_v2.py | Claude/Dev | 1 d | Tests listed in audit §8 |
| T-07 | Inspection card v2 + trade compare wireframes (simple and More views) | Claude | 1.5 d | Clickable wireframe; 9-12-year-old readability check |
| T-08 | Ask Roblox (DevForum or support) about paid-origin status of other players' outcomes from a paid server event; record the answer | Owner | 0.5 d | Written answer in SOURCES |
| T-09 | Map SVG v2: grazing stops, clue nodes, campfire, Watchtower forecast board | Claude | 0.5 d | SVG updated; distances re-checked |
| T-10 | Art pilot: one creature (Clovertail) through the kit's filler route at ≤ 1,500 tris on Quad-S, plus giant presentation (attachment, footsteps, shadow) at 0.5× / 1× / 3× | Art/Claude | 3 d | Side-by-side render; budget gates pass; owner sign-off |
