# Task backlog

Statuses: PROPOSED · APPROVED · IN PROGRESS · BLOCKED · REVIEW · DONE. Priorities: P0 critical · P1 high · P2 medium · P3 low.
Owners: **Owner** (you), **Claude**, **Dev** (programmer), **Art** (3D/2D/audio), **QA** (testers). Effort in focused days (d).
Tasks with no unmet dependency can run in parallel. Graph: [DEVELOPMENT_DEPENDENCIES](../../diagrams/DEVELOPMENT_DEPENDENCIES.md).

## Phase 0: Research & validation
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0001 | Repository audit | Inspect workspace and GitHub for existing work | P0 | DONE | Claude | 0.1d | none | Findings recorded in CHANGELOG | [CHANGELOG](../../CHANGELOG.md) |
| CTW-0002 | Documentation structure | Create doc tree, README links, agent files | P0 | DONE | Claude | 0.5d | 0001 | All docs exist with real content, linked from README | [README](../../README.md) |
| CTW-0003 | Market & competitor research v1 | Sources-backed first pass | P0 | DONE | Claude | 0.5d | 0002 | Every claim has a source ID or ASSUMPTION label | [MARKET](../01_RESEARCH/MARKET_RESEARCH.md) |
| CTW-0004 | Size distribution model + simulation | Model, 10M-roll test, self-check | P0 | DONE | Claude | 0.3d | 0002 | Script passes self-check; tables in doc match output | [SIZE](../02_GAME_DESIGN/SIZE_RANDOMIZATION.md) |
| CTW-0005 | Economy simulation v1 | 3 play styles × 90 days | P1 | DONE | Claude | 0.3d | 0004 | Script runs; doc tables match; limitations listed | [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) |
| CTW-0006 | IP & policy risk register v1 | Risks with actions | P0 | DONE | Claude | 0.2d | 0003 | Each risk has an action and LAWYER flag where needed | [IP](../01_RESEARCH/IP_RISK_REGISTER.md) |
| CTW-0007 | Trademark search: title + 12 names | Commission search (USPTO/EUIPO/UKIPO) | P0 | PROPOSED | Owner | 1-2 wk external | 0006 | Written result per name; IP-01/03 updated | [IP](../01_RESEARCH/IP_RISK_REGISTER.md) |
| CTW-0008 | Patent FTO consult | Lawyer review of claim/capture + size mechanics | P1 | PROPOSED | Owner | 2-4 wk external | 0006 | Written opinion; IP-04/05/08 updated | [IP](../01_RESEARCH/IP_RISK_REGISTER.md) |
| CTW-0009 | Competitor live snapshots | Record CCU/visits/update notes with dates | P2 | PROPOSED | Claude | 0.5d | 0003 | ≥ 6 dated snapshots in refs | [COMP REFS](../07_REFERENCES/COMPETITOR_REFERENCES.md) |

## Phase 1: Game design
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0010 | Approve core design | Review D-008…D-021; approve, change or reject each | P0 | PROPOSED | Owner | 0.5d | 0002 | Every PROPOSED decision has a status in the decision log | [DECISIONS](../00_FOUNDATION/DECISION_LOG.md) |
| CTW-0011 | Decide working title | Keep or rename after trademark result | P0 | PROPOSED | Owner | 0.1d | 0007 | Title decision logged | [OPEN Q](../08_HANDOFF/OPEN_QUESTIONS.md) |
| CTW-0012 | Confirm team & budget | Who, hours/week, budget for art/legal/ads | P0 | PROPOSED | Owner | 0.1d | none | Roadmap calendar updated | [ROADMAP](MASTER_ROADMAP.md) |
| CTW-0013 | Greybox migration feel test | Throwaway Studio place: grey blocks walk a ring, hold-to-call, fake Circle draw; 6 testers | P0 | PROPOSED | Dev | 3d | 0010 | Report: ≥ 5/6 testers want another herd; timings feedback (interval, hold) | [MIGRATION](../02_GAME_DESIGN/MIGRATION_EVENTS.md) |
| CTW-0014 | Final size class names | Decide on Huge/Titanic vs distinct names (IP-06) | P2 | PROPOSED | Owner | 0.1d | 0010 | Names in glossary + size doc | [SIZE](../02_GAME_DESIGN/SIZE_RANDOMIZATION.md) |
| CTW-0015 | Economy constants v2 | Re-tune with greybox feedback; rerun sims | P1 | PROPOSED | Claude | 1d | 0013 | Sim + doc updated; changes logged | [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) |
| CTW-0016 | Visual target | Style frame + concept sheets for Clovertail, Mossmoose, Grovehorn with originality checklist | P0 | PROPOSED | Art | 5d | 0010 | Owner approves look; checklists filled | [ART](../04_UX_AND_ART/CREATURE_ART_GUIDELINES.md) |
| CTW-0017 | Tutorial script | Step-by-step tutorial copy and triggers | P1 | PROPOSED | Claude | 1d | 0010 | ≤ 5 steps, ≤ 12 words per prompt | [UI/UX](../04_UX_AND_ART/UI_UX_DESIGN.md) |
| CTW-0018 | UI wireframes (clickable) | HUD, inspection card, Circle, trade, collection at phone size | P1 | PROPOSED | Claude | 3d | 0010 | Owner reviews on a phone-size frame | [UI/UX](../04_UX_AND_ART/UI_UX_DESIGN.md) |
| CTW-0081 | Generate concept images | Codex generates all 29 images in the concept gallery and saves them at the listed paths | P1 | REVIEW | Codex/Owner | 0.5d | 0002 | All 29 PNGs exist; each passes the gallery rules; owner reviews them | [GALLERY](../04_UX_AND_ART/CONCEPT_GALLERY.md) |
| CTW-0019 | GDD v1.0 sign-off | Fold approvals and test results into docs | P0 | PROPOSED | Owner | 0.2d | 0010, 0013, 0015, 0016 | GDD marked v1.0 APPROVED | [GDD](../02_GAME_DESIGN/GAME_DESIGN_DOCUMENT.md) |

