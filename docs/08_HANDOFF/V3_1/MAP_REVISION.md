# Map revision V3.1

**Status: PROPOSED, not approved.**
- The approved-direction map (Ring Trail, D-018 PROPOSED) is preserved unchanged as [MAP_TOPDOWN_V1.svg](../../../diagrams/MAP_TOPDOWN_V1.svg).
- [MAP_TOPDOWN.svg](../../../diagrams/MAP_TOPDOWN.svg) now shows the original map plus a red-labelled **V3.1 PROPOSED overlay**.
- Both are generated from [map_v3_1.py](../../../tools/map/map_v3_1.py), which also writes the coordinate table below and checks it.

## 1. What stays
The Crossroads hub (r ≤ 90), the Crossing Stone and Calling Circle, the Ring Trail (r 200), 8 plots (r 320), three herd lanes, the locked Dunes gate, and the landmarks Bloomhill, Lily Falls and Lookout Rock. The herd timing and fairness distances are unchanged.

## 2. What changes and why
| Change | Why |
|---|---|
| Open biomes extended outward from r 540 to **r 610** | Companion exploration needs room for trails and paths. A 140-stud-deep wedge fits about 2 trails; at 210 studs deep, the explorable area grows by **61%** (≈103k → 166k studs² per biome). The ring and plots don't move, so the herd fairness math is unchanged. The world is now ~1,230 studs across (was ~1,090). |
| **12 standard skill nodes per biome** (3 per verb: Sniff, Dig, Shove, Glow), any size | Every companion has something to do in every biome; no verb is useless anywhere |
| **3 size gates per biome**: 2 common (Small or smaller, Large or bigger: 15% of creatures each), 1 rare (Tiny or smaller / Huge or bigger: 1%) | Size matters for access. Gated nodes = 9 of 45 = **20% (final ratio)** |
| **2 Legend sites** (Meadow *Fairy Hollow*: Pocket or smaller; Pine Ridge *Elder Stone*: Colossal or bigger, 0.1% each) | A server-wide moment when someone opens one. **Cosmetic and Records only**, never required |
| **6 dens per biome** (trail ends, where hidden encounters rest) | Tracking has fixed, learnable places; den contents vary |
| **2 trailheads per biome**, at the biome's inner edge near the plots | Tracking starts ≤ 6 s from a sanctuary |
| **1 Wild Trial site per biome**, at the landmark | Co-op events happen somewhere memorable |
| **Exploration paths**: an inner arc (r 470), an outer arc (r 585) and 3 spurs per biome | A readable walking loop on phones; ties every node together |

## 3. Travel (walk 16 studs/s)
| From → to | Distance | Time |
|---|---|---|
| Plot gate → nearest trailhead | 180-205 studs | 11-13 s |
| Trailhead → farthest den in the same biome | ~345 studs | ~22 s |
| A full trail (trailhead → 3 clues → den, clues 30-60 apart) | ~170-250 studs + den | 60-90 s incl. the 3 s Call |
| Inner path arc (r 470), one biome | ~690 studs | ~43 s |
| Outer path arc (r 585), one biome | ~775 studs | ~48 s |
| Farthest point in a biome → nearest grazing stop | ~480 studs | ~30 s |

(Computed in a check script from the same coordinates as the SVG; plot gates are taken 60 studs inward of each plot centre.)

A player at the far edge of a biome needs up to ~30 s to reach a grazing stop. The claim-start window is 138 s (T+20 → T+158), so tracking never makes a herd unreachable; it only costs time. The model's `REACH` (9 s) applies to players already near the ring; distant players pay the extra walk, which is the intended trade-off.

## 4. Size-gate design rules (also in [COMPANION_SYSTEM_V3_1](COMPANION_SYSTEM_V3_1.md))
- Gates are **optional** and give cosmetics, Journal stamps, shortcuts, records and the rare-coat chance on that den. Never a creature species or a progression requirement.
- **Assist:** a friend's companion that fits can open a gate for a party of up to 4, so a new player can see inside with help.
- The prototype uses **4 gated of 8 nodes (50%) on purpose, as a stress test** of the size-gate idea; the final game uses 20%.

