# Owner decisions v3

**Status: waiting on the owner. Nothing in this file is approved.** This replaces nothing yet.

> **Status key (corrected 2026-12-10, V3.1 audit):**
> 1. **Owner-approved decisions (in force):** D-001…D-007 and D-025 in the [decision log](../00_FOUNDATION/DECISION_LOG.md). D-001 still reads "creatures are collectibles, not playable characters, fighters or workers"; D-005 still forbids survival, combat, crafting and workers.
> 2. **Proposed amendments (NOT approved):** letting creatures accompany players and use field skills (would amend D-001); any combat (would amend D-005).
> 3. **New recommendations (NOT approved):** everything in the v2, v3 and V3.1 review docs.
> 4. **Awaiting owner decision:** [OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md), [OWNER_DECISIONS_V3](OWNER_DECISIONS_V3.md), [V3.1 final decisions](V3_1/OWNER_FINAL_DECISIONS.md). The owner has approved **none** of them, and has not approved companions, field skills or combat.

- [OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md) stays open. §3 below says which v2 questions v3 changes.
- Each answer gets a decision-log entry, and then the affected docs are updated.
- Nothing is built before approval.

## 1. Decisions
| ID | Decision (all PROPOSED, none approved) | Claude's recommendation (not a decision) | Alternatives | Affects |
|---|---|---|---|---|
| OD3-01 | **Proposed amendment to D-001.** D-001 is currently APPROVED and unchanged ("creatures are collectibles, not playable characters, fighters or workers"). The proposal: creatures may *accompany* the player and use one field skill, while staying collectibles, never playable, never workers. **Not approved.** | Recommend approving | Keep D-001 → direction A + Tracking (v2) | Core identity |
| OD3-02 | **D-005** is currently APPROVED and in force (no combat, survival, crafting or workers). Question: keep it for launch? | Recommend keeping it for launch. Re-evaluate optional co-op combat after D28 telemetry and counsel review | Allow optional tactical combat now (full D / C) | Scope, IP, cost |
| OD3-03 | Game direction | **D-scoped**: herds + Tracking + companions with size-gated field skills + Wild Trials, no combat ([comparison](GAME_DIRECTION_COMPARISON_V3.md)) | A · B · C · full D | Everything |
| OD3-04 | Leader: replace Trust with **Pledge** (pledgers give up their Follower; draw by Bond; losers get leftovers) | Recommend approving | v2 Trust (shown to be a free bonus) · pure Bond lottery | Migration |
| OD3-05 | Schedule: UTC slots every 360 s; Grand replaces the regular herd at :00/:30; sighting at slot − 30 | Recommend approving | Per-server clock | Migration |
| OD3-06 | Contest: window closes 1.0 s after the first call; resolution at +4.0 s among completers | Recommend approving | First-to-finish | Fairness |
| OD3-07 | Tracking: 1 charge per 12 min, max 1 banked, +1 free daily; no Epic/Legendary | Recommend approving (re-tune after alpha) | v2: 1 per 6 min, 2 banked (≈ doubles supply) | Supply |
| OD3-08 | **24 h Sanctuary Vault** (passive income pauses at 24 h of income; never sold) | Recommend approving | No vault (balances reach 313-686 h of income by day 180 without cosmetics) | Economy |
| OD3-09 | Offline: 30% for 12 h for everyone; **remove Long Rest**; sell the cosmetic Night Camp | Recommend approving | Keep Long Rest as a labelled paid advantage | Monetization |
| OD3-10 | Legal budget: patent FTO search + trademark search before launch | Recommend approving a budget (amount for the owner) | Launch without review (not recommended) | IP |
| OD3-11 | IP guard rails: no throwing, capture devices, summoning from items or riding; never use "Pokémon"/"Palworld" in store metadata | Recommend approving | — | IP |
| OD3-12 | Size gates abilities (Pocket-only burrows, Colossal-only boulders), never strength | Recommend approving | Size as a stat multiplier (not recommended: biggest wins) | Size value |
| OD3-13 | Kinship as cosmetic-only creature progression (stays with the creature in trades) | Recommend approving | Companion training levels (the sim shows it fails as a sink; adds power) | Progression |
| OD3-14 | First playable prototype scope ([GAMEPLAY_V3 §10](GAMEPLAY_V3_PROPOSAL.md#10-first-playable-prototype-proves-the-riskiest-assumption)) | Recommend approving as the next build step after design sign-off | Greybox the full v2 MVP first | Plan |

## 2. Docs to update after approval
In addition to the v2 list ([OWNER_DECISIONS_V2 §2](OWNER_DECISIONS_V2.md#2-documents-to-update-after-approval)):
| Doc | Change |
|---|---|
| DECISION_LOG | Only if the owner approves: D-001 amended (OD3-01); D-005 confirmed; new entries for OD3-03…OD3-14; D-022 (combat REJECTED) revisited if OD3-02 changes |
| CLAUDE.md, AGENTS.md (non-negotiables) | Rule 1 and rule 5 wording, after OD3-01/OD3-02 |
| GDD, CORE_GAMEPLAY_LOOP, MIGRATION_EVENTS | v3 loop, Pledge, schedule, contest |
| New: COMPANION_SYSTEM.md (02_GAME_DESIGN) | From [CREATURE_COMPANION_SYSTEM_V3](CREATURE_COMPANION_SYSTEM_V3.md) |
| CREATURE_SYSTEM, PERKS_AND_MUTATIONS | Field verb and Knack per species, Kinship |
| SIZE_RANDOMIZATION | Size gates; v3 supply table |
| SANCTUARY_SYSTEM, ECONOMY | Vault, 12 h offline, v3 costs, ECONOMY_SIMULATION_AUDIT_V3 tables |
| MAP_AND_WORLD_DESIGN + SVG | Skill nodes with size windows; Wild Trial sites |
| MONETIZATION, REVENUE_MODEL | v3 catalog; Long Rest removed |
| IP_RISK_REGISTER | IP-14…IP-19 |
| ANIMATION_GUIDELINES, CREATURE_ART_GUIDELINES | Follow, 4 verbs × 3 rigs, companion accessory sockets |
| DATA_MODEL, SERVER_CLIENT_ARCHITECTURE, SECURITY, PERFORMANCE | Companion state, `kinship` field, skill-node remotes, follower LOD |
| MASTER_ROADMAP, TASK_BACKLOG | Prototype tasks below |

## 3. Effect on the open v2 questions
| v2 | v3 status |
|---|---|
| OD-01 direction | Superseded by OD3-03 |
| OD-02 Followers + Straggler | Unchanged; still recommended |
| OD-03 contest window | Refined by OD3-06 |
| OD-04 pacing | Refined by OD3-05 (Grand replaces a slot) |
| OD-05 Leader Trust | **Withdrawn**; replaced by OD3-04 Pledge |
| OD-06, OD-07, OD-08, OD-09 | Unchanged |
| OD-10 economy v2 | Superseded by the v3 audit (OD3-07, OD3-08, OD3-09) |
| OD-11 monetization v2 | Amended by OD3-09 and [MONETIZATION_REVIEW_V3](MONETIZATION_REVIEW_V3.md) |
| OD-12, OD-13, OD-14 | Unchanged |

## 4. First tasks after approval
| # | Task | Owner | Effort (ASSUMPTION) |
|---|---|---|---|
| V3-01 | Decision log + update the docs in §2 | Claude | 2-3 d |
| V3-02 | Prototype spec: rules, config values, telemetry events, test script | Claude | 1 d |
| V3-03 | Greybox prototype ([GAMEPLAY_V3 §10](GAMEPLAY_V3_PROPOSAL.md#10-first-playable-prototype-proves-the-riskiest-assumption)) | Dev | 10-15 d |
| V3-04 | Contest and Straggler automated tests | Dev | 1 d |
| V3-05 | Placeholder companion animations: follow + 3 verbs on Quad-S | Art | 3 d |
| V3-06 | Playtest (A/B companion on/off), report against the success criteria | Owner + Claude | 1 week |
| V3-07 | Legal: FTO and trademark searches commissioned | Owner | — |
| V3-08 | Silhouette review of 12 creature sheets vs top creature games (IP-18) | Claude + Art | 1 d |