## Phase 2: Technical foundation
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0020 | Rojo project + CI | `default.project.json`, folder layout, GitHub Actions running Lune tests, Selene, StyLua | P0 | PROPOSED | Dev | 1.5d | 0019 | Fresh clone syncs to Studio; CI green on an empty test | [STRUCTURE](../03_TECHNICAL/PROJECT_STRUCTURE.md) |
| CTW-0021 | Net + RemoteGate | Single remote list; type checks; per-remote rate limits; violation logging | P0 | PROPOSED | Dev | 2d | 0020 | Bad payloads rejected in a test script; limits configurable | [SERVER/CLIENT](../03_TECHNICAL/SERVER_CLIENT_ARCHITECTURE.md) |
| CTW-0022 | DataService (ProfileStore) | Load on join, session lock, autosave, release on leave, kick on load failure | P0 | PROPOSED | Dev | 2d | 0020 | Rejoin keeps data; second server can't load same profile; failure kicks with message | [DATA](../03_TECHNICAL/DATA_MODEL.md) |
| CTW-0023 | Schema migrations | `schemaVersion` + ordered migration functions | P1 | PROPOSED | Dev | 0.5d | 0022 | v0→v1 migration unit-tested | [ARCH](../03_TECHNICAL/TECHNICAL_ARCHITECTURE.md) |
| CTW-0024 | SizeMath lib + tests | Box-Muller normal, Φ (percentile), class lookup, clamp | P0 | PROPOSED | Dev | 1.5d | 0020 | 1M-roll test: each class within 5σ of target; Φ error < 1e-6 | [SIZE](../02_GAME_DESIGN/SIZE_RANDOMIZATION.md) |
| CTW-0025 | Config modules | Species (12), SizeClasses, Coats, Traits, Economy, Migration | P0 | PROPOSED | Dev | 1d | 0020 | Values match docs; catalog validator passes | [CREATURE](../02_GAME_DESIGN/CREATURE_SYSTEM.md) |
| CTW-0026 | CreatureService.generate | Server RNG; GUID; size/coat/trait; frozen immutable fields; origin/firstOwner/paidOrigin | P0 | PROPOSED | Dev | 1.5d | 0022, 0024, 0025 | 100k generated creatures match odds within 5σ; fields frozen | [DATA](../03_TECHNICAL/DATA_MODEL.md) |
| CTW-0027 | Immutability guard test | CI test that fails on writes to immutable fields outside generate | P1 | PROPOSED | Dev | 0.5d | 0026 | Test catches a planted violation | [DATA](../03_TECHNICAL/DATA_MODEL.md) |
| CTW-0028 | EconomyService | add/spend with reason codes; never negative; ledger | P0 | PROPOSED | Dev | 1d | 0022 | Unit tests: overspend rejected; ledger records reason | [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) |
| CTW-0029 | Admin tools | Server-only: inspect, grant, ban, restore; admin list in DataStore | P2 | PROPOSED | Dev | 1.5d | 0022 | Non-admin calls rejected and logged | [SECURITY](../03_TECHNICAL/SECURITY_AND_ANTI_EXPLOIT.md) |

