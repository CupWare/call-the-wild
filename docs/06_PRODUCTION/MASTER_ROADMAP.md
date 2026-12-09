# Master roadmap

Status: **PROPOSED**. No fixed dates: effort first, calendar depends on team size (open question Q-03). Task details: [TASK_BACKLOG](TASK_BACKLOG.md). Milestone gates: [MILESTONES](MILESTONES.md). Dependency graph: [DEVELOPMENT_DEPENDENCIES](../../diagrams/DEVELOPMENT_DEPENDENCIES.md).

## Change from the suggested structure
We added a **greybox feel test (CTW-0013) inside Phase 1**: a throwaway 3-day Studio prototype of a herd + hold-to-call, before investing in architecture. Reason: the migration mechanic is the riskiest assumption (A-01, A-04) and is cheap to test early. Everything else follows the owner's 9-phase structure.

## Phase overview
| Phase | Objective | Tasks | Dev-days | Art-days | Calendar (1 dev + 1 artist full-time) | Calendar (both half-time) |
|---|---|---|---|---|---|---|
| 0 Research & validation | Know the market, risks, feasibility | 0001-0009 | (done) + lawyer | 0 | done + 2-4 wk for legal | same |
| 1 Game design | Approved GDD v1.0, feel-tested hook | 0010-0019 | 4 | 5 | 2-3 wk | 4-5 wk |
| 2 Technical foundation | Data, generation, remotes, CI | 0020-0029 | 13 | 0 (art continues 0016/0040) | 3 wk | 6 wk |
| 3 Core prototype | One creature, migrations, sanctuary, income | 0030-0043 | 18.5 | 13 | 4-5 wk | 9 wk |
| 4 MVP | 12 species, trading, progression, map, tutorial | 0044-0061 | 30.5 | 44 | 8-10 wk (art-bound) | 16-20 wk |
| 5 Alpha | Fun, balance, exploits, performance | 0062-0067 | 14 + 2 wk test | fixes | 4 wk | 6-8 wk |
| 6 Beta / soft launch | Monetization, Select eligibility, KPIs | 0068-0072 | 7.5 + 2-4 wk live | small | 4-6 wk | 6-8 wk |
| 7 Global launch | Marketing, launch content, monitoring | 0073-0077 | 7 | 8 | 3 wk | 5 wk |
| 8 Live ops | Weekly/monthly content | 0078-0080+ | ongoing | ongoing | ongoing | ongoing |
| **Total to launch** | | | **~95 dev-days** | **~70 art-days** | **~6-7 months** | **~11-13 months** |

Calendar assumes ~4.5 productive days per week and a 20% buffer is **not** yet included. Add it once the team is confirmed.

## Critical path
Design approval (0010) → foundation (0020-0028) → herd + claims (0030-0033) → prototype playtest (0039) → trading with journal (0050-0052) → MVP sign-off (0059) → alpha → soft launch. **Art (12 species + map) is the longest track in Phase 4**; start concept art (0016) and the first creature (0040) during Phase 2.

## What can run in parallel
- Art: concepts → rigs → species, independent of code once rig specs are frozen (0043).
- Code: DataService, SizeMath, Config, Net can be built simultaneously in Phase 2.
- Owner/legal: trademark and FTO (0007, 0008) in parallel with everything; must finish before Phase 7 marketing.

## Approvals required
| Gate | Approver | What |
|---|---|---|
| End Phase 1 | Owner | GDD v1.0, title, economy v2 |
| End Phase 3 | Owner | Prototype is fun (playtest report) |
| End Phase 4 | Owner | MVP feature-complete |
| End Phase 5 | Owner | Alpha KPIs and exploit/perf sign-off |
| End Phase 6 | Owner | Soft-launch go/no-go |
| Before Phase 7 marketing | Owner + lawyer | Title/trademark cleared |
