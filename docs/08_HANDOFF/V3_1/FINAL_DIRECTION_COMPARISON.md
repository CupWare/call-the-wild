# Final direction comparison (V3.1)

**Status: PROPOSED, not approved.** D-001 (creatures are collectibles, not playable characters, fighters or workers) and D-005 (no survival, combat, crafting or workers) are **APPROVED and in force**. Every scope below that adds companions needs D-001 amended; Scope C also needs D-005 changed. The owner has approved neither.

**Labels:**
- **FACT**: sourced in [SOURCES](../../07_REFERENCES/SOURCES.md).
- **ASSUMPTION**: our estimate.
- **OPINION**: a design judgment.

Scores are **not market data.**

## 1. The owner's objective, and what changes from V3
The priorities, in order:
1. Maximum realistic commercial potential.
2. Broad popularity.
3. Creature-collection appeal.
4. Social and trading economy.
5. Retention.
6. Quality.
7. Original IP.
8. An investment justified by the opportunity.

The budget is **not** limited to a solo developer.

**V3 recommended D-scoped and scored it 2/5 for Palworld-audience appeal, against 4/5 for full D.** That gap was real:
- With one companion and four generic verbs, the creature *does* little and the player has no team to build.
- Palworld's draw: a team of creatures that are visibly useful, big set-piece encounters, a base that comes alive. V3 delivered almost none of that.

**V3.1's question:** how much of that appeal can be added *without* combat or workers, and is the rest worth the cost?

## 2. The three production scopes
| | **Scope A: D-scoped** (V3) | **Scope B: D-plus** (new) | **Scope C: Premium creature adventure** |
|---|---|---|---|
| Companions | 1 follows you | **Expedition team of 3**: 1 visible lead + 2 pack members who appear when their skill is used | Team of 3-4 with roles; all visible in combat |
| Abilities | 4 generic verbs | 4 verbs + **a signature ability per species** (12, environmental and social) | Verbs + signatures + combat moves (3-4 per species), stats |
| Size | Access gates | Access gates in 3 tiers (15% / 1% / 0.1%), assist rule | Gates + (risk) size stats in combat |
| Exploration | 8 nodes per biome | 15 nodes + 6 dens + paths per biome; biomes +61% area ([map](MAP_REVISION.md)) | Larger zones, dungeons/caves |
| Co-op | 1-2 Wild Trials | 3 Wild Trials + a weekly **Ancient Visit** (non-combat giant set-piece, VFX-heavy) | Co-op boss fights |
| Sanctuary | Display, income | Display, income, **habitat interactions** (friend pairs, signature effects at home) | + base defence or crafting pressure (conflicts with D-005) |
| Progression | Kinship (cosmetic) | Kinship (cosmetic) + Journal mastery per species | Levels, stats, gear-like items |
| Combat | None | **None** (D-005 kept) | Optional tactical PvE |
| Approved-decision changes | D-001 | D-001 | D-001 **and** D-005 |

## 3. Scored comparison (1-5, 5 = best; OPINION with the reasoning in §4)
| Criterion | A | B | C |
|---|---|---|---|
| Audience appeal (overall) | 3 | 4 | 5 |
| Pokémon-audience appeal | 3 | 4 | 5 |
| Palworld-audience appeal | 2 | **3** | 4 |
| Grow a Garden / collect-and-earn appeal | 4 | 4 | 3 |
| Revenue potential | 3 | 4 | 5 |
| First-session engagement | 3 | 4 | 4 |
| D1 retention potential | 3 | 4 | 4 |
| D7 retention potential | 3 | 4 | 4 |
| D28 retention potential | 2 | 4 | 4 |
| Trading demand | 3 | **5** | 3 |
| Social engagement | 3 | 4 | 4 |
| Viral potential | 3 | 4 | 5 |
| Development cost (5 = cheap) | 5 | 3 | 1 |
| Live-ops cost (5 = cheap) | 4 | 3 | 1 |
| Mobile performance (5 = safe) | 5 | 4 | 2 |
| IP risk (5 = low) | 4 | 4 | 2 |