## Phase 3: Core prototype
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0030 | HerdPath lib + tests | Deterministic position(t) on lane + ring; member offsets from seed | P0 | PROPOSED | Dev | 2d | 0024 | Same input → same CFrame on client/server; path continuous; loop length 1,257 ± 5 studs | [MIGRATION](../02_GAME_DESIGN/MIGRATION_EVENTS.md) |
| CTW-0031 | Herd schedule + renderer | 5-min schedule, habitat shuffle bag, Grand every 8th, client rendering from HerdSpawned | P0 | PROPOSED | Dev | 3d | 0026, 0030 | 4 clients see herd within 0.2 s of each other; no per-frame remotes | [MIGRATION](../02_GAME_DESIGN/MIGRATION_EVENTS.md) |
| CTW-0032 | Follower claim | CallStart/Stop; server-timed 3 s hold; distance check; 1 per player per herd | P0 | PROPOSED | Dev | 2d | 0031, 0021 | Teleport/remote-spam attempts fail; two callers → first finisher wins | [MIGRATION](../02_GAME_DESIGN/MIGRATION_EVENTS.md) |
| CTW-0033 | Calling Circle + Bond | Circle sampling, ≥ 5 s entry, weighted draw, Bond update, population scaling | P0 | PROPOSED | Dev | 2.5d | 0031 | 10k simulated draws match weights; solo server legendary rate = P/6 scaled | [MIGRATION](../02_GAME_DESIGN/MIGRATION_EVENTS.md) |
| CTW-0034 | Plots + placement | Assign 8 plots; place/remove creatures on spots; showcase spot | P0 | PROPOSED | Dev | 2d | 0026 | Placement persists across rejoin; can't place others' creatures | [SANCTUARY](../02_GAME_DESIGN/SANCTUARY_SYSTEM.md) |
| CTW-0035 | Income + offline | 1 Hz tick with cached rate; offline 30%/8 h on join | P0 | PROPOSED | Dev | 1.5d | 0034, 0028 | Income matches formula in unit test; offline capped | [SANCTUARY](../02_GAME_DESIGN/SANCTUARY_SYSTEM.md) |
| CTW-0036 | Spot & habitat upgrades | Purchase flow with costs from config | P1 | PROPOSED | Dev | 1d | 0035 | Costs match formula; can't buy past caps | [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) |
| CTW-0037 | Inspection card | Size, class, percentile curve, coat, trait, rarity score, provenance; compare | P0 | PROPOSED | Dev | 2.5d | 0026 | Values match server record; readable on phone | [UI/UX](../04_UX_AND_ART/UI_UX_DESIGN.md) |
| CTW-0038 | HUD + banners + compass | Timer, Grand counter, coins, herd banner, compass arrow | P1 | PROPOSED | Dev | 1.5d | 0031 | Works at 812×375; no overlap with Roblox core UI | [UI/UX](../04_UX_AND_ART/UI_UX_DESIGN.md) |
| CTW-0039 | Prototype playtest | 6-8 players, 45 min, survey + telemetry | P0 | PROPOSED | Owner/QA | 1d | 0032-0038, 0040 | Report vs M3 criteria; go/no-go recorded | [MILESTONES](MILESTONES.md) |
| CTW-0040 | First creature end-to-end | Clovertail on QuadS rig + 6 clips + elder cosmetic; scaled 0.25-4× test | P0 | PROPOSED | Art | 5d | 0016 | Imports cleanly; reads at all sizes; ≤ budgets | [PIPELINE](../04_UX_AND_ART/ASSET_PIPELINE.md) |
| CTW-0041 | Catalog validator | Script checks every species row | P2 | PROPOSED | Dev | 0.5d | 0025 | Catches missing model/bad tier | [PIPELINE](../04_UX_AND_ART/ASSET_PIPELINE.md) |
| CTW-0042 | Coat materials | Dusk, Gilded, Aurora shared material set | P1 | PROPOSED | Art | 2d | 0040 | Coats readable at 60 studs on phone | [PERKS](../02_GAME_DESIGN/PERKS_AND_MUTATIONS.md) |
| CTW-0043 | Rigs QuadL + Bird | Rigs + 6 clips each; test species Mossmoose and Reedwhistle blockouts | P1 | PROPOSED | Art | 6d | 0040 | Clips play on blockouts; bone budget met | [ANIMATION](../04_UX_AND_ART/ANIMATION_GUIDELINES.md) |

