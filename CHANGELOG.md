# Changelog

Format: date · author · task ID · change. Newest first.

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
