# Performance

Status: **PROPOSED** targets. Validate on real devices in alpha (CTW-0062).

| Metric | Target |
|---|---|
| FPS, mid-range PC | 60 |
| FPS, 2021-class Android/iPhone | ≥ 30 during a migration with 8 players |
| Client memory (mobile) | < 1.2 GB |
| Server heartbeat | ≥ 55 Hz with 8 players |
| Join → playable | < 8 s on mobile Wi-Fi |
| Network receive per client | < 30 KB/s average |

## Budgets
| Item | Budget |
|---|---|
| Creature mesh | ≤ 1,500 tris, low poly (D-025) (LOD1 ≤ 400 beyond 150 studs) |
| Creature textures | One 512² atlas per species; coats via material/color, not new textures |
| Bones per rig | ≤ 24 |
| Animated creatures on screen | ≤ 40 full animation; the rest idle-only or frozen pose beyond 150 studs |
| Particle emitters | Gilded 1, Aurora 2, Leader 1; none on Common/Standard |
| Displayed creatures per server | ≤ 8 × 36 = 288 (stream out distant plots) |

## Techniques
- **StreamingEnabled** with tuned radius; own plot persistent.
- Herd animated **client-side** from the deterministic path: no per-frame replication.
- Creature idle animation staggered (random start offsets) and paused when off-screen (`Model:IsDescendantOf` + distance check).
- Income math cached per player; recomputed only on change.
- UI: virtualized collection list (render visible cards only); thumbnails via `ViewportFrame` pool of ≤ 12.