## Phase 4: MVP
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0044 | Remaining 11 species | Model/texture/rig all MVP species after Clovertail | P0 | PROPOSED | Art | 30d | 0042, 0043, 0039 | Each passes originality checklist and budgets | [CREATURE](../02_GAME_DESIGN/CREATURE_SYSTEM.md) |
| CTW-0045 | Map art pass | Hub, Ring Trail, 8 plots, 3 biomes, landmarks, locked Dune Gate | P0 | PROPOSED | Art | 12d | 0039 | Matches map doc layout; perf budget on phone | [MAP](../02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md) |
| CTW-0046 | Growth stages | Grow clock while displayed (incl. offline), Young scale, Elder cosmetic + income | P1 | PROPOSED | Dev | 1.5d | 0035 | Times match table; size roll untouched (test) | [CREATURE](../02_GAME_DESIGN/CREATURE_SYSTEM.md) |
| CTW-0047 | Trait effects | Thrifty, Herdmate, Night Glow, Keen Caller | P1 | PROPOSED | Dev | 1d | 0035, 0032 | Unit tests per trait; Keen Caller max one | [PERKS](../02_GAME_DESIGN/PERKS_AND_MUTATIONS.md) |
| CTW-0048 | Collection screen | Virtualized grid, sort/filter, compare, lock, nickname (filtered) | P0 | PROPOSED | Dev | 4d | 0037 | 500 creatures scroll at 60 FPS PC / 30 phone | [UI/UX](../04_UX_AND_ART/UI_UX_DESIGN.md) |
| CTW-0049 | Release + storage cap | Release value, 150 cap, full-storage prompt | P1 | PROPOSED | Dev | 1d | 0035 | Locked/placed/in-trade can't be released | [SANCTUARY](../02_GAME_DESIGN/SANCTUARY_SYSTEM.md) |
| CTW-0050 | Trade sessions + UI | Request, offer, Ready reset on change, 5 s review, confirm, lopsided warning | P0 | PROPOSED | Dev | 5d | 0048 | Scripted scam scenarios all blocked | [TRADING](../02_GAME_DESIGN/TRADING_SYSTEM.md) |
| CTW-0051 | Trade journal commit + recovery | PendingTrades → TradeLog commit point → apply → save → COMMITTED; replay on load | P0 | PROPOSED | Dev | 3d | 0050 | Idempotent replay unit-tested | [SERVER/CLIENT](../03_TECHNICAL/SERVER_CLIENT_ARCHITECTURE.md#trade-commit-protocol) |
| CTW-0052 | Trade chaos test | Kill server at each step of commit, 20 runs | P0 | PROPOSED | QA/Dev | 1d | 0051 | 20/20: no dupes, no losses | [TESTING](../03_TECHNICAL/TESTING_STRATEGY.md) |
| CTW-0053 | Trade eligibility & policy | Rank 5, 1 h playtime, account age 7 d, Trade Ready quiz, `IsPaidItemTradingAllowed` gating | P0 | PROPOSED | Dev | 1.5d | 0050 | Ineligible users blocked server-side | [TRADING](../02_GAME_DESIGN/TRADING_SYSTEM.md) |
| CTW-0054 | Ranger Rank | XP sources, curve, unlocks | P1 | PROPOSED | Dev | 1.5d | 0032 | Rank 5 reachable in 45-60 min in test play | [PROGRESSION](../02_GAME_DESIGN/PROGRESSION_SYSTEM.md) |
| CTW-0055 | Daily/weekly tasks | 3 daily Field Tasks, streak with step-back, Weekly Expedition | P1 | PROPOSED | Dev | 2d | 0054 | Reset at UTC midnight; no duplicate rewards | [PROGRESSION](../02_GAME_DESIGN/PROGRESSION_SYSTEM.md) |
| CTW-0056 | Field Journal | Seen/owned grid, milestones | P1 | PROPOSED | Dev | 2d | 0037 | Releasing keeps "owned" | [PROGRESSION](../02_GAME_DESIGN/PROGRESSION_SYSTEM.md) |
| CTW-0057 | Records + global news | Records Board (server + OrderedDataStore global), throttled MessagingService ticker | P2 | PROPOSED | Dev | 2.5d | 0026 | Writes only for top-10 candidates; ≤ 1 msg/30 s/server | [SOCIAL](../02_GAME_DESIGN/SOCIAL_SYSTEMS.md) |
| CTW-0058 | Visits, Admire, Showcase | Admire once/day per plot; showcase nameplate | P2 | PROPOSED | Dev | 1.5d | 0034 | Admire can't be farmed (server check) | [SANCTUARY](../02_GAME_DESIGN/SANCTUARY_SYSTEM.md) |
| CTW-0059 | MVP sign-off | Verify all P0 tasks DONE against criteria | P0 | PROPOSED | Owner | 0.5d | 0044-0058, 0060 | M4 criteria met | [MILESTONES](MILESTONES.md) |
| CTW-0060 | Tutorial | Scripted 20 s herd, 5 steps, first-Circle Bond 2.0× | P0 | PROPOSED | Dev | 3d | 0017, 0033, 0034 | New testers finish in ≤ 3 min without help | [UI/UX](../04_UX_AND_ART/UI_UX_DESIGN.md) |
| CTW-0061 | Audio pass | Licensed SFX (call, claim, win, horn) + ambient per biome | P2 | PROPOSED | Art | 2d | 0045 | Every file logged with license | [IP](../01_RESEARCH/IP_RISK_REGISTER.md) |

## Phase 5: Alpha
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0062 | Mobile performance pass | Profile on 2 phones; fix to budgets | P0 | PROPOSED | Dev | 3d | 0059 | Targets in PERFORMANCE met | [PERF](../03_TECHNICAL/PERFORMANCE.md) |
| CTW-0063 | Exploit test pass | Remote fuzzing checklist, speed/teleport, trade abuse | P0 | PROPOSED | QA | 2d | 0059 | No state change from any bad payload | [SECURITY](../03_TECHNICAL/SECURITY_AND_ANTI_EXPLOIT.md) |
| CTW-0064 | Balance pass v1 | Compare telemetry to sim; retune | P0 | PROPOSED | Claude/Dev | 2d | 0066, 0065 | Changes logged; sim updated | [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) |
| CTW-0065 | Closed alpha | 20-50 testers, 2 weeks, survey | P0 | PROPOSED | Owner | 2 wk | 0062, 0063, 0066 | Report vs M5 criteria | [MILESTONES](MILESTONES.md) |
| CTW-0066 | Analytics events + dashboards | Funnels, economy events, custom events | P0 | PROPOSED | Dev | 2d | 0059 | Events visible in Creator Hub | [ANALYTICS](../05_BUSINESS/ANALYTICS.md) |
| CTW-0067 | Alpha bug-fix buffer | Fix P0/P1 bugs from alpha | P0 | PROPOSED | Dev | 5d | 0065 | Zero open P0 bugs | [TEST PLAN](TEST_PLAN.md) |

## Phase 6: Beta / soft launch
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0068 | Monetization v1 | Passes (Bigger Sanctuary, Big Barn, Long Rest), shop UI, idempotent ProcessReceipt, dynamic prices | P0 | PROPOSED | Dev | 3d | 0067 | Purchase retry test passes; no double grants | [MONETIZATION](../05_BUSINESS/MONETIZATION.md) |
| CTW-0069 | Odds UI + PolicyService gating | For Stampede Horn: "Info" odds panel, restricted users hidden | P1 | PROPOSED | Dev | 1.5d | 0068 | Matches S07 checklist | [MONETIZATION](../05_BUSINESS/MONETIZATION.md) |
| CTW-0070 | Roblox Select eligibility | Verified creator, 2SV, maturity questionnaire, fee/Premium | P0 | PROPOSED | Owner | 0.5d | 0067 | Submitted; status tracked | [MARKET](../01_RESEARCH/MARKET_RESEARCH.md) |
| CTW-0071 | Soft launch | Public with small ads budget, 2-4 weeks | P0 | PROPOSED | Owner | 2-4 wk | 0068, 0070 | Go/no-go vs M6 thresholds | [MILESTONES](MILESTONES.md) |
| CTW-0072 | Onboarding optimization | Fix largest funnel drop-offs | P1 | PROPOSED | Dev/Claude | 3d | 0071 | Tutorial completion ≥ 85% | [RETENTION](../05_BUSINESS/RETENTION_STRATEGY.md) |

## Phase 7: Global launch
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0073 | Launch content | Ranger Club, Stampede Horn, decor bundle 2 | P1 | PROPOSED | Dev/Art | 5d dev + 4d art | 0069, 0071 | Policy checklist passed | [MONETIZATION](../05_BUSINESS/MONETIZATION.md) |
| CTW-0074 | Late-game sink design | Sanctuary Tier 2 spec + sim | P1 | PROPOSED | Claude | 1d | 0064 | Sim shows dedicated players have sinks through month 6 | [ECONOMY](../02_GAME_DESIGN/ECONOMY.md) |
| CTW-0075 | Marketing kit | Icon, 3 thumbnails, 30 s clips | P0 | PROPOSED | Art/Owner | 4d | 0045, 0011 | A/B test set ready | [LIVE OPS](../05_BUSINESS/LIVE_OPERATIONS.md) |
| CTW-0076 | Creator partnerships | Outreach list, early-access codes | P1 | PROPOSED | Owner | 3d | 0071 | ≥ 5 creators confirmed | [LIVE OPS](../05_BUSINESS/LIVE_OPERATIONS.md) |
| CTW-0077 | Launch monitoring runbook | Dashboards, alert thresholds, rollback steps, support flow | P0 | PROPOSED | Dev/Owner | 2d | 0066 | Dry run done | [LAUNCH](LAUNCH_CHECKLIST.md) |

## Phase 8: Live ops
| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0078 | Update 1: Dunes | Wedge, gate, 4 species | P1 | PROPOSED | Art/Dev | 15d | launch | Ships with no data migration issues | [LIVE OPS](../05_BUSINESS/LIVE_OPERATIONS.md) |
| CTW-0079 | Weekly content pipeline | Species template, checklist, release script | P1 | PROPOSED | Art/Dev | 2d | 0044 | New Common shipped in ≤ 3 artist-days | [PIPELINE](../04_UX_AND_ART/ASSET_PIPELINE.md) |
| CTW-0080 | Trail Pass season 1 | Premium cosmetic track | P2 | PROPOSED | Dev/Art | 10d | 0073 | No random paid outcomes | [MONETIZATION](../05_BUSINESS/MONETIZATION.md) |

## V4 first playable (combat-and-capture micro prototype)
Scope: [PROTOTYPE_SCOPE_V4](../10_GAMEPLAY_V4/PROTOTYPE_SCOPE_V4.md).

**Gates:**
- **V4-01** (budget, or the owner's OK for a Claude-built prototype) for every task.
- **V4-02** (deployment method) for CTW-0091.

All tasks are PROPOSED. Effort in focused days (d) matches the ~34 engineering days in [PRODUCTION_ROADMAP_V4 §A](../10_GAMEPLAY_V4/PRODUCTION_ROADMAP_V4.md#a-combat-and-capture-micro-prototype).

**No spending is authorised by this list** (V4.2.2).

**Milestones** (owner priority, V4.2.2; prove the loop before adding creatures):
- **M1, creatures exist:** spawning, individual size and visual trait. 0082-0086, 0088.
- **M2, own them safely:** secure capture, sealed inventory, first-inspection hidden trait. 0091, 0101, 0093 (0092 crafting alongside).
- **M3, fight with them:** mobile companion combat. 0087, 0089, 0090, 0097, 0095.
- **M4, earn and test:** sanctuary income, boss, telemetry, exploit pass, device playtest. 0094, 0096, 0098, 0099, 0100.

| ID | Title | Description | Pri | Status | Owner | Effort | Depends | Acceptance criteria | Docs |
|---|---|---|---|---|---|---|---|---|---|
| CTW-0082 | Rojo project skeleton | `default.project.json`, selene/stylua, `Main.server.luau` bootstrap that inits and starts services in order, client bootstrap, `src/` per PROJECT_STRUCTURE + V4 services | P0 | PROPOSED | Dev/Claude | 1d | V4-01 | `rojo build` makes a place that runs in Studio with no errors; lint passes; every service logs init/start once | [ARCH V4](../10_GAMEPLAY_V4/ROBLOX_TECHNICAL_ARCHITECTURE_V4.md) |
| CTW-0083 | Test vectors from the Python sims | `tools/sim/v4_2/export_vectors.py` writes JSON vectors: size class/percentile from z, `roll_visual(species, u)`, table C tier from u, capture odds, soft cap | P0 | PROPOSED | Claude | 0.5d | 0082 | Vectors cover all 12 species, every class edge and every cumulative edge; file committed under `tests/vectors/` | [V4.2.1 §1](../10_GAMEPLAY_V4/TRAIT_VALIDATION_V4_2_1.md) |
| CTW-0084 | Pure shared modules + Lune tests | `Shared/Lib`: SizeMath, VisualTrait, HiddenTrait, CaptureMath, CombatMath (soft cap, one control per special, control DR), Income | P0 | PROPOSED | Dev/Claude | 2d | 0083 | Lune tests match every vector to 1e-9; no module touches Instances | [V4.2 §6](../10_GAMEPLAY_V4/TRAIT_RARITY_VALIDATION_V4_2.md) |
| CTW-0085 | Net contract + RemoteGate | `Net.luau` lists every remote and payload shape (SelectTarget, UseSpecial, Dodge, AttemptCapture, Inspect, Craft, Gather, SetTeam, PlaceOnSpot); RemoteGate type checks and rate limits | P0 | PROPOSED | Dev/Claude | 1.5d | 0082 | A Studio fuzz script (wrong types, NaN, huge counts, spam) gets 0 accepted bad calls; rate-limit counters logged per player | [ARCH V4 §3](../10_GAMEPLAY_V4/ROBLOX_TECHNICAL_ARCHITECTURE_V4.md) |
| CTW-0086 | Meadow greybox | ~250×250 studs: peaceful glade, skittish patch, aggressive nest, boss clearing, camp/respawn, 1 sanctuary plot with 4 spots, 1 bench, fibre and ore nodes | P0 | PROPOSED | Dev/Art | 2d | 0082 | Every area reachable on a phone; camp to far edge ≤ 30 s on foot; no wild creature enters the camp | [MAP V4](../10_GAMEPLAY_V4/WORLD_MAP_V4.md) |
| CTW-0087 | Placeholder rigs and animations | Clovertail, Dandelynx, Bumbleboar (2 rigs); idle/walk/run/attack/hit/faint; Bumbleboar charge, sweep, stomp; player deploy and dodge | P0 | PROPOSED | Art | 8d | 0082 | Clips play in Studio on both rigs; telegraph poses readable at phone distance | [PROTO V4](../10_GAMEPLAY_V4/PROTOTYPE_SCOPE_V4.md) |
| CTW-0088 | CreatureService: spawns and generation | Spawn points and timers, cap 40 (15 per biome), server network ownership, generation (species, z, coat, single-slot visual trait, temperament) via the shared modules | P0 | PROPOSED | Dev/Claude | 2d | 0084, 0086 | A client attribute and replication dump shows only visible fields; a 10,000-spawn server log matches the vector frequencies; no hidden-trait field exists on wild creatures | [V4.2.1 §1](../10_GAMEPLAY_V4/TRAIT_VALIDATION_V4_2_1.md) |
| CTW-0089 | TemperamentService | Docile/Curious (approach, bait), Skittish (40/20 studs, flee, despawn after 3 flees), Territorial/Aggressive (detect cone, chase, leash 80, return heal); 5 Hz near / 1 Hz far / asleep beyond 200 | P0 | PROPOSED | Dev/Claude | 3d | 0088 | Scripted scenarios pass for each behaviour; server AI ≤ 3 ms with 40 creatures (MicroProfiler) | [TEMPERAMENT V4](../10_GAMEPLAY_V4/CREATURE_TEMPERAMENT_V4.md) |
| CTW-0090 | Combat core | Companion follows, auto-attack 1.2 s, auto/tap targeting, one special per species, dodge 1.5 s cooldown with 0.35 s i-frames, 3 telegraph types ≥ 0.8 s, server-side damage, faint and camp respawn | P0 | PROPOSED | Dev/Claude | 6d | 0084, 0085, 0087, 0089 | Client sends intents only; a modified client can't change damage or cooldowns; a full fight against Bumbleboar is playable on a phone | [MOBILE COMBAT V4](../10_GAMEPLAY_V4/MOBILE_COMBAT_SYSTEM_V4.md) |
| CTW-0091 | Wildbind capture | Field/Copper relic stacks (server counts), planted deployment, AttemptCapture validation order, per-creature bind lock, odds from CaptureMath, relic consumed only on a roll, requestId idempotent 10 s, 30 s priority tag | P0 | PROPOSED | Dev/Claude | 3d | 0088, 0089, 0085, V4-02 (calm and bait captures first; combat-weakened captures once 0090 lands) | Two Studio test clients capturing in the same frame → exactly one bind, the other keeps its relic; a forged grade, out-of-range or despawned capture is rejected. (Studio multi-client test; not proof of live multiplayer) | [CAPTURE V4 §5](../10_GAMEPLAY_V4/WILDBIND_CAPTURE_SYSTEM_V4.md) |
| CTW-0092 | Gathering and crafting | Fibre/ore nodes with respawn, Gather remote, bench Craft: Field (3 fibre), Copper (2 fibre + 2 ore) | P1 | PROPOSED | Dev/Claude | 1.5d | 0085, 0086 | Materials and relics only change on the server; crafting at the bench only; stack caps enforced | [CAPTURE V4 §1](../10_GAMEPLAY_V4/WILDBIND_CAPTURE_SYSTEM_V4.md) |
| CTW-0101 | Sealed creature inventory | Profile list of owned creatures (uid, species, z, coat, visual trait, provenance, `hiddenTable` + version, reveal record or none); inventory UI showing "Sealed" + table name; storage cap 150 | P0 | PROPOSED | Dev/Claude | 1.5d | 0091 | Captured creatures survive rejoin with identical fields; no hidden-trait field or tier hint exists in the profile or any payload before inspection; capture writes only the table stamp | [TRAITS V4.1 §4](../10_GAMEPLAY_V4/TRAIT_RARITY_SYSTEM_V4_1.md) |
| CTW-0093 | Inspection and reveal | Inspect remote: owner check, lock, hidden trait generated from the table stamped at capture (prototype **test odds**, labelled), result stored before the reply, repeat inspects return the stored record; reveal animation 1.5-4 s by tier | P0 | PROPOSED | Dev/Claude | 2d | 0084, 0101 | 1,000 repeat inspects return one value; a wild or foreign id is rejected; no hidden-trait field appears in any payload before inspection | [TRAITS V4.1 §6](../10_GAMEPLAY_V4/TRAIT_RARITY_SYSTEM_V4_1.md) |
| CTW-0094 | Sanctuary and compare | 4 spots, place/remove, income tick from Income.luau, card view (species, size and percentile, coat, visual trait, hidden trait or Sealed, provenance), two-card compare (mock trade) | P1 | PROPOSED | Dev/Claude | 2d | 0084, 0093 | Income matches Income.luau for test creatures; cards show only server data; compare works on a phone | [SANCTUARY V4](../10_GAMEPLAY_V4/SANCTUARY_ECONOMY_INTEGRATION_V4.md) |
| CTW-0095 | Team: lead + 2 support | SetTeam out of combat (5 s), lead follows and fights, supports stay displayed and earning | P1 | PROPOSED | Dev/Claude | 1d | 0090, 0094 | Swap rejected in combat; supports keep earning; one lead only | [MOBILE COMBAT V4 §1](../10_GAMEPLAY_V4/MOBILE_COMBAT_SYSTEM_V4.md) |
| CTW-0096 | Elder Bumbleboar boss | Huge Bumbleboar, 3× health, charge/sweep/stomp + enrage at 30%, 75% control resistance, capture cap 60% | P1 | PROPOSED | Dev/Claude | 3d | 0090, 0091 | 2-4 testers can beat it in ~2-4 min; capture cap enforced on the server | [BOSSES V4](../10_GAMEPLAY_V4/BOSS_AND_WORLD_EVENTS_V4.md) |
| CTW-0097 | Mobile HUD + PC controls | Joystick, Dodge (88 px), Special, contextual Capture, Interact; target bar; PC WASD/Space/Q/E/F/Tab; left-hand mirror | P0 | PROPOSED | Dev/Claude | 3d | 0090 | Buttons ≥ 64 px inside safe areas on a 5-inch phone; every action reachable on PC and phone; same outcomes on both | [PC CONTROLS V4](../10_GAMEPLAY_V4/PC_COMBAT_CONTROLS_V4.md) |
| CTW-0098 | Telemetry | Server events: capture attempt/result (grade, health, odds), dodge success per telegraph, time to win, damage taken, platform, inspect delay | P1 | PROPOSED | Dev/Claude | 1d | 0090, 0091, 0093 | Events visible in the analytics dashboard; no hidden-trait data before reveal | [PROTO V4 §3](../10_GAMEPLAY_V4/PROTOTYPE_SCOPE_V4.md) |
| CTW-0099 | Exploit pass | Remote fuzzing, payload scan for hidden traits, teleport-then-capture, duplicate requestIds, inspect on wild ids, same-frame captures, Herdcaller counter persistence across rejoin | P0 | PROPOSED | QA/Claude | 2d | 0091, 0093 | 0 hidden-trait leaks; 0 accepted forged captures; findings logged with fixes | [ARCH V4 §5](../10_GAMEPLAY_V4/ROBLOX_TECHNICAL_ARCHITECTURE_V4.md#5-security) |
| CTW-0100 | Device playtest | 12-16 testers on real phones (incl. one low-end Android) and PCs; the 15-step sequence; surveys | P0 | PROPOSED | QA/Owner | 4d | 0082-0099, 0101 | Pass signals in PROTOTYPE_SCOPE_V4 §3 measured and reported; multiplayer results labelled as playtest evidence, not security proof | [PROTO V4 §3](../10_GAMEPLAY_V4/PROTOTYPE_SCOPE_V4.md) |

## Can start in parallel right now
CTW-0007, 0008 (Owner/legal), 0009 (Claude), 0010, 0012 (Owner). After 0010: 0013, 0016, 0017, 0018 in parallel.
