# Animation guidelines

Status: **PROPOSED**.

## Shared rigs (MVP: 3)
| Rig | Bones (≤ 24) | Species in MVP |
|---|---|---|
| QuadS (small quadruped) | root, hips, spine×2, neck, head, jaw, ears×2, tail×3, legs 4×3 | Clovertail, Bumbleboar, Dandelynx, Lilypaw, Pinecub |
| QuadL (large quadruped) | QuadS + antler/horn root ×2 | Sunstag, Mossmoose, Ridgehorn, Grovehorn |
| Bird | root, body, neck×2, head, beak, wings 2×3, tail, legs 2×2 | Reedwhistle, Barkbeak, Tidewing |
Later rigs: Serpentine, Hopper, Aquatic.

## Animation set per rig (shared by every species on the rig)
| Clip | Length | Loop | Used in |
|---|---|---|---|
| Idle | 3-4 s | yes | Sanctuary |
| Idle variant (look around / sniff) | 2 s | no | Random every 8-15 s |
| Walk | 1 s cycle | yes | Herd |
| Happy (claim) | 1.2 s | no | Claim, Admire |
| Sleep | 4 s | yes | Night in sanctuary |
| Present (Showcase pose) | 2 s | no | Inspection card, Showcase |
= 6 clips × 3 rigs = 18 clips for the whole MVP.

## Species-specific motion
Done with **bone scale/offset presets** (e.g. Clovertail ear bounce amplitude) and additive layers, not new clips. New clips only for Legendary.

## Scale and speed
Walk playback rate scales with `1 / sqrt(sizeRoll × stageScale)` so giants stride slower and tiny ones scurry, while herd ground speed stays 12 studs/s for every member. Cheap and very readable.
