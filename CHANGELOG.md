# Changelog

Format: date · author · task ID · change. Newest first.

## 2026-12-11 · Claude · V4.2.2 final technical review (all values PROPOSED; no spending authorised)
- New `docs/10_GAMEPLAY_V4/FINAL_TECHNICAL_REVIEW_V4_2_2.md` (the last documentation pass).
- `tools/sim/v4_2/economy_v4_2_1.py` rewritten:
  - sealed hidden traits, generated only at the first inspection, with inspection scenarios 100% / 83.6% / 46.5%;
  - per-creature growth (V3 hours x3), with the all-Elder upper bound reported separately;
  - real habitat match (82-89%) and zones;
  - concentration, trading, displayed vs stored, and alternatives computed but not applied.
- `tools/sim/v4_2/trait_validation.py`:
  - per-player rarity table (1b);
  - size class (1 in 10,000) vs exact size (1 in 12-13 million) from stored z, identical under formula C;
  - Elite Ridgehorn hard encounter at three dodge-skill levels (dodging labelled as a random stand-in);
  - Eternal Bond modelled as +9% damage and +9% health.
- Docs:
  - Eternal Bond narrowed to +9% damage and health;
  - "stamped at capture" clarified as table-only, never generation;
  - D-010 relabelled as history (trait axis replaced in proposal by V4-04);
  - "1-in-10-million builds" corrected;
  - V4-18 updated;
  - status docs now have one current summary, with older ones labelled history.
- TASK_BACKLOG: first-playable milestones reordered to the owner's priority; CTW-0101 sealed inventory added; capture no longer waits for combat.

## 2026-12-10 · Claude · V4.2.1 final simulation corrections (all values PROPOSED)
- New `docs/10_GAMEPLAY_V4/TRAIT_VALIDATION_V4_2_1.md`, covering:
  - the single-slot weighted visual draw (`roll_visual`); P(none) per species; 4.69% per spawn, 4.83% per capture; tests on all 12 species;
  - per-target Kindred marks;
  - Herdcaller as "one additional calm capture attempt per active hour", with eligibility, active time, cap 4 a day, 1 banked, and rejoin/AFK tests;
  - a matched-baseline, paired-seed build comparison with CIs and a Pareto front;
  - an economy check.
- `tools/sim/v4_2/trait_validation.py` rewritten for the above. V4.2's two Shove supports adding +30% damage were removed (no support verb adds damage), so the damage stack is +69%.
- New `tools/sim/v4_2/economy_v4_2_1.py` (ran). Findings:
  - the upgrade ladder is short on V3.2 prices;
  - one maxed Legendary would earn 70% of income but is ~3e-16 per capture;
  - coin-priced bench tiers wouldn't gate anything.

  Recommendations are in V4-18; none are applied.
- Docs fixed: V4.2 report (4.5% → 4.69%, Herdcaller wording, build table superseded), V4.1 trait doc, OWNER_DECISIONS (7.6% → 4.69%, V4-18), MASTER, status docs.
- `docs/06_PRODUCTION/TASK_BACKLOG.md`: V4 first playable tasks CTW-0082…CTW-0100 (PROPOSED, gated by V4-01/V4-02).
- Design documentation stops here. No game code.

## 2026-12-10 · Claude · V4.2 trait validation and status sync (all values PROPOSED)
- New `docs/10_GAMEPLAY_V4/TRAIT_RARITY_VALIDATION_V4_2.md`:
  - table C results at 30/90/180 days per play style, plus a partial-inspection scenario;
  - spawn-weighted visual odds (4.7%, not 7.6%) and per-species supply;
  - mechanical sims of Herdcaller, Echo, Kindred and Wildheart;
  - combined stacking; the body/owner rule for visual traits; catalogue review; risks; decisions V4-16 and V4-17.
- New sim `tools/sim/v4_2/trait_validation.py`. It ran, and its self-checks passed. Its first runs found:
  - Herdcaller +73% catches;
  - Echo wiping swarms;
  - Kindred winning 3 of 4 fights;
  - Wildheart +67%;
  - an 8 s control DR that punished cooldown reduction.

  All were fixed by rule changes; no traits were added or removed.
