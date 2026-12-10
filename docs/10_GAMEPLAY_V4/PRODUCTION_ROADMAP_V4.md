# Production roadmap and budget V4 (PROPOSED; no spending is authorised until the owner approves)

**Rate card:** the ASSUMPTION card from [PRODUCTION_APPROVAL_PLAN](../08_HANDOFF/V3_2/PRODUCTION_APPROVAL_PLAN.md), for a Thailand-based team.

| Role | Day rate |
|---|---|
| Engineer | ฿5,000 |
| Designer/producer | ฿4,500 |
| Artist | ฿3,500 |
| Animator | ฿3,500 |
| VFX | ฿4,000 |
| UI | ฿3,500 |
| QA | ฿2,000 |

- USD is shown at ~฿14.3/$.
- These are person-days × rates, **not quotes**: get quotes before committing.
- **The old Stage 0.5 (฿61,500) is not reused.** It covered a collection-only greybox.

## A. Combat-and-capture micro prototype
| | Engineering | Design | Art | Animation | VFX | UI/UX | QA | Producer | **Total** |
|---|---|---|---|---|---|---|---|---|---|
| Person-days | 34 | 6 | 6 | 8 | 4 | 5 | 6 | — | **69** |
| THB | 170,000 | 27,000 | 21,000 | 28,000 | 16,000 | 17,500 | 12,000 | — | **฿291,500 (~$20.4k)** |

**With 25% contingency:** ~฿364k (~$25.5k).

**Engineering breakdown (person-days):**

| Item | Days |
|---|---|
| Generation, hidden traits and inspection | 3 |
| Temperament AI (3 behaviours) | 5 |
| Capture, relics and crafting | 4 |
| Combat (auto-attack, special, dodge, targeting, telegraphs) | 8 |
| Boss | 3 |
| Sanctuary and income | 2 |
| Mock compare | 1 |
| Mobile HUD | 3 |
| Security and rate limits | 2 |
| Telemetry | 1 |
| Fixes | 2 |

**Roles:**
- 1 senior Roblox engineer + 1 engineer (part-time);
- 1 artist/animator (low-poly rigs for 3 species and the player deploy/dodge animations);
- 1 VFX/UI generalist;
- a designer/QA lead;
- 12-16 playtesters on real phones and PCs.

**Timeline:** ~6-7 weeks.

**Main risks:**
1. Combat feel on mobile (the biggest unknown).
2. Server AI cost with 40 creatures.
3. Animation time is underestimated: the 3 rigs need ~20 clips.
4. The IP check on deployment could take longer than the build.

**Excluded:** see [PROTOTYPE_SCOPE_V4 §4](PROTOTYPE_SCOPE_V4.md#4-not-in-the-prototype).

## B. Complete playable vertical slice (Meadow, launch quality)
| | Engineering | Design | Art | Animation | VFX | UI/UX | QA | Producer | **Total** |
|---|---|---|---|---|---|---|---|---|---|
| Person-days | 120 | 25 | 35 | 30 | 15 | 20 | 20 | 15 | **280** |
| THB | 600,000 | 112,500 | 122,500 | 105,000 | 60,000 | 70,000 | 40,000 | 67,500 | **฿1,177,500 (~$82k)** |

**With 25% contingency:** ~฿1.47M (~$103k).

**Scope:**
- 4 Meadow species with all temperaments;
- 4 relic grades and crafting;
- 3 enemy archetypes, an Elite, and the Meadow Colossus world boss;
- persistence (ProfileStore), mint records, inspection, sanctuary with growth/offline/archive;
- same-server trading, onboarding, mobile and PC polish, analytics;
- a closed test with 50-100 players.

**Timeline:** ~4-5 months with 5-6 people.

**Risks:**
- Content cost per species (rig, 10+ clips, VFX).
- Data safety in trades.
- Balancing captures against supply (new economy sim needed).

## C. Full launch production
| | Engineering | Design | Art | Animation | VFX | UI/UX | QA | Producer | **Total** |
|---|---|---|---|---|---|---|---|---|---|
| Person-days | 600 | 120 | 250 | 220 | 90 | 80 | 100 | 60 | **1,520** |
| THB | 3.00M | 540k | 875k | 770k | 360k | 280k | 200k | 270k | **฿6.30M (~$440k)** |

**With 25% contingency:** ~฿7.87M (~$550k). Includes A and B.

**Scope:**
- 3 biomes, 12 species, 6 relic grades;
- Elites, a world boss and 2 Guardians;
- migration capture events, Research, archive;
- the cosmetic store and season pass, live-ops tooling;
- the IP freedom-to-operate review (legal fees **not** included; VERIFY a quote).

**Timeline:** ~12-15 months with 8-10 people.

**Comparison:** the collection-only Balanced plan was ~868 person-days (~฿3.5M), so V4 is **~1.75×**. Most of the increase is animation, VFX, AI and combat engineering.

**Risks:** scope creep, animation throughput, combat balance across the 12 species, exploit pressure on trades and captures, and IP.

## Gates
| Gate | Evidence needed | Decision |
|---|---|---|
| After A | The pass signals in [PROTOTYPE_SCOPE_V4 §3](PROTOTYPE_SCOPE_V4.md#3-tests-and-evidence-kept-separate); the IP review's first opinion | Go to B / change / stop |
| After B | D1 and D7 from the closed test, capture/combat telemetry, trade safety | Go to C / change / stop |
| During C | Monthly scope review against this table | Cut list ready (Guardian 2, Dunes, season pass) |
