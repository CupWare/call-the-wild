# Map and world design

Status: **PROPOSED** (D-018). Original layout made for this game; it does not reuse Build a Critter Village.

![Top-down map](../../diagrams/MAP_TOPDOWN.svg)

## 1. What the map must do
1. Show the herd to **every player equally** (fairness for Follower claims).
2. Pull everyone to **one social spot** for the Leader draw.
3. Put sanctuaries **on display** next to the busiest path.
4. Be readable at a glance on a phone (no getting lost).
5. Expand without rebuilding (new habitats plug in).
6. Stay small enough for good mobile performance with 8 players + up to 11 animated creatures in the herd + displayed creatures.

## 2. Layout options

### Option A: Ring Trail (recommended)
Hub in the center; Ring Trail (herd loop) around it; 8 sanctuary plots on an outer ring with gates facing the trail; 4 habitat biomes in outer wedges, each with a Trail Gate where herds enter.

### Option B: River Valley
A river runs north → south. Herds follow the riverbank trail; 4 plots on each bank; hub at a central bridge; biomes at the river's source (north), delta (south) and banks.

### Comparison
| Criterion | A: Ring Trail | B: River Valley |
|---|---|---|
| Fairness (herd passes each plot) | **Equal**: same trail distance for all 8 plots | Upstream plots see the herd first: unfair advantage |
| Distance to Leader draw | **Equal** (~16 s from every gate) | End plots ~45 s from the bridge, center plots ~10 s |
| Readability | Hub-and-spoke; landmarks in every direction | Very readable (one axis) |
| Theme / beauty | Good (biome wedges) | **Excellent** (river is a strong motif) |
| Expansion | Add a wedge (Dunes) or outer ring | Extend river ends, which makes travel even longer |
| Herd visibility | Herd always within ~120 studs of the hub | Herd may be 600+ studs away |
| Performance | Compact (~1,090 studs diameter) | Long (~1,400 × 500), harder to cull |
| **Verdict** | **Recommended** | Better looking, worse for the core mechanic |

(A third option, island clusters connected by bridges, was dismissed early: travel time and herd visibility are both bad for an event-centered game.)

## 3. Named locations (Option A)
| Location | Where | Gameplay purpose |
|---|---|---|
| **The Crossroads** (hub) | Center, r ≤ 90 | Spawn, social center, all shops; Leader draw here |
| Crossing Stone + Calling Circle | Hub center, r = 30 | Leader draw; the server's "stage" |
| Spawn | Hub SW | New players start beside the Ranger Station path |
| Ranger Station | Hub N-E | Tutorial NPC, daily tasks, Field Journal |
| Trading Post | Hub N-W | Trade requests in range, value board, trade history |
| Records Board | Hub E | Largest/smallest per species (server + global) |
| Supply Shop | Hub S-E | Decor (coins), passes and products (Robux) |
| Watchtower | Hub W | Climb (8 s) to preview the next Leader 60 s early: a small exploration reward |
| Ring Trail | r = 200 | Herd loop; where Followers are claimed |
| Herd lanes | N, E, S spokes | Herds enter/leave; walkable shortcuts to biomes |
| Sanctuary plots P1-P8 | r = 320 | Player homes; Showcase spot at each gate |
| Meadow (N), Bloomhill | r 400-540 | Meadow herds enter at Meadow Gate; photo spot |
| Wetland (E), Lily Falls | r 400-540 | Wetland herds; scenic landmark |
| Pine Ridge (S), Lookout Rock | r 400-540 | Pine herds; landmark |
| Dunes (W), Sun Arch | r 400-540, **locked** | First expansion; visible locked gate builds anticipation |
| Wild Reaches | beyond r 540 | Future exploration content (tracking side activity) |

## 4. Paths and travel times (walk 16 studs/s; herd 12 studs/s)
| Route | Distance | Time |
|---|---|---|
| Spawn → Crossing Stone | ~70 studs | ~5 s |
| Hub edge → Ring Trail | 110 | ~7 s |
| Hub center → any plot gate | 260 | ~16 s |
| Plot gate → Ring Trail | ~50 | ~3 s |
| Plot → neighboring plot | ~200 | ~12 s |
| Plot → opposite plot (through hub) | ~520 | ~33 s |
| Full trail loop on foot | 1,257 | ~79 s (players outpace the herd) |
| Hub → biome gate | ~350 | ~21 s |
| Leader: trail → Crossing Stone | ~200 at 12 studs/s | ~17 s |

## 5. Migration routes
1. Herd spawns at its habitat's Trail Gate (r = 440).
2. Walks the herd lane inward to the Ring Trail (~240 studs, 20 s). It passes no plots, so no one gets a head start.
3. Loops the trail counter-clockwise once (105 s), passing every plot gate at equal distance.
4. Leader peels off along the nearest spoke into the hub (17 s) and stops at the Crossing Stone.
5. Unclaimed Followers return out their lane and despawn at the gate.

```mermaid
flowchart LR
  G[Trail Gate<br/>by habitat] --> L[Herd lane inward]
  L --> R[Ring Trail loop<br/>passes P1..P8 equally]
  R --> F{Follower claimed?}
  F -- yes --> S[Walks to owner's plot]
  F -- no --> X[Exit via gate]
  R --> LD[Leader → hub spoke]
  LD --> C[Crossing Stone<br/>Calling Circle 20 s]
  C --> W[Winner's plot parade]
```

## 6. Activity zones
| Zone | Peak activity |
|---|---|
| Ring Trail | During herd loop (0-105 s) |
| Hub / Circle | Leader draw (90-110 s), trading between migrations |
| Plots | Between migrations: placing, decorating, visiting |
| Biomes | Light: photo spots, Watchtower, future tracking |

## 7. Environmental storytelling (light, cheap)
Old ranger signposts naming each herd lane; worn trail ruts show the migration has happened "for centuries"; the locked Dune Gate has sand drifting through the bars; the Crossing Stone has carvings of past legendary Leaders (updated with real Records Board names in later live ops).

## 8. Performance notes
- Whole map within ~1,090 studs: StreamingEnabled with plots as persistent models only for the owner's plot; other plots stream normally.
- Herd ≤ 11 animated creatures; displayed creatures: up to 30 × 8 plots = 240, so they use simplified idle animation, LOD swap beyond 150 studs, and only plots within streaming radius animate. Details in [PERFORMANCE](../03_TECHNICAL/PERFORMANCE.md).

## 9. Future expansion
- **Dunes** wedge (W) opens with update 1: new gate, 4 species.
- **Wild Reaches** ring beyond r = 540 for a tracking side activity (later, if data shows players want exploration).
- **Sanctuary Tier 2**: bigger plots via plot upgrade (same footprint, vertical terraces) to avoid moving the ring.

## 10. V3.1 proposed revision (PROPOSED, not approved)
The owner asked for a map that supports companions and exploration. A proposed overlay places 45 skill nodes (20% size-gated), 2 Legend sites, 18 dens, 6 trailheads, 3 Wild Trial sites and exploration paths. It extends the open biomes from r 540 to r 610 and keeps everything in §1-§9 unchanged.
- Details and coordinates: [V3_1/MAP_REVISION](../08_HANDOFF/V3_1/MAP_REVISION.md).
- The original map is preserved as [MAP_TOPDOWN_V1.svg](../../diagrams/MAP_TOPDOWN_V1.svg); [MAP_TOPDOWN.svg](../../diagrams/MAP_TOPDOWN.svg) shows the original plus the labelled overlay.