## 5. Status of every placed node
All nodes below are **launch** in this proposal (Meadow, Wetland, Pine Ridge). The Dunes wedge stays locked and gets its own set with update 1.

| ID | Biome | Kind | Verb | Size rule | x | y | Status |
|---|---|---|---|---|---|---|---|
| MEA-SN01 | Meadow | skill | Sniff | any size | 250 | -344 | launch |
| MEA-DI02 | Meadow | skill | Dig | any size | 280 | -485 | launch |
| MEA-GL03 | Meadow | skill | Glow | any size | 190 | -408 | launch |
| MEA-SH04 | Meadow | skill | Shove | any size | 124 | -582 | launch |
| MEA-DI05 | Meadow | skill | Dig | any size | 73 | -414 | launch |
| MEA-SN06 | Meadow | skill | Sniff | any size | -72 | -515 | launch |
| MEA-SH07 | Meadow | skill | Shove | any size | -102 | -408 | launch |
| MEA-GL08 | Meadow | skill | Glow | any size | -202 | -554 | launch |
| MEA-DI09 | Meadow | skill | Dig | any size | -250 | -433 | launch |
| MEA-SN10 | Meadow | skill | Sniff | any size | -305 | -470 | launch |
| MEA-GL11 | Meadow | skill | Glow | any size | -265 | -339 | launch |
| MEA-SH12 | Meadow | skill | Shove | any size | -334 | -398 | launch |
| MEA-G1 | Meadow | size gate (common) | Dig | Small or smaller | 321 | -383 | launch |
| MEA-G2 | Meadow | size gate (common) | Shove | Large or bigger | -302 | -524 | launch |
| MEA-G3 | Meadow | size gate (rare) | Dig | Tiny or smaller | 52 | -598 | launch |
| MEA-L1 | Meadow | Legend site: Fairy Hollow | Glow | Pocket or smaller | 205 | -564 | launch |
| MEA-D1 | Meadow | den (trail end, hidden encounter) | per trail | any size | 327 | -503 | launch |
| MEA-D2 | Meadow | den (trail end, hidden encounter) | per trail | any size | 131 | -488 | launch |
| MEA-D3 | Meadow | den (trail end, hidden encounter) | per trail | any size | 28 | -544 | launch |
| MEA-D4 | Meadow | den (trail end, hidden encounter) | per trail | any size | -104 | -591 | launch |
| MEA-D5 | Meadow | den (trail end, hidden encounter) | per trail | any size | -212 | -475 | launch |
| MEA-D6 | Meadow | den (trail end, hidden encounter) | per trail | any size | -353 | -485 | launch |
| MEA-T1 | Meadow | trailhead | - | - | 271 | -301 | launch |
| MEA-T2 | Meadow | trailhead | - | - | -271 | -301 | launch |
| MEA-W1 | Meadow | Wild Trial: Bloomhill Scatter (herd calming) | team | - | -156 | -428 | launch |
| WET-SN01 | Wetland | skill | Sniff | any size | 344 | -250 | launch |
| WET-DI02 | Wetland | skill | Dig | any size | 485 | -280 | launch |
| WET-GL03 | Wetland | skill | Glow | any size | 408 | -190 | launch |
| WET-SH04 | Wetland | skill | Shove | any size | 582 | -124 | launch |
| WET-DI05 | Wetland | skill | Dig | any size | 414 | -73 | launch |
| WET-SN06 | Wetland | skill | Sniff | any size | 515 | 72 | launch |
| WET-SH07 | Wetland | skill | Shove | any size | 408 | 102 | launch |
| WET-GL08 | Wetland | skill | Glow | any size | 554 | 202 | launch |
| WET-DI09 | Wetland | skill | Dig | any size | 433 | 250 | launch |
| WET-SN10 | Wetland | skill | Sniff | any size | 470 | 305 | launch |
| WET-GL11 | Wetland | skill | Glow | any size | 339 | 265 | launch |
| WET-SH12 | Wetland | skill | Shove | any size | 398 | 334 | launch |
| WET-G1 | Wetland | size gate (common) | Dig | Small or smaller | 383 | -321 | launch |
| WET-G2 | Wetland | size gate (common) | Shove | Large or bigger | 524 | 302 | launch |
| WET-G3 | Wetland | size gate (rare) | Shove | Huge or bigger | 598 | -52 | launch |
| WET-D1 | Wetland | den (trail end, hidden encounter) | per trail | any size | 503 | -327 | launch |
| WET-D2 | Wetland | den (trail end, hidden encounter) | per trail | any size | 488 | -131 | launch |
| WET-D3 | Wetland | den (trail end, hidden encounter) | per trail | any size | 544 | -28 | launch |
| WET-D4 | Wetland | den (trail end, hidden encounter) | per trail | any size | 591 | 104 | launch |
| WET-D5 | Wetland | den (trail end, hidden encounter) | per trail | any size | 475 | 212 | launch |
| WET-D6 | Wetland | den (trail end, hidden encounter) | per trail | any size | 485 | 353 | launch |
| WET-T1 | Wetland | trailhead | - | - | 301 | -271 | launch |
| WET-T2 | Wetland | trailhead | - | - | 301 | 271 | launch |
| WET-W1 | Wetland | Wild Trial: Lily Falls Logjam | team | - | 428 | 156 | launch |
| PIN-SN01 | Pine Ridge | skill | Sniff | any size | 250 | 344 | launch |
| PIN-DI02 | Pine Ridge | skill | Dig | any size | 280 | 485 | launch |
| PIN-GL03 | Pine Ridge | skill | Glow | any size | 190 | 408 | launch |
| PIN-SH04 | Pine Ridge | skill | Shove | any size | 124 | 582 | launch |
| PIN-DI05 | Pine Ridge | skill | Dig | any size | 73 | 414 | launch |
| PIN-SN06 | Pine Ridge | skill | Sniff | any size | -72 | 515 | launch |
| PIN-SH07 | Pine Ridge | skill | Shove | any size | -102 | 408 | launch |
| PIN-GL08 | Pine Ridge | skill | Glow | any size | -202 | 554 | launch |
| PIN-DI09 | Pine Ridge | skill | Dig | any size | -250 | 433 | launch |
| PIN-SN10 | Pine Ridge | skill | Sniff | any size | -305 | 470 | launch |
| PIN-GL11 | Pine Ridge | skill | Glow | any size | -265 | 339 | launch |
| PIN-SH12 | Pine Ridge | skill | Shove | any size | -334 | 398 | launch |
| PIN-G1 | Pine Ridge | size gate (common) | Dig | Small or smaller | 321 | 383 | launch |
| PIN-G2 | Pine Ridge | size gate (common) | Shove | Large or bigger | -302 | 524 | launch |
| PIN-G3 | Pine Ridge | size gate (rare) | Glow | Tiny or smaller | 52 | 598 | launch |
| PIN-L1 | Pine Ridge | Legend site: Elder Stone | Shove | Colossal or bigger | 244 | 548 | launch |
| PIN-D1 | Pine Ridge | den (trail end, hidden encounter) | per trail | any size | 327 | 503 | launch |
| PIN-D2 | Pine Ridge | den (trail end, hidden encounter) | per trail | any size | 131 | 488 | launch |
| PIN-D3 | Pine Ridge | den (trail end, hidden encounter) | per trail | any size | 28 | 544 | launch |
| PIN-D4 | Pine Ridge | den (trail end, hidden encounter) | per trail | any size | -104 | 591 | launch |
| PIN-D5 | Pine Ridge | den (trail end, hidden encounter) | per trail | any size | -212 | 475 | launch |
| PIN-D6 | Pine Ridge | den (trail end, hidden encounter) | per trail | any size | -353 | 485 | launch |
| PIN-T1 | Pine Ridge | trailhead | - | - | 271 | 301 | launch |
| PIN-T2 | Pine Ridge | trailhead | - | - | -271 | 301 | launch |
| PIN-W1 | Pine Ridge | Wild Trial: Lookout Rockfall | team | - | -156 | 428 | launch |

## 6. Concept art
- [ART-17](../../../assets/concepts/ART-17_map_topdown.png) (top-down concept) stays the visual reference for the core map.
- A new concept for the extended biome band (paths, dens, gates) should be generated only after the owner approves this revision (task in [OWNER_FINAL_DECISIONS](OWNER_FINAL_DECISIONS.md)).
