# Current state

_Last updated: 2026-12-10 by Claude (V4.1 trait rarity system)_

## Phase
**Phase 0 (Research & validation) → Phase 1 (Game design), first proposal delivered.** Waiting on owner review of the PROPOSED design, the v2 review ([OWNER_DECISIONS_V2](docs/08_HANDOFF/OWNER_DECISIONS_V2.md)) the **v3 direction review** ([OWNER_DECISIONS_V3](docs/08_HANDOFF/OWNER_DECISIONS_V3.md)) and the **V3.1 final audit** ([OWNER_FINAL_DECISIONS](docs/08_HANDOFF/V3_1/OWNER_FINAL_DECISIONS.md), which supersedes V3 where IDs overlap). V3.1 recommends Scope B (team of 3 companions, species signatures, size-gate tiers, no combat) with the Balanced budget; v3 recommended companions with size-gated field skills and no combat at launch. **None of this is approved:** D-001 (creatures are collectibles, not fighters or workers) and D-005 (no combat or survival) remain in force, and the owner has not approved companions, field skills or combat. Next build step after sign-off: the first playable prototype (greybox).

**V4.1 (newest): trait rarity system.** [TRAIT_RARITY_SYSTEM_V4_1](docs/10_GAMEPLAY_V4/TRAIT_RARITY_SYSTEM_V4_1.md), PROPOSED:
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
| Economy | V3.2 event-level simulation (3 play styles × 180 days × 100 runs, 25 scenarios) in `tools/sim/v3_2/`. Behaviour inputs are assumptions until the alpha. |
| Map | Ring Trail layout recommended over River Valley ([map](docs/02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md)). |
| Tech | Architecture proposed (Rojo + ProfileStore + service modules). Nothing built. |
| Roadmap | 9 phases, 80 tasks with IDs and dependencies ([backlog](docs/06_PRODUCTION/TASK_BACKLOG.md)). |

## Waiting on the owner
See [OPEN_QUESTIONS.md](docs/08_HANDOFF/OPEN_QUESTIONS.md). Top items: approve the core design (D-008 to D-020), the working title (trademark conflict flagged), team size and budget, and the Rojo workflow.

## Next
See [NEXT_ACTIONS.md](docs/08_HANDOFF/NEXT_ACTIONS.md).
