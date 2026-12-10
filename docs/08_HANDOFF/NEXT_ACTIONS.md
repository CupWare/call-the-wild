# Next actions

_Updated 2026-12-11 (V4.2.2)._

> **V4.0:** the owner approved the new direction (creature collection + action adventure + combat + capture + sanctuary + trading). It's logged as D-026 (amends D-001) and D-027 (supersedes D-005). Every V4, V4.1 and V4.2 system and number is PROPOSED, including the trait probabilities, size formula, capture deployment and budgets. No game code exists yet. V4.2 trait validation: [TRAIT_RARITY_VALIDATION_V4_2](../10_GAMEPLAY_V4/TRAIT_RARITY_VALIDATION_V4_2.md); final corrections: [TRAIT_VALIDATION_V4_2_1](../10_GAMEPLAY_V4/TRAIT_VALIDATION_V4_2_1.md). **Design documentation stops here.**

## For the owner: the only decisions needed now
**Answer V4-01…V4-05 in [OWNER_DECISIONS_V4](../10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md)** (~20 minutes): prototype budget, capture deployment method (IP), size perk formula, the trait system (V4.1: visual and hidden traits, six tiers, table C), and migration's role.

The V4 approvals resolve or supersede A-01, A-02, A-03 and A-05 below. A-04 is folded into V4-03.

### Previous immediate list (V3.2.2), kept for reference
[CONSOLIDATED_OWNER_APPROVALS](V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md) stays the interface for A-06…A-30.

These were the five immediate decisions before V4 (details in [§1 of the sheet](V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md#1-core-direction-answer-these-five-first-20-minutes)):

| ID | Decision |
|---|---|
| A-01 | Amend D-001 so creatures can accompany the player as non-controlled companions: never playable, fighting or working (*resolved by D-026, which also allows fighting*) |
| A-02 | Confirm D-005: no combat for launch (*superseded: the owner approved combat, D-027*) |
| A-03 | Choose the product scope to prototype (recommended: B, D-plus) |
| A-04 | Size model: one σ 0.20, store the raw z, directional "Among the largest/smallest X%" text |
| A-05 | Fund the Stage 0.5 Micro Greybox only (14 person-days, ~฿61.5k; ~฿77k with contingency) |

Superseded by V4 (see above). The latest corrections are in [V3_2_2/FINAL_CONSISTENCY_REPORT](V3_2_2/FINAL_CONSISTENCY_REPORT.md).

## Next milestone: a playable Roblox build
Design documentation is finished ([V4.2.2 review](../10_GAMEPLAY_V4/FINAL_TECHNICAL_REVIEW_V4_2_2.md)). The build starts only after **V4-01** (budget, or the owner's OK for a Claude-built prototype). Capture also needs **V4-02**. **No spending is authorised.**

Build order (owner priority), task IDs in the [backlog](../06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype):
1. Creature spawning, individual size, visual trait: CTW-0082…0086, 0088.
2. Secure capture: CTW-0091.
3. Sealed inventory: CTW-0101.
4. First-inspection hidden trait: CTW-0093.
5. Mobile companion combat: CTW-0087, 0089, 0090, 0097.
6. Sanctuary income: CTW-0094.
7. Then the team, boss, telemetry, exploit pass and device playtest.

## After V4-01…V4-05: the combat-and-capture micro prototype (history: earlier wording)
See [PROTOTYPE_SCOPE_V4](../10_GAMEPLAY_V4/PROTOTYPE_SCOPE_V4.md). The exact build tasks are [CTW-0082…CTW-0100](../06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype) in four milestones: walk and fight, capture and inspect, home and boss, test. V4-01 gates all of them; V4-02 gates capture (CTW-0091). The V3.2.2 Stage 0.5 checklist ([§10](V3_2_2/FINAL_CONSISTENCY_REPORT.md#10-stage-05-implementation-checklist)) is superseded; it's kept as history.

## Other owner items (not blocking the prototype)
1. **CTW-0012**: tell us team size, hours per week and budget.
2. **CTW-0007**: start a trademark search for the title (and alternatives) and the 12 creature names.
3. Optional: share the [handoff](HANDOFF_FOR_CHATGPT.md) with ChatGPT for an independent review.

## History: older decision lists (do not answer separately)
Kept for reference only. Their open items are merged, with their origin, into the consolidated sheet ([§6 duplicates map](V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md#6-duplicate-and-withdrawn-questions-kept-for-history)).
- V3.2: B-01…B-10 in [PRODUCTION_APPROVAL_PLAN §6](V3_2/PRODUCTION_APPROVAL_PLAN.md#6-owner-decisions-for-v32).
- V3.1: F-01…F-13 in [OWNER_FINAL_DECISIONS](V3_1/OWNER_FINAL_DECISIONS.md).
- V3: OD3-01…OD3-14 in [OWNER_DECISIONS_V3](OWNER_DECISIONS_V3.md) (first tasks V3-01…V3-08 in [§4](OWNER_DECISIONS_V3.md#4-first-tasks-after-approval)).
- v2: OD-01…OD-14 in [OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md) (tasks T-01…T-10 in [§3](OWNER_DECISIONS_V2.md#3-first-10-tasks-after-approval)); the review is [INDEPENDENT_REVIEW_V2](INDEPENDENT_REVIEW_V2.md).
- v1: CTW-0010 (D-008…D-021 in the [decision log](../00_FOUNDATION/DECISION_LOG.md)), the [open questions](OPEN_QUESTIONS.md), the [concept gallery](../04_UX_AND_ART/CONCEPT_GALLERY.md) review, and the v1 task plan in [TASK_BACKLOG](../06_PRODUCTION/TASK_BACKLOG.md). Once A-05 is approved, the Stage 0.5 → Stage 1 sequence replaces the v1 plan.
