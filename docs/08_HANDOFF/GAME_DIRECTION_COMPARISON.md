# Game direction comparison (v2 review)

**Status: PROPOSED.** The owner picks a direction (OD-01 in [OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md)).

All three directions keep everything that is APPROVED or required:
- Collectible creatures (never playable, fighting or working), and permanent server-rolled sizes.
- Rare creatures, passive income, trading, collection completion and a reason to return.
- No combat, workers, weapons or crafting trees.

"Exploration" here means **walking, noticing and finding things**. It never means fighting or surviving.

## The three directions in one paragraph each
**A. Migration-first (refined v1).**
- The shared herd stays the only way to get creatures.
- The v2 fixes still apply: fixed Followers, Straggler guarantee, contest window, Leader Trust, Grand on a clock.
- Between herds you decorate, trade and visit.
- The biomes stay scenery.

**B. Exploration-first.**
- Creatures live in a larger world of habitat zones. You find them by searching: tracks, hiding spots, time and weather conditions.
- Each find is personal to you. Migrations become an occasional event rather than the heartbeat.
- The map grows to about 2-3 times its current area so there is room to search.

**C. Hybrid: "Herds and Tracks" (recommended, scoped small).**
- The migration stays the shared heartbeat, with the A fixes.
- **Tracking** fills the gaps between herds. The biome wedges that already exist (Meadow, Wetland, Pine Ridge) get clue spots: footprints, feathers, flattened grass. Following a clue leads to a personal Wild Encounter, rolled on the same creature generator.
- What you find depends on conditions you can learn (time of day, weather, where you look). Some species and coats show up more under certain conditions, and the Field Journal hints at it.
- Same map footprint. The only new content is clue placement and condition tables.

## Evaluation
### A. Migration-first
| # | Question | Answer |
|---|---|---|
| 1 | First 30 s | Spawn, get the Welcome Stray (v2 fix), walk to your plot. Without the fix you'd wait up to 5 min for a herd. |
| 2 | First 5 min | First herd: pick and claim a Follower, see a Leader draw. |
| 3 | First 15 min | 2-3 herds, first upgrades, maybe one Huge seen (28% chance). |
| 4 | First 60 min | 10 herds, a Grand, the first trade; the whole loop is understood. |
| 5 | Return tomorrow | Offline coins, Elders, Bond, daily tasks. |
| 6 | Show off | Giants in the showcase, record boards, Leader parade. |
| 7 | Trade | Size, coat and trait combinations; Field Journal completion. |
| 8 | Social moments | Leader draw, Titanic in the herd, contests over a Follower. |
| 9 | Short-video moments | "A 2× walked past and I got it", Leader wins. |
| 10 | Monetization | Cosmetics, showcase, Festival Horn, club, pass. |
| 11 | Dev complexity | **Lowest** (the v1 plan, about 95 dev-days to launch). |
| 12 | Long-term content | New species and habitats only; the loop itself never changes. |
| | **Main weakness** | Nothing self-directed to do between herds. Players have "seen everything" after an hour, which hurts D7-D28 retention, now a ranking signal [S40]. |

### B. Exploration-first
| # | Question | Answer |
|---|---|---|
| 1 | First 30 s | Spawn and follow a tutorial track to your first creature. Strong. |
| 2 | First 5 min | 2-4 personal finds; the world feels big. |
| 3 | First 15 min | Learning which zones hold what; first rare-condition hint. |
| 4 | First 60 min | Deep solo play; first migration event (if hourly). |
| 5 | Return tomorrow | New conditions (weather rotation), journal hunts, offline income. |
| 6 | Show off | "I found it myself" stories, journal completion, giants. |
| 7 | Trade | Condition-locked species are only obtainable in certain conditions, which creates demand. |
| 8 | Social moments | **Weak**: finds are personal; players spread out across a big map. |
| 9 | Short-video moments | Discovery reveals, secret areas. |
| 10 | Monetization | Same cosmetics; exploration convenience items tempt pay-to-win (compasses, radars). |
| 11 | Dev complexity | **Highest**: 2-3× map, content density for every zone, streaming and performance work for a larger world, more art. Roughly +40-60 dev-days and +40 art-days on top of v1 (ASSUMPTION, rough estimate). |
| 12 | Long-term content | Strong: new zones and conditions are natural updates. |
| | **Main weakness** | Loses the shared moment (D-003, **approved**) as the heart of the game. It is also expensive, and an empty big world is a known failure mode (owner rule: no huge empty world). |

