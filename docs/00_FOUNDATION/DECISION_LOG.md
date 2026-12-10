# Decision log

Status: **APPROVED** = owner decided (in the master instruction of 2026-12-10, or later). **PROPOSED** = recommended by Claude, awaiting approval. **REJECTED** = considered and dropped.

To change an APPROVED decision: problem → alternative → pros/cons → owner approval → new entry that supersedes the old one.

**Scope of D-026 and D-027 (clarified 2026-12-10, V4.2):** they approve the *broad* combat-and-capture direction only. The detailed V4, V4.1, V4.2 and V4.2.2 design is **PROPOSED** until the owner approves it item by item (V4-01…V4-18 in [OWNER_DECISIONS_V4](../10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md); latest simulation corrections in [V4.2.1](../10_GAMEPLAY_V4/TRAIT_VALIDATION_V4_2_1.md); the prototype budget is not approved): trait probabilities and effects, the size perk formula, capture odds, the capture deployment method, stacking rules and the prototype budget. D-001 and D-005 are kept below as history, with their amending entries.

| ID | Decision | Status | Reasoning / source |
|---|---|---|---|
| D-001 | Creatures are collectibles, not playable characters, fighters or workers | APPROVED, **amended by D-026** (may fight alongside the player) | Owner master instruction §2 |
| D-002 | Every creature gets a random, server-generated, permanent size; growth is separate | APPROVED | Owner §2 |
| D-003 | Shared migration is the signature acquisition hook | APPROVED | Owner §3 |
| D-004 | Original IP only; IP risks tracked; no legal-clearance claims | APPROVED | Owner §5 |
| D-005 | No Palworld-style survival, combat, crafting trees or worker management | APPROVED, **superseded by D-027** for combat and relic crafting (survival, deep crafting trees and workers stay excluded) | Owner §4 |
| D-006 | Built in Roblox Studio with Luau | APPROVED | Owner §11 |
| D-007 | Docs in this repo are the source of truth; ChatGPT reviews via the handoff file | APPROVED | Owner §18 |
| D-008 | Size uses a **log-normal** distribution (median 1.00×, σ = 0.20 default, clamp 0.25-4.0×) with **percentile-based size classes** shared by all species | PROPOSED | Simulation shows uniform rolls make "rare" sizes common (2.85× would be 1 in 17). Log-normal is symmetric in feel (2× as rare as 0.5×). [SIZE_RANDOMIZATION](../02_GAME_DESIGN/SIZE_RANDOMIZATION.md) |
| D-009 | Store size multiplier **and** percentile **and** distribution version at birth; never recompute | PROPOSED | Future rebalancing must not change owned creatures |
| D-010 | Three rarity axes only: size class, coat (4 levels), trait (0-1). Plus species tier. | PROPOSED (v1, **history**). Its *trait* axis is replaced in proposal by V4.1 (V4-04): 0-1 visual trait rolled at spawn **plus** exactly one hidden trait, sealed until the first valid inspection generates it. Size class, coat and species tier stay. Clarified 2026-12-11 (V4.2.2) | Owner warned against overlapping rarity systems; this keeps one readable card |
| D-011 | Growth: Young → Adult → Elder, time-based while displayed; affects income and an Elder cosmetic, **not** size roll | PROPOSED | Separates progression from collectible value (owner requirement) |
| D-012 | Migration: 6-10 **Followers** (one claim per player per herd, first to finish a 3 s Call hold) + 1 **Leader** (weighted draw in the Calling Circle with Bond pity) | PROPOSED | Followers = guaranteed reward for everyone; Leader = shared drama. [MIGRATION_EVENTS](../02_GAME_DESIGN/MIGRATION_EVENTS.md) |
| D-013 | Migration every 5 min; Grand Migration ~1 in 8; schedule per server | PROPOSED | ~3 per 15-min session; tune with telemetry (A-04) |
| D-014 | Robux never affects contested Leader odds | PROPOSED | Pay-to-win in the shared moment would poison the signature mechanic and the trading economy |
| D-015 | 8-player servers, 8 sanctuary plots | PROPOSED | Enough contestants for drama; manageable herd claim contention (A-03) |
| D-016 | One soft currency (Coins); **Coins are not sold for Robux** at launch | PROPOSED | Keeps coin purchases non-random and non-paid, avoids pay-to-progress, simplifies paid-random-item compliance. Revisit after soft launch |
| D-017 | Same-server trading only for MVP, with two-step confirm and a write-ahead trade journal | PROPOSED | Cross-server market is high-cost; prove trading demand first (A-09) |
| D-018 | Map: **Ring Trail** layout (hub center, 8 plots on a ring, trail between) | PROPOSED | Every sanctuary is equidistant from the herd, which is fair. [MAP](../02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md) |
| D-019 | Rojo + Git for code; ProfileStore for player data | PROPOSED | Git is our source of truth and two AIs need to read code; ProfileStore gives session locking. [ARCHITECTURE](../03_TECHNICAL/TECHNICAL_ARCHITECTURE.md) |
| D-020 | MVP content: 3 habitats × 4 species = 12 species on 3 base rigs | PROPOSED | Smallest set that shows variety and tests the pipeline |
| D-021 | Target Roblox Select eligibility (Moderate or lower maturity, verified creator, 2SV) | PROPOSED | Core 9-15 audience must be able to find the game ([S08]) |
| D-025 | Art style: **low poly, flat-shaded**. Faceted creatures; **blocky, chunky map** (stepped cliffs, angular rocks, geometric trees) in the spirit of blocky-terrain Roblox games the owner named (e.g. Deepwoken); keep our warm habitat palettes | APPROVED | Owner, 2026-12-10. Replaces the PROPOSED "storybook" soft look. Also cheaper to model and lighter to render on phones. [VISUAL_IDENTITY](../04_UX_AND_ART/VISUAL_IDENTITY.md) |
| D-026 | **Amends D-001.** Creatures are still collectibles first, but they may now **accompany the player and fight alongside them** as AI companions: 1 active + 2 passive support. They're never directly controlled playable characters and never workers. | APPROVED | Owner V4.0 brief, 2026-12-10 ("Creature Collection + Action Adventure + Combat + Capture + Sanctuary Economy + Trading"). Details PROPOSED in [MASTER_GAME_DESIGN_V4](../10_GAMEPLAY_V4/MASTER_GAME_DESIGN_V4.md) |
| D-027 | **Supersedes D-005 and D-022.** Mobile-first action combat against wildlife and bosses, capture of wild creatures with consumable devices (Wildbind Relics), and relic crafting from gathered materials are allowed. Still excluded: survival needs (hunger, temperature), base-building, deep crafting trees, creature workers, PvP. | APPROVED (direction); every system and number PROPOSED | Owner V4.0 brief. **IP:** a thrown capture item sits in the patent area of IP-04; the deployment method needs a lawyer's freedom-to-operate check before it's built ([WILDBIND_CAPTURE_SYSTEM_V4](../10_GAMEPLAY_V4/WILDBIND_CAPTURE_SYSTEM_V4.md)) |
| D-022 | Combat/battling | REJECTED, **superseded by D-027** | Owner D-001/D-005 at the time |
| D-023 | Uniform random size | REJECTED | Makes extremes common; see D-008 |
| D-024 | Coin packs for Robux at launch | REJECTED (for now) | See D-016 |

## Proposed amendments awaiting the owner (NOT approved)
These are recommendations from Claude's reviews. They change nothing above until the owner approves them and a new D-entry supersedes the old one.

| Proposal | Would change | Status | Where |
|---|---|---|---|
| Creatures may accompany the player and use field skills (companions); still never playable characters, fighters or workers | **D-001** (APPROVED, amended by D-026 on 2026-12-10) | Overtaken by D-026, which also allows fighting alongside the player | [OWNER_DECISIONS_V3](../08_HANDOFF/OWNER_DECISIONS_V3.md) OD3-01, [V3.1](../08_HANDOFF/V3_1/OWNER_FINAL_DECISIONS.md) |
| Any combat, including optional co-op tactical encounters | **D-005** (APPROVED, superseded by D-027 on 2026-12-10) | Overtaken by the owner's V4.0 direction; v3 and V3.1 had recommended no combat at launch | OD3-02, V3.1 |
| Review proposals v2 (OD-01…OD-14), v3 (OD3-01…OD3-14), V3.1 (F-01…) | D-008…D-021 (PROPOSED) and new entries | Awaiting owner | [handoff folder](../08_HANDOFF/) |

