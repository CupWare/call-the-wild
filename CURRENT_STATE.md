# Current state

_Last updated: 2026-12-10 by Claude (V3.1 final design audit)_

## Phase
**Phase 0 (Research & validation) → Phase 1 (Game design), first proposal delivered.** Waiting on owner review of the PROPOSED design, the v2 review ([OWNER_DECISIONS_V2](docs/08_HANDOFF/OWNER_DECISIONS_V2.md)) the **v3 direction review** ([OWNER_DECISIONS_V3](docs/08_HANDOFF/OWNER_DECISIONS_V3.md)) and the **V3.1 final audit** ([OWNER_FINAL_DECISIONS](docs/08_HANDOFF/V3_1/OWNER_FINAL_DECISIONS.md), which supersedes V3 where IDs overlap). V3.1 recommends Scope B (team of 3 companions, species signatures, size-gate tiers, no combat) with the Balanced budget; v3 recommended companions with size-gated field skills and no combat at launch. **None of this is approved:** D-001 (creatures are collectibles, not fighters or workers) and D-005 (no combat or survival) remain in force, and the owner has not approved companions, field skills or combat. Next build step after sign-off: the first playable prototype (greybox).

## What exists
| Area | State |
|---|---|
| Repository | Local git repo created 2026-12-10 (docs only, no game code). Pushed to the **public** GitHub repo `CupWare/call-the-wild` (created with the GitHub CLI). |
| Research | First pass done: competitors, Roblox policy, platform limits, IP landscape. See [MARKET_RESEARCH](docs/01_RESEARCH/MARKET_RESEARCH.md). |
| Game design | Full first proposal: [GDD](docs/02_GAME_DESIGN/GAME_DESIGN_DOCUMENT.md). All PROPOSED. |
| Size system | Log-normal model with percentile classes; 10M-roll simulation passes its self-check ([size_sim.py](tools/sim/size_sim.py)). |
| Economy | First-pass player simulation (3 play styles × 90 days). Numbers are placeholders until playtests. |
| Map | Ring Trail layout recommended over River Valley ([map](docs/02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md)). |
| Tech | Architecture proposed (Rojo + ProfileStore + service modules). Nothing built. |
| Roadmap | 9 phases, 80 tasks with IDs and dependencies ([backlog](docs/06_PRODUCTION/TASK_BACKLOG.md)). |

## Waiting on the owner
See [OPEN_QUESTIONS.md](docs/08_HANDOFF/OPEN_QUESTIONS.md). Top items: approve the core design (D-008 to D-020), the working title (trademark conflict flagged), team size and budget, and the Rojo workflow.

## Next
See [NEXT_ACTIONS.md](docs/08_HANDOFF/NEXT_ACTIONS.md).