- Catalogue changes: Gentle Hands (relic refund instead of an overlapping capture bonus), Echo (primary target only), Kindred (40-power strikes, no extra control), Herdcaller (one per hour of active play), Wildheart (once per 30 min), Ironhide 1% → 4%. Stacking is now add + soft caps.
- `tools/sim/v4_1/trait_rarity.py`: the reading and sampler use table C (they quoted table B before), plus a note on the uneven visual-trait split.
- Status sync:
  - README, CURRENT_STATE, HANDOFF, NEXT_ACTIONS and DECISION_LOG now say D-026 and D-027 approve the broad direction and every detail is PROPOSED;
  - outdated "D-001/D-005 forbid combat" statements are marked superseded and kept as history.
- No game code.

## 2026-12-10 · Claude · V4.1 trait rarity system (all values PROPOSED)
- New `docs/10_GAMEPLAY_V4/TRAIT_RARITY_SYSTEM_V4_1.md`:
  - visual traits (spawn, visible) vs hidden traits (generated at the first owner inspection, write-once reveal record, save-then-show);
  - six tiers; 20 hidden and 6 visual traits;
  - tier tables A/B/C (C recommended), event and Guardian tables stamped at capture;
  - collectible dimensions; inspection reveal.
- New sim `tools/sim/v4_1/trait_rarity.py`: supply, ownership chance, species pools and power balance across six jobs. It ran and passed; the first catalogue draft failed the balance check and was retuned.
- Updated V4 docs (hidden-trait security, capture, architecture, trading, prototype, loop, temperament, master, owner decisions V4-04, V4-14, V4-15) and the handoff docs.

## 2026-12-10 · Claude · V4.0 master design evolution (direction APPROVED by owner; all systems PROPOSED)
- Decision log:
  - **D-026** amends D-001: companions fight alongside the player.
  - **D-027** supersedes D-005 and D-022: combat, capture with Wildbind Relics, and relic crafting.
  - CLAUDE.md non-negotiables updated to match.
- New `docs/10_GAMEPLAY_V4/`, 18 docs:
  - master design, loop, temperament;
  - visible and hidden traits with a threat model;
  - size roles, capture system, mobile and PC combat, battle balance;
  - bosses, trading, sanctuary integration, monetisation, map;
  - prototype, architecture, roadmap/budget, owner decisions.
- `docs/09_GAMEPLAY/CREATURE_TEMPERAMENT_SYSTEM.md` is a pointer to the V4 temperament doc.
- New sim `tools/sim/v4/v4_balance.py`: size perk formulas, capture tables, a combat duel model, relic supply and boss-capture fairness. It ran and its self-checks passed.
- New map `diagrams/MAP_TOPDOWN_V4.png`, drawn by `tools/map/draw_map_v4.py`.
- Updated: NEXT_ACTIONS (V4-01…V4-05 immediate), CURRENT_STATE, HANDOFF, README, the approval sheet header and IP-04.
- No game code.

## 2026-12-10 · Claude · V3.2.2 final technical consistency pass (PROPOSED, nothing approved)
- New: `docs/08_HANDOFF/V3_2_2/FINAL_CONSISTENCY_REPORT.md`.
- New code in `tools/sim/v3_2_2/`:
  - `rarity.py`: an exact mint event that includes P(Normal) = 0.70, the attribute rarity index, and a frozen, checksummed mint record;
  - `economy.py`: a team drawn from displayed creatures and pinned, one guarded `give()`, an explicit filter state, archive cap 5,000 with a storage decision, active and offline coins tracked separately, offline at 10/20/30%, and unit tests.
- `tools/sim/v3_2/migration.py` also writes `supply_bags_prov.json` (herd id, Grand flag, source, pledgers at the draw, low-population factor, actual table). The existing outputs are byte-identical.
- NEXT_ACTIONS now uses the consolidated sheet only (A-01…A-05 immediate; older lists kept as history).
- Sheet rows A-06, A-10, A-14 (now 20%) and A-16 updated.
- The V3.2.1 docs got correction pointers.

## 2026-12-10 · Claude · V3.2.1 consistency and gameplay audit (PROPOSED, no approved decision changed)
- New folder `docs/08_HANDOFF/V3_2_1/` with 7 docs:
  - SIZE_RARITY_CORRECTIONS, COMPANION_ECONOMY_MODEL, CREATURE_SINK_AND_STORAGE, OFFLINE_INCOME_MODEL, GROWTH_PROGRESSION_REVIEW, PROTOTYPE_SCOPE_REVIEW;
  - CONSOLIDATED_OWNER_APPROVALS: one sheet, A-01…A-30, merging the D, OD, OD3, F and B lists.
