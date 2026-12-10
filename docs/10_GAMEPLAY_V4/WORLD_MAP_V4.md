# World map V4 (PROPOSED overlay)

**Map:** [MAP_TOPDOWN_V4.png](../../diagrams/MAP_TOPDOWN_V4.png), drawn by [draw_map_v4.py](../../tools/map/draw_map_v4.py).

**Kept unchanged** ([MAP_AND_WORLD_DESIGN](../02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md)): the Ring Trail layout, the Central Crossroads, sanctuary plots P1-P8 at r = 320, Meadow (N), Wetland (E), Pine Ridge (S), the locked Dunes (W) and the future Wild Reaches.

## 1. What V4 adds
| Feature | Where | Purpose |
|---|---|---|
| **Danger bands** in every biome | Inner r 400-450 peaceful; middle r 470-540 skittish/curious; outer r 550-630 territorial/aggressive | Exploring outwards raises the stakes naturally. One continuous world, not isolated arenas |
| Peaceful glades / reed flats | Inner band of each biome | Peaceful capture, new players |
| Skittish meadows / pines | Middle band | Sneak and bait play |
| Territorial nests, aggressive packs, ambush marsh | Outer band | Fights, weakened captures |
| Elite dens | Outer edge | Elite encounters (1-3 players) |
| Boss arenas | World boss: Meadow Colossus (N rim). Guardians: Lily Falls (E), Lookout Rock (S) | Social highlights |
| Safe camps + respawn points | Each biome gate (r ≈ 395) | Respawn, regroup; wild creatures never enter |
| Crafting benches | One per biome camp + the Relic Workshop in the hub | Craft without long walks |
| Relic material nodes | Fibre (inner/middle), Copper ore (middle/outer), Verdant sap (outer, scarce) | Gathering loop |
| Co-op encounter sites | Between bands | Optional 2-4 player events (stampede, rockslide rescue) |
| Migration route | Ring Trail, unchanged | Shared peaceful-capture event (D-003) |

## 2. Biome progression
| Biome | Unlock | Bands | Boss | New mechanic |
|---|---|---|---|---|
| Meadow | Start | All three | Meadow Colossus (world boss) | Combat and capture basics |
| Wetland | 6 species in the Journal | All three + ambush marsh | Lily Falls Guardian | Ambush, water lanes (Small creatures swim through reeds) |
| Pine Ridge | 10 species | All three, steeper | Lookout Rock Guardian | Boulder gates (Huge+), cliff burrows (Tiny) |
| Dunes | Update 1 | — | — | Heat haze, buried ambushers |
| Wild Reaches | Later | — | — | Expeditions |

**Travel:** hub to camp ~21 s on foot (unchanged). Camps double as fast-return points: one tap teleports you home from a camp.
