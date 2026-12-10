# Current state

_Last updated: 2026-12-11 by Claude (V4.2.2 final technical review)_

## Phase
**Phase 1 (Game design): the V4 design is proposed and waiting for owner decisions V4-01…V4-05.** No implementation has started. Earlier phases (research, v2…V3.2.2 reviews) are history below. Their statements that D-001 and D-005 forbid combat or companions are superseded by D-026 and D-027.

**Current status (V4.2.2, 2026-12-11). This is the only current summary; the version blocks further down are history.**
- **APPROVED by the owner:**
  - the broad combat-and-capture direction: **D-026** (companions fight alongside the player; amends D-001) and **D-027** (combat, capture with Wildbind Relics, relic crafting; supersedes D-005 and D-022);
  - D-002…D-004 and the other entries marked APPROVED in the decision log.
- **PROPOSED (not approved):**
  - every V4, V4.1, V4.2, V4.2.1 and V4.2.2 detail: trait probabilities and effects (table C), the size perk formula, capture odds and caps, the capture deployment method (IP check pending), stacking rules, bosses, monetisation;
  - the prototype budget (฿291.5k) and budgets B and C. **No spending is authorised.**
- **Not started:** Roblox implementation. No game code exists. **Design documentation is finished**; the next milestone is a playable Roblox build: [first playable tasks CTW-0082…0101](docs/06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype), in the owner's order: spawning, size, visual trait, secure capture, sealed inventory, first-inspection hidden trait, mobile combat, sanctuary income.
- **Latest correction pass:** [FINAL_TECHNICAL_REVIEW_V4_2_2](docs/10_GAMEPLAY_V4/FINAL_TECHNICAL_REVIEW_V4_2_2.md). Both sims ran and passed their self-checks. Python doesn't test Roblox security or mobile usability.
- **Decisions needed now:** V4-01…V4-05 in [OWNER_DECISIONS_V4](docs/10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md).

## History of design passes (superseded status summaries, kept as record)

**V4.2.1: final simulation corrections.** [TRAIT_VALIDATION_V4_2_1](docs/10_GAMEPLAY_V4/TRAIT_VALIDATION_V4_2_1.md):
- single-slot weighted visual draw: 4.69% of spawns per spawn, 4.83% per capture, 95.31% none; tested on all 12 species;
- per-target Kindred marks;
- Herdcaller as an attempt with active-time, cap and rejoin tests;
- matched-baseline paired build comparison with a Pareto front; it corrects V4.2's support damage;
- an economy check: the upgrade ladder is short on V3.2 prices, and one maxed Legendary would earn 70% of income but is a natural-odds impossibility.

Sims ran; self-checks passed. Python tests don't test Roblox multiplayer security.

**V4.2: trait validation.** [TRAIT_RARITY_VALIDATION_V4_2](docs/10_GAMEPLAY_V4/TRAIT_RARITY_VALIDATION_V4_2.md):
- table C results at 30/90/180 days, plus a partial-inspection scenario;
- spawn-weighted visual odds (4.7%, not 7.6%);
- mechanical sims of Herdcaller, Echo, Kindred and Wildheart, which found and fixed four over-powered rules;
- add + soft-cap stacking;
- a body/owner rule for visual traits in the wild.

Sim `tools/sim/v4_2/trait_validation.py` ran; self-checks passed.

**V4.1: trait rarity system.** [TRAIT_RARITY_SYSTEM_V4_1](docs/10_GAMEPLAY_V4/TRAIT_RARITY_SYSTEM_V4_1.md), PROPOSED:
- visual traits rolled at spawn; hidden traits generated at the first owner inspection, then permanent;
- six tiers, Common to Mythical; 20 hidden and 6 visual traits;
- tier table stamped at capture; save-then-show.

Sim `tools/sim/v4_1/trait_rarity.py` ran and passed. Recommended tier table: C (Mythical 0.05%).

**V4.0: combat, capture and mobile-first prototype.** The owner approved the direction; it's logged as D-026 and D-027 in the decision log. 18 PROPOSED docs live in [docs/10_GAMEPLAY_V4/](docs/10_GAMEPLAY_V4/MASTER_GAME_DESIGN_V4.md):
- temperaments;
- visible and hidden traits with a threat model;
- size roles with capped formulas;
- Wildbind Relics with an odds-form capture formula;
- mobile and PC combat;
- bosses with a fair capture window;
- trading, sanctuary links and monetisation;
- the map ([MAP_TOPDOWN_V4.png](diagrams/MAP_TOPDOWN_V4.png));
- the prototype, architecture, budgets A/B/C and owner decisions V4-01…V4-13.