- New code in `tools/sim/v3_2_1/`:
  - `rarity.py`: the shared rarity module, with mint odds per source, a collectible index and directional size text, plus self-tests;
  - `economy.py`: extends the unchanged V3.2 model with Out Exploring, Sanctuary Research donation, an archive, offline-allowance modes, a time-only vault and growth multipliers.
- Corrections:
  - the trait total is 10.33%, not 7.83% (config note fixed and asserted);
  - the rarity score ignored the named species, the source and the trait (ART-24's "1 in 888,800");
  - the V3.2 offline 8 h applied per gap (Regular 12.8 h/day);
  - the vault compared the whole wallet;
  - the companion rule simulated was the rejected V3 one.
- New asset `assets/concepts/ui/ART-24b_inspection_card_corrected.png` (ART-24 kept).
- Correction pointers added to CREATURE_SYSTEM, UI_UX_DESIGN, CONCEPT_GALLERY and BALANCE_CONFIGURATION_V3_2.
- Updated CURRENT_STATE, HANDOFF_FOR_CHATGPT, NEXT_ACTIONS and README.

## 2026-12-10 · Claude · V3.2 balance integrity and production readiness (PROPOSED, no approved decision changed)
- New folder `docs/08_HANDOFF/V3_2/` with 8 docs:
  - BALANCE_CONFIGURATION_V3_2: one canonical (PROPOSED) table of 36 parameters, generated from `tools/sim/v3_2/balance_config.py`;
  - TRACKING_STATE_MODEL, SIZE_RARITY_FINAL, ECONOMY_SIMULATION_V3_2, MIGRATION_VALIDATION;
  - CREATURE_COLLECTION_AND_TRADING, PROTOTYPE_REVISED, PRODUCTION_APPROVAL_PLAN (owner decisions B-01…B-10).
- New sims in `tools/sim/v3_2/` (all read the config; `run_all.py` rebuilds every output). V1-V3.1 docs, sims and outputs are unchanged.
- Corrections to V3.1:
  - Tracking charges per day were overcounted (Regular 8.0 → 5.6 trails a day); supply is 14.6 creatures per DAU per day, not 15.3.
  - The Grand Leader low-population rule had no effect; now scaled by pledgers at the draw.
  - The V3.1 vault discarded active-play income (Regular 14%); the V3.1 economy auto-released creatures silently.
  - Growth now happens only while displayed.
- Updated CURRENT_STATE, HANDOFF_FOR_CHATGPT, NEXT_ACTIONS and README.

## 2026-12-10 · Claude · V3.1 final design audit (PROPOSED, no approved decision changed)
- Approval status fixed in OWNER_DECISIONS_V3, DECISION_LOG (a "proposed amendments, not approved" section), HANDOFF_FOR_CHATGPT (§0 status key), CURRENT_STATE, NEXT_ACTIONS and README. D-001 and D-005 remain in force.
- New folder `docs/08_HANDOFF/V3_1/` with 10 docs:
  - FINAL_DIRECTION_COMPARISON: Scopes A/B/C, two rankings, recommends B;
  - CORE_GAMEPLAY_V3_1: a 15-minute session on the real UTC schedule;
  - COMPANION_SYSTEM_V3_1: 12-species ability map;
  - SIZE_AND_SUPPLY_AUDIT, ECONOMY_FINAL_AUDIT, MAP_REVISION, DATA_MODEL_V3_1;
  - PRODUCTION_BUDGETS (Lean/Balanced/Premium with stated rates);
  - PROTOTYPE_TEST_PLAN, OWNER_FINAL_DECISIONS (F-01…F-13).
- New sims in `tools/sim/v3_1/`, each writing its own output file and failing if it's empty:
  - migration_model (one event model with separate windows, one reward per player per herd, a Tracking sequence);
  - size_supply_audit (10M rolls, exact one-in-N);
  - economy_final.
- Corrections to V3:
  - Leader double count; supply is 15.3 per DAU per day, not 17.7.
  - Tracking 0.72 creatures per charge, not 1.
  - The empty `size_review_v3_output.txt`.
  - 0.41× is Microscopic.
  - Three wrong species tiers.
  - Training removed from the recommended run.
  - Companions cost up to 28% of income under the v3 rule; the new "Out exploring" rule removes that cost.
- Map: original kept as `diagrams/MAP_TOPDOWN_V1.svg`; `MAP_TOPDOWN.svg` now adds a labelled V3.1 PROPOSED overlay generated by `tools/map/map_v3_1.py`.

## 2026-12-10 · Claude · V3 product direction review (PROPOSED, no approved doc changed)
- Owner asked to investigate companion, ability and combat gameplay for Pokémon/Palworld audiences. Seven new docs in `docs/08_HANDOFF/`: GAME_DIRECTION_COMPARISON_V3 (A/B/C/D, 19 criteria; recommends D-scoped: companions with size-gated field skills, no combat at launch), CREATURE_COMPANION_SYSTEM_V3, GAMEPLAY_V3_PROPOSAL, ECONOMY_SIMULATION_AUDIT_V3, MONETIZATION_REVIEW_V3, IP_DISTINCTIVENESS_V3, OWNER_DECISIONS_V3.
- New `tools/sim/size_review_v3.py` and `economy_review_v3.py` correct the v2 scripts (6-min clock, random session starts, Tracking, Pledge, population, Straggler, storage, cosmetic scenarios). v2 scripts kept as the record.
- Findings: v2 Leader Trust was a free bonus (replaced by Pledge); the v2 timeline gave a 390 s cycle; supply is ~17.7 creatures per DAU per day, not 9.3; without cosmetics, balances reach 313-686 h of income by day 180, and a 24 h vault is the only mechanism that bounds them.
- Sources S46-S54 (Nintendo v. Pocketpair status, US patent reexamination, Palworld 40M players, Catch And Tame decline, Roblox Pokémon takedowns).

## 2026-12-10 · Claude · Independent review v2 (PROPOSED, no approved doc changed)
- Second-pass design review at the owner's request. New docs in `docs/08_HANDOFF/`: INDEPENDENT_REVIEW_V2 (22 findings), GAME_DIRECTION_COMPARISON (recommends C "Herds and Tracks"), GAMEPLAY_V2_PROPOSAL, ECONOMY_REVIEW_V2, MONETIZATION_V2, TECHNICAL_CONSISTENCY_AUDIT, OWNER_DECISIONS_V2 (14 decisions, docs to update, first 10 tasks).
- New analysis scripts `tools/sim/size_review_v2.py` and `tools/sim/economy_review_v2.py` with saved outputs; v1 scripts unchanged.
- Key corrections found: the 2.0× rarity is one tail (both tails 1 in 1,891); the 6-decimal percentile can't represent finds rarer than ~1 in 2M; species variance is assigned backwards; Follower count can fall short of players; v1 balances reach billions of coins by day 90.
- Sources S39-S45 added (Roblox paid random items policy, discovery changes, current top games).

## 2026-12-10 · Claude · D-025 / CTW-0081
- Owner set the art style: low poly, flat-shaded creatures, blocky chunky map (D-025, APPROVED). Updated VISUAL_IDENTITY, CREATURE_ART_GUIDELINES, PERFORMANCE (≤ 1,500 tris), DESIGN_REFERENCES, IP register (IP-13).
- Creature sheets now use the traced-pets kit's reference format (front / side facing left / back / 3/4 / face on one ground line, white background, flat colours).
- Regenerated all 29 concept images in the new style; showcase images use the creature sheet as a reference image.

## 2026-12-10 · Claude · CTW-0081
- Added the concept gallery: 29 image prompts (style frame, 12 creatures, size/coat/growth showcases, map, hub, migration, biomes, 5 UI screens, icon, thumbnail) for Codex's image generator, with paths so the images show in one page.
- Added IP-12 (AI-generated art ownership) and task CTW-0081.
- Generated all 29 concept images with Codex (`tools/gen_concepts.py`), plus a contact sheet (`tools/contact_sheet.py`). CTW-0081 in REVIEW.

## 2026-12-10 · Claude · CTW-0001 to CTW-0009
- Repository audit: local workspace empty; GitHub account had no existing project for this game.
- Created full documentation tree (foundation, research, design, technical, UX/art, business, production, references, handoff, diagrams).
- Added `tools/sim/size_sim.py` (size distribution, 10M Monte Carlo, self-check) and `tools/sim/economy_sim.py` (player progression model), `tools/sim/revenue_model.py` (scenario math).
- First design proposal for all core systems; all marked PROPOSED pending owner approval.