**Why trading scores B highest:**
- B makes players want *specific* creatures for team composition: verb coverage, size gates and signatures. Each biome is missing one verb among its native species, so players must trade across biomes ([COMPANION_SYSTEM_V3_1 §5](COMPANION_SYSTEM_V3_1.md#5-ability-mapping-for-all-12-mvp-species)).
- In C, combat stats tend to concentrate demand on a few "meta" creatures. That *narrows* trading and erodes size and coat value (OPINION, common in stat-based collectors).

## 4. Risk-adjusted opportunity (explicit model, all inputs ASSUMPTIONS)
Opportunity is computed as **Ceiling × P(ship at quality) × P(market fit)**:
- **Ceiling** is relative upside if it works (A = 1.0).
- **P(ship)** is the chance the team ships the scope at quality within plan.
- **P(market fit)** is the chance that a shipped game finds a sustained audience.

| Scope | Ceiling | P(ship), balanced budget | P(market fit) | **Risk-adjusted value** | Production cost index ([budgets](PRODUCTION_BUDGETS.md)) | Value per cost |
|---|---|---|---|---|---|---|
| A | 1.0 | 0.75 | 0.25 | 0.19 | 1.0 | **0.19** |
| B | 1.6 | 0.60 | 0.30 | **0.29** | 2.0 | 0.14 |
| C | 2.2 | 0.35 | 0.28 | 0.22 | ≥3.9 (Premium budget + combat work) | ≤0.05 |

Why the inputs:
- C's ceiling is highest: combat is the genre's strongest pull (F5: Palworld 40M+ players).
- C's ship odds are lowest: combat balance, AI, netcode, animation volume, and mobile performance with up to 32 creatures fighting.
- C's market-fit odds don't rise with its ceiling, for three reasons:
  - Off-brand Pokémon-likes are a crowded space on Roblox (S52).
  - The one catch-and-tame game we checked faded fast (S50).
  - Combat moves value from rarity to stats.

**Ranking 1: best risk-adjusted investment**
- **B** (0.29) is ahead of C (0.22), which is ahead of A (0.19).
- On value per unit of cost, A leads (0.19), but A's absolute upside is the lowest and it misses the owner's audience goals.
- The owner has said cost is not the constraint, so expected value is the deciding metric.

**Ranking 2: highest theoretical commercial ceiling**
- **C** (2.2) is ahead of B (1.6), which is ahead of A (1.0).

**If the owner funds the premium budget:**
- P(ship) rises to about 0.50 for C and 0.70 for B. C becomes 2.2 × 0.50 × 0.28 = **0.31**, and B becomes 1.6 × 0.70 × 0.30 = **0.34**. B still leads.
- C overtakes B only if its ceiling is at least ~2.45 or its market-fit odds at least ~0.31. Those are plausible but unproven.
- That is why the recommendation keeps C as a **later, evidence-gated phase**, not the launch scope.

## 5. How close each scope gets to each audience (OPINION)
| Audience wants… | A | B | C |
|---|---|---|---|
| Pokémon: discover, collect a set, a favourite that comes along, a team | Partly (1 companion) | **Mostly**: team, signatures, Journal sets, no battles | Fully, incl. battles (highest IP proximity) |
| Palworld: creatures that visibly *do things*, team synergy, big encounters, a living base | Little | **About half**: utility, synergy, Ancient Visits, a sanctuary that reacts; no combat, workers or crafting | Most, minus workers and crafting (D-005) |
| Grow a Garden / Steal-style: rare drops, sizes, passive income, show-off, trading | Strong | **Strong** | Weaker (stats overshadow rarity) |

**B is honest about its gap:** a Palworld player who wants fighting and base automation will not get it. B offers the part of that appeal that doesn't need either: creatures that are useful and spectacular, and that the player is proud of.

## 6. Recommendation
**Build Scope B (D-plus) with the Balanced production budget**, subject to owner approval of the D-001 amendment.
- Keep D-005 for launch.
- Design the ability and team systems so that **a later optional PvE challenge mode** (Scope C elements) could be added. That would require a D-005 change, counsel review and launch telemetry, as a separate decision.

**What would change this:**
- **Fall back to A** if the prototype shows that team play and signatures don't lift session length and return rates over a single companion.
- **Plan the C phase** if the closed alpha shows high team usage and players explicitly asking for challenge.
