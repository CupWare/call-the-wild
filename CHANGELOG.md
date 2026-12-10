# Changelog

Format: date · author · task ID · change. Newest first.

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
