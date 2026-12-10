# Owner decisions V4

**Already approved by the owner (V4.0 brief, 2026-12-10):**
- **D-026:** creatures may accompany the player and fight alongside them.
- **D-027:** combat, capture with consumable relics, and relic crafting are allowed.

These resolve consolidated-sheet items **A-01** (amend D-001) and **A-02** (confirm no combat, now superseded) and replace **A-03** (scope). **A-05** (Stage 0.5 spend) is superseded by V4-01.

**Everything below is PROPOSED, including the prototype budget.** Latest corrections: [V4.2.2 review](FINAL_TECHNICAL_REVIEW_V4_2_2.md) (earlier: [V4.2.1](TRAIT_VALIDATION_V4_2_1.md)). Next milestone: the first playable ([CTW-0082…0101](../06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype)). Answer with **Approve**, **Change: …** or **Reject**. Each approval becomes a decision-log entry (D-028 onward).

## Answer now (these block the prototype)
| ID | Decision | Recommendation | Why | Blocks |
|---|---|---|---|---|
| **V4-01** | Budget for the combat-and-capture micro prototype | **Approve ฿291,500** (~฿364k with contingency), 69 person-days, ~6-7 weeks | Tests the whole new loop on real phones before the ~฿1.2M vertical slice ([roadmap A](PRODUCTION_ROADMAP_V4.md#a-combat-and-capture-micro-prototype)) | Everything |
| **V4-02** | Capture deployment method | **Planted** relic for the prototype; commission an IP freedom-to-operate review before any thrown version | A thrown capture item is the mechanic in Nintendo's JP 7545191 (IP-04) ([capture §7](WILDBIND_CAPTURE_SYSTEM_V4.md#7-ip-and-originality)) | Capture build |
| **V4-03** | Size perk formula | **C: class steps** (Normal 1.00; Small/Large 1.08; Tiny/Huge 1.18; Pocket/Colossal 1.25; Microscopic/Titanic 1.30). Includes A-04 (size model) | Formula A gives a muddy +4% to most creatures, and its headline values are 1-in-10M rolls ([size §1](SIZE_AND_ABILITY_SCALING_V4.md#1-the-perk-value-m-one-number-per-creature-from-its-stored-z)) | Combat tuning |
| **V4-04** | Trait system (updated in V4.1) | **Visual** traits rolled at spawn (one weighted draw, 4.69% of spawns, V4.2.1); **hidden** traits generated at the first owner inspection, one per creature; six tiers with **table C** (Mythical 0.05%); table stamped at capture; save-then-show | Your V4.1 brief; table C keeps Mythical rare for active players ([V4.1](TRAIT_RARITY_SYSTEM_V4_1.md#4-probabilities-three-tier-tables-compared-hidden-traits-from-the-sim)) | Generation |
| **V4-05** | Migration's role (D-003 is still APPROVED) | **Keep:** herds carry Docile/Curious creatures, and each player may calm-capture one per herd at +50% odds | Keeps the signature social hook alongside wild capture ([bosses §4](BOSS_AND_WORLD_EVENTS_V4.md#4-migration-events-d-003-approved-kept)) | Vertical slice |

## Answer before the vertical slice
| ID | Decision | Recommendation |
|---|---|---|
| V4-06 | Capture formula | Odds form with caps 95% / 60% / 35%, health factor 1 + 2(1−h)^1.5, condition cap ×2.0 |
| V4-07 | Guardian capture rule | B: a 20 s window, one attempt per eligible player, first success wins, guaranteed chests for everyone |
| V4-08 | Relics and Robux | No relic sold for Robux; cosmetic capture effects only |
| V4-09 | Combat caps and tiers | Tier stat 1.00-1.20; caps of damage ×1.5, DR 30%, CDR 35%, evasion 25% |
| V4-10 | Growth affects combat | Young 0.8 / Adult 1.0 / Elder 1.1; no XP levels |
| V4-11 | Capture priority tag | 30 s for the first damager or the calm approacher, shared with their party |
| V4-12 | Sealed trading | Allow trading uninspected creatures, with a server-guaranteed "Sealed" label |
| V4-13 | Temperament catalogue | The table in [CREATURE_TEMPERAMENT_V4 §2](CREATURE_TEMPERAMENT_V4.md#2-distribution-per-species-mvp-catalogue-assumption) |
| V4-14 | Trait catalogue and effects | The 20 hidden and 6 visual traits in [V4.1 §2-3](TRAIT_RARITY_SYSTEM_V4_1.md#2-hidden-trait-catalogue-proposed), with the [V4.2 changes](TRAIT_RARITY_VALIDATION_V4_2.md#9-final-proposed-trait-catalogue-v42) |
| V4-15 | Event and Guardian tier tables | Event: Epic+ ×2; Guardian: Rare floor, Mythical 2%; no boss-exclusive traits |
| V4-16 | Stacking rules (V4.2) | Add + soft caps; traits from the lead only; one control per special; 4 s control DR; bosses resist 75% ([V4.2 §6](TRAIT_RARITY_VALIDATION_V4_2.md#6-combined-attribute-stacking)) |
| V4-17 | Visual traits in the wild (V4.2) | Body effects in the wild, owner effects only when owned, no effect on capture odds ([V4.2 §7](TRAIT_RARITY_VALIDATION_V4_2.md#7-visual-traits-in-the-wild-one-consistent-rule)) |
| V4-18 | Economy ladder and income concentration (V4.2.1, updated V4.2.2) | Recommended for the prototype: keep the multipliers (option 0). Later options: lengthen the spot and habitat ladder; per-creature income cap; stored creatures earn a little; species-set bonus. V4.2.2 numbers: one traded maxed Legendary = 60% of its owner's income, a typical new catch adds ~0.35% ([V4.2.2 §6](FINAL_TECHNICAL_REVIEW_V4_2_2.md#6-passive-income-concentration)). Not needed for the first playable |

## Still open from the consolidated sheet
A-06…A-30 in [CONSOLIDATED_OWNER_APPROVALS](../08_HANDOFF/V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md) (rarity display, offline rate, storage, monetisation, legal) keep their status. V4 doesn't change them, except where the V4 docs name a replacement.