### C. Hybrid "Herds and Tracks" (small scope)
| # | Question | Answer |
|---|---|---|
| 1 | First 30 s | Welcome Stray at spawn: a creature is yours in under 30 s. A banner says "Herd in 1:40". |
| 2 | First 5 min | Tutorial track in the Meadow (2 min), place your creatures, first herd with a pick and claim. |
| 3 | First 15 min | 2-3 herds, 2-3 tracks, first upgrade, a Leader draw with Trust, first condition hint ("Barkbeak tracks appear at night"). |
| 4 | First 60 min | A Grand Migration on the clock; the first trade; wishlist set; a first "condition" find; Field Journal page goals. |
| 5 | Return tomorrow | Offline coins and Elders; **today's conditions** (weather schedule) and journal clues; Bond and Trust; the weekly Species of the Week. |
| 6 | Show off | Showcase, records, exact "1 in N", Pocket Pal on your shoulder, Leader parade, "found by tracking at night" provenance. |
| 7 | Trade | Size, coat and trait; **condition-favoured species** (common in one condition, rare otherwise); journal completion; wishlists. |
| 8 | Social moments | Leader draw (now with Trust choices), Grand on the clock, contested Followers; Big Tracks (rare co-op clues that need 2+ rangers). |
| 9 | Short-video moments | Giant in the herd; a rare night find; a Grand win; Pocket Pal reveals; records broken. |
| 10 | Monetization | As A, plus tracking cosmetics (footprint trails, field-journal skins). No paid tracking speed (fairness). |
| 11 | Dev complexity | **Medium**: about +12-18 dev-days and +6 art-days over v1 (ASSUMPTION). It reuses the generator, map wedges and UI; Tracking is one service plus clue props. |
| 12 | Long-term content | Strongest per unit of cost. Each update adds species, conditions and clue types; weather and seasonal conditions are cheap live ops. |
| | **Main weakness** | Two activities to balance. Tracking supply must not swamp the herd (controlled: personal, capped). |

## Comparison matrix
Scores 1-5 (5 = best). These are judgment calls, not data; the reasoning is in the tables above.

| Criterion | Weight | A Migration-first | B Exploration-first | C Herds + Tracks |
|---|---|---|---|---|
| Understood immediately | 3 | 5 | 4 | 4 |
| Exciting first session | 3 | 3 | 4 | 5 |
| Depth for months (D7-D28) | 3 | 2 | 4 | 4 |
| Social moments | 3 | 4 | 2 | 5 |
| Trading demand | 2 | 3 | 4 | 4 |
| Short-video moments | 2 | 3 | 4 | 4 |
| Fits approved decisions (D-003 shared migration) | 3 | 5 | 2 | 5 |
| Development cost (5 = cheapest) | 3 | 5 | 1 | 4 |
| Mobile performance risk (5 = safest) | 2 | 5 | 2 | 4 |
| Monetization fit (fair) | 2 | 3 | 3 | 4 |
| **Weighted total** (max 130) | | **100** | **77** | **113** |

## Recommendation: C, scoped small
1. **It fixes the real weakness of A.** A has nothing self-directed between herds and shallow long-term discovery. C fixes this without a bigger map or new systems: Tracking reuses the creature generator, the existing biome wedges and the inspection UI.
2. **It keeps the approved heart (D-003).** The shared migration stays the reason everyone gathers. B would demote it, which needs a decision-log change and loses the social moment, our best defence against solo-play competitors.
3. **It is the cheapest way to "continue discovering for months".** Learnable conditions (time, weather, place) create knowledge the community passes around: wikis, videos, tips. Content updates add conditions, not just species.
4. **It is not the most complicated option.** B is. C's added scope is about one service, one condition table and clue props in wedges we already planned to build.

**Guard rails for C** (so it stays small):
- Tracking finds are **personal**, so they never compete with the herd.
- Each player has **at most 2 banked track charges**, regenerating 1 every 4 minutes, so supply growth is bounded.
- **No paid tracking speed or radar.**
- The size distribution is the same as everywhere else: conditions change *species* and *coat* odds only, **never size** (D-002 integrity).
- Ship Tracking with 3 condition types only (time, weather, place). Hold "Big Tracks" (co-op) until telemetry shows Tracking is used.

What would change this recommendation:
- If the greybox test (CTW-0013) shows migrations alone hold players for 45+ minutes with fewer than 20% idle, A is enough and Tracking can wait.
- If the owner wants a solo-adventure game, B; but that is a new product and needs D-003 revisited.