Sims: `tools/sim/v4/v4_balance.py` (ran; self-checks passed). The prototype is not built: it needs V4-01 (฿291.5k) and V4-02 (an IP check on the capture deployment).

**V3.2.2 (final consistency pass):** [FINAL_CONSISTENCY_REPORT](docs/08_HANDOFF/V3_2_2/FINAL_CONSISTENCY_REPORT.md).
- Mint odds now include P(Normal size); the population number is renamed to the attribute rarity index.
- Real herd provenance (Normal/Grand, pledgers, actual table) feeds a frozen, checksummed mint record.
- The team is chosen from creatures on display, at no income cost.
- One guarded donation path; the filter is opt-in.
- Archive cap 5,000 with a storage decision when full.
- Offline rate compared at 10/20/30% (recommend 20%).
- The only immediate owner decisions are A-01…A-05. Nothing is approved; no Luau code.

**V3.2.1 (correction pass):** fixes to rarity (named species, acquisition source, trait total 10.33%, directional size text, a frozen mint record), the actual Out Exploring companion income rule, voluntary creature donation (Sanctuary Research) plus an archive, offline-allowance semantics, growth duration, and a cheaper first experiment (Stage 0.5 Micro Greybox, 14 person-days). **One approval sheet** now replaces the D/OD/OD3/F/B lists: [CONSOLIDATED_OWNER_APPROVALS](docs/08_HANDOFF/V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md). Nothing is approved.

**V3.2:** one canonical balance table ([BALANCE_CONFIGURATION_V3_2](docs/08_HANDOFF/V3_2/BALANCE_CONFIGURATION_V3_2.md), code in `tools/sim/v3_2/balance_config.py`) that every V3.2 simulation reads; a stateful Tracking model; exact size rarity; a rebuilt event-level economy simulation (100 paired runs per style); a fixed Leader low-population rule; species identities; trading analysis; a staged production plan with approval gates. **No balance value is owner-approved**; the owner's V3.2 list is B-01…B-10 in [PRODUCTION_APPROVAL_PLAN §6](docs/08_HANDOFF/V3_2/PRODUCTION_APPROVAL_PLAN.md#6-owner-decisions-for-v32).

## What exists
| Area | State |
|---|---|
| Repository | Local git repo created 2026-12-10 (docs only, no game code). Pushed to the **public** GitHub repo `CupWare/call-the-wild` (created with the GitHub CLI). |
| Research | First pass done: competitors, Roblox policy, platform limits, IP landscape. See [MARKET_RESEARCH](docs/01_RESEARCH/MARKET_RESEARCH.md). |
| Game design | Full first proposal: [GDD](docs/02_GAME_DESIGN/GAME_DESIGN_DOCUMENT.md). All PROPOSED. |
| Size system | Log-normal model with percentile classes; 10M-roll simulation passes its self-check ([size_sim.py](tools/sim/size_sim.py)). |
| Economy | V4.2.2 income check (sealed hidden traits, per-creature growth, habitat match, zones, concentration) in `tools/sim/v4_2/economy_v4_2_1.py`; the V3.2/V3.2.2 event-level sims are history for a herd-based supply. Behaviour inputs are assumptions until playtests. |
| Map | Ring Trail layout recommended over River Valley ([map](docs/02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md)). |
| Tech | Architecture proposed (Rojo + ProfileStore + service modules). Nothing built. |
| Roadmap | 9 phases plus the V4 first playable (CTW-0082…0101) in the [backlog](docs/06_PRODUCTION/TASK_BACKLOG.md). |

## Waiting on the owner
**V4-01** (prototype budget, or an OK for a Claude-built prototype) and **V4-02** (capture deployment method and IP check) gate the first playable; V4-03…V4-05 follow. See [OWNER_DECISIONS_V4](docs/10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md). Older open questions: [OPEN_QUESTIONS.md](docs/08_HANDOFF/OPEN_QUESTIONS.md) (history).

## Next
See [NEXT_ACTIONS.md](docs/08_HANDOFF/NEXT_ACTIONS.md).
