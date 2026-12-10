# Changelog

Format: date · author · task ID · change. Newest first.

## 2026-12-10 · Claude · CTW-0081
- Added the concept gallery: 29 image prompts (style frame, 12 creatures, size/coat/growth showcases, map, hub, migration, biomes, 5 UI screens, icon, thumbnail) for Codex's image generator, with paths so the images show in one page.
- Added IP-12 (AI-generated art ownership) and task CTW-0081.
- Generated all 29 concept images with Codex (`tools/gen_concepts.py`), plus a contact sheet (`tools/contact_sheet.py`). CTW-0081 in REVIEW.

## 2026-12-10 · Claude · CTW-0001 to CTW-0009
- Repository audit: local workspace empty; GitHub account had no existing project for this game.
- Created full documentation tree (foundation, research, design, technical, UX/art, business, production, references, handoff, diagrams).
- Added `tools/sim/size_sim.py` (size distribution, 10M Monte Carlo, self-check) and `tools/sim/economy_sim.py` (player progression model), `tools/sim/revenue_model.py` (scenario math).
- First design proposal for all core systems; all marked PROPOSED pending owner approval.
