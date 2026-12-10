# Owner final decisions (V3.1)

**Status: waiting on the owner. Nothing in this file is approved.**
- The "Recommendation" column is Claude's advice, not a decision.
- Approved decisions stay in force until the owner changes them through the [decision log](../../00_FOUNDATION/DECISION_LOG.md):
  - **D-001:** creatures are collectibles, not playable characters, fighters or workers.
  - **D-005:** no survival, combat, crafting or workers.
- This list supersedes [OWNER_DECISIONS_V3](../OWNER_DECISIONS_V3.md) where the IDs overlap (mapping in the last column); the V3 file is kept as history.

**Status key:**
- **APPROVED:** in the decision log, in force.
- **PROPOSED AMENDMENT:** would change an approved decision.
- **NEW RECOMMENDATION:** new proposal.
- **AWAITING:** needs an owner answer before work can start.

| ID | Decision needed | Type | Recommendation (not a decision) | Evidence | Replaces |
|---|---|---|---|---|---|
| **F-01** | Amend D-001 so creatures can accompany the player as **non-controlled companions** (follow, use field verbs and signatures), still never playable, fighting or working | PROPOSED AMENDMENT | Recommend approving | [COMPANION_SYSTEM_V3_1](COMPANION_SYSTEM_V3_1.md), [comparison](FINAL_DIRECTION_COMPARISON.md) | OD3-01 |
| **F-02** | Keep D-005 (no combat) for launch; revisit optional PvE only with alpha data, counsel review and a separate decision | APPROVED rule; confirm | Recommend keeping | [comparison §4](FINAL_DIRECTION_COMPARISON.md#4-risk-adjusted-opportunity-explicit-model-all-inputs-assumptions) | OD3-02 |
| **F-03** | Production scope: A (D-scoped), **B (D-plus)** or C (premium adventure with combat) | AWAITING | **B** | Risk-adjusted value B 0.29 > C 0.22 > A 0.19 (assumptions stated) | OD3-03 |
| **F-04** | Budget: Lean, **Balanced** or Premium | AWAITING | **Balanced** (~835 person-days; $238k USD card or ฿3.39M THB card; ASSUMPTION rates), released phase by phase | [PRODUCTION_BUDGETS](PRODUCTION_BUDGETS.md) | — |
| **F-05** | Sanctuary size: approved 6..30 spots (+6 pass) vs proposed 24 + 5 zones × 4 = 44; displayed per server 240 → 352 | PROPOSED AMENDMENT | Approve 44 **only after** a performance test of 352-400 displayed creatures on a low-end phone | [DATA_MODEL_V3_1 §2](DATA_MODEL_V3_1.md#2-numbers-audit-values-that-disagree-across-the-repo) | — |
| **F-06** | Economy package: **training off**, Kinship cosmetic only, **24 h vault**, offline 30% for 12 h (remove Long Rest), companion income rule **R1 "Out exploring"** | PROPOSED AMENDMENT | Recommend approving as a package | [ECONOMY_FINAL_AUDIT](ECONOMY_FINAL_AUDIT.md) | OD3-08, OD3-09, OD3-13 |
| **F-07** | Leader **Pledge** (replaces Trust) and the 5 migration windows | PROPOSED AMENDMENT | Approve for the prototype; alpha must measure pledge rate (Leaders unclaimed in ~53% of herds in the model) | [SIZE_AND_SUPPLY_AUDIT §3, §5](SIZE_AND_SUPPLY_AUDIT.md) | OD3-04, OD3-05 |
| **F-08** | Post-cap coin sink: (a) Journal Mastery, (b) habitat 21-30, (c) zones every 15 days | AWAITING | (a) + (c); re-run the economy sim before approving | [ECONOMY_FINAL_AUDIT §3](ECONOMY_FINAL_AUDIT.md#3-unresolved-problems-not-hidden) | — |
| **F-09** | Coat income: keep approved ×1/2/5/15, or compress to ×1/1.3/1.6/2 (used in the V3/V3.1 sims) | PROPOSED AMENDMENT | Compress (an Aurora at ×15 dominates every display and trade) | [ECONOMY_REVIEW_V2](../ECONOMY_REVIEW_V2.md) | — |
| **F-10** | Expedition team of 3 (1 lead + 2 pack), 12 signatures as mapped, 3 size-gate tiers + 2 Legend sites, Assist rule. Also: should the Welcome Stray be a Sniff variant (Sniff has no Common)? | NEW RECOMMENDATION | Approve the team, signatures and gates. Stray: yes | [COMPANION_SYSTEM_V3_1 §1, §3, §5](COMPANION_SYSTEM_V3_1.md) | OD3-12 |
| **F-11** | Map revision: biomes extended to r 610, 45 skill nodes (20% gated), dens, trailheads, Wild Trial sites, paths | NEW RECOMMENDATION | Approve; then regenerate the concept art | [MAP_REVISION](MAP_REVISION.md) | — |
| **F-12** | Legal: trademark search (title, species names), patent freedom-to-operate review of companion, capture-like and gate mechanics, counsel review of minors' testing and monetisation | AWAITING | Commission **before** the alpha; budget separately | [IP_DISTINCTIVENESS_V3](../IP_DISTINCTIVENESS_V3.md), [test plan §4](PROTOTYPE_TEST_PLAN.md#4-testing-with-minors-consent-privacy-safety) | OD3-10, OD3-11 |
| **F-13** | Build the smallest prototype (~60 person-days) with team-vs-single A/B and the go/no-go criteria | AWAITING | Approve. It's the first spend and the cheapest way to test the direction | [PROTOTYPE_TEST_PLAN](PROTOTYPE_TEST_PLAN.md) | OD3-14 |

**Order:** F-01, F-02 and F-03 first (they decide everything else). F-13 can start once those three are answered.

**After approval:** log each decision (D-026 onward) and update DATA_MODEL, ECONOMY, SANCTUARY_SYSTEM, CREATURE_SYSTEM, MAP_AND_WORLD_DESIGN, CORE_GAMEPLAY_LOOP, the roadmap and the backlog.

**Still unresolved (not hidden):**
- Pledge participation (F-07).
- Post-cap sink (F-08).
- Display performance at 352+ creatures (F-05).
- Sniff has no Common species (F-10).
- Legal clearance: **none is claimed**.
- All scores, rates and probabilities of success are assumptions.
