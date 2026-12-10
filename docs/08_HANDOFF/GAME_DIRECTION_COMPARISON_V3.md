# Game direction comparison v3

**Status: PROPOSED.** The owner picks the direction ([OWNER_DECISIONS_V3](OWNER_DECISIONS_V3.md)). This doc replaces nothing: [GAME_DIRECTION_COMPARISON](GAME_DIRECTION_COMPARISON.md) (v2) stays as the record.

**What changed since v2:** the owner now wants to reach players who like Pokémon and Palworld, and has asked us to investigate creatures that accompany players, have abilities and possibly fight.
- This touches two **APPROVED** decisions: D-001 (creatures are collectibles, never fighters or workers) and D-005 (no Palworld-style survival, combat, crafting or workers).
- They stay in force until the owner changes them through the decision log.
- Every direction below that crosses them is marked, and OD3-01/OD3-02 ask the question explicitly.

**Labels:**
- **FACT**: a dated source in [SOURCES](../07_REFERENCES/SOURCES.md).
- **ASSUMPTION**: our estimate.
- **OPINION**: a design judgment.

No revenue predictions are made for any direction.

## 1. What the research says (facts only)
| # | Fact | Source |
|---|---|---|
| F1 | The top Roblox games by average players in Oct 2026 are collect-and-earn games: Steal An Egg (~1.34M avg), with Adopt Me! also in the top 5 | S42, S51 |
| F2 | Steal An Egg combines pet collection, per-server egg sizes and mutations, passive income and stealing (fan guide; VERIFY in game) | S44 |
| F3 | Grow a Garden peaked at 21.3M concurrent users (Jun 2025). That is a 2025 peak, not current performance | S45 |
| F4 | Catch And Tame, a Roblox catch-and-tame creature collector released Nov 2025, averaged ~23.7K players in Feb 2026 and ~1K in the last 30 days | S50 |
| F5 | Palworld passed 40M players (incl. subscription services) by Jul 2026. Its 1.0 release reached ~1M concurrent players on Steam (analyst-estimated ~30.5M copies) | S49, S53 |
| F6 | Nintendo/The Pokémon Company sued Pocketpair over **patents** (not copyright) in Tokyo in Sep 2024; reported still pending in late 2026. Pocketpair changed its summoning from throwing to holding because of the case | S46, S48 |
| F7 | Nintendo's US "summon a sub-character to battle" patent had all 26 claims rejected in a non-final reexamination (2026) | S47, S54 |
| F8 | Pokémon fan games on Roblox (Pokémon Brick Bronze) were removed after rights-holder takedowns in 2018 | S52 |
| F9 | Roblox recommendations weigh 28-day retention and play-through signals; first-play bounce counts against a game | S40, S41 |

**Interpretations (OPINION, from the facts):**
- On Roblox in 2026 the biggest audiences are in **collect, earn and show off** loops (F1-F3), not in turn-based creature battling.
- The one dedicated catch-and-tame game we checked lost most of its players within months (F4). One data point is not a trend, but it is a warning that "creature collector with active play" is not automatically sticky.
- The Pokémon/Palworld audience is huge off-platform (F5). What draws them is **having a creature of your own with you** and **creatures that do things**, more than any particular battle system.
- That appeal can be captured without the most patent-sensitive mechanics (F6, F7).

## 2. The four directions
| | A. Migration Collection Simulator | B. Exploration Creature Collector | C. Creature Companion Adventure | D. Hybrid Creature Collection RPG |
|---|---|---|---|---|
| Core | Shared herds, sizes, sanctuary income, trading, Tracking (v2 C-lite) | Habitat exploration, rare conditions, tracking, sanctuary | Creatures follow you, abilities, exploration, optional tactical combat, creature levels | A's collectible economy + companions with abilities + exploration + optional co-op encounters |
| Crosses D-001 / D-005? | No | No | **Yes, both** (fighting, active utility) | **D-001 yes** (accompany, utility); D-005 only if combat is added |
| Biggest strength | Cheap, clear, social | Discovery depth | Strongest genre appeal | Broadest appeal, keeps the economy |
| Biggest risk | "Nothing to do" after an hour; weak Pokémon/Palworld pull | Solo, loses the shared moment | Cost, balance, IP proximity, power creep breaks collectible value | Scope creep: tries to be everything |

## 3. Scored comparison
Scores 1-5, 5 = best. All scores are **OPINION** informed by the facts above. "D-scoped" is direction D built to the MVP scope in [GAMEPLAY_V3_PROPOSAL](GAMEPLAY_V3_PROPOSAL.md): companions, field skills and co-op events, **no combat at launch**.

| Criterion | A | B | C | D (full) | D-scoped |
|---|---|---|---|---|---|
| Revenue potential | 3 | 3 | 4 | 5 | 4 |
| Audience size | 3 | 3 | 4 | 5 | 4 |
| Pokémon-audience appeal | 2 | 3 | 5 | 4 | 4 |
| Palworld-audience appeal | 1 | 2 | 4 | 4 | 2 |
| Grow a Garden-audience appeal | 4 | 3 | 2 | 4 | 4 |
| Viral potential | 3 | 3 | 4 | 4 | 4 |
| First-session engagement | 3 | 4 | 4 | 4 | 4 |
| D1 retention | 3 | 3 | 4 | 4 | 4 |
| D7 retention | 2 | 3 | 4 | 4 | 4 |
| D28 retention | 2 | 3 | 4 | 4 | 4 |
| Long-term progression | 2 | 4 | 5 | 4 | 4 |
| Trading demand | 4 | 3 | 3 | 4 | 4 |
| Social interaction | 4 | 2 | 4 | 5 | 4 |
| Content update cost (5 = cheap) | 4 | 3 | 1 | 2 | 3 |
| Development complexity (5 = simple) | 5 | 2 | 1 | 1 | 3 |
| Mobile performance (5 = safe) | 5 | 3 | 2 | 2 | 4 |
| Monetization opportunities | 3 | 3 | 5 | 5 | 4 |
| Competitive saturation (5 = open space) | 3 | 4 | 2 | 3 | 4 |
| IP risk (5 = low) | 5 | 4 | 2 | 3 | 4 |
| **Unweighted total (max 95)** | 61 | 58 | 64 | 71 | **72** |
| **Small-developer weighting** (max 220) | 148 | 136 | 141 | 158 | **168** |
| **Commercial-ceiling weighting** (max 195) | 114 | 117 | 146 | **158** | 148 |

- **Small-developer weighting** doubles or triples development complexity, content cost, mobile safety, IP risk, retention and first session.
- **Commercial-ceiling weighting** triples revenue, audience, Pokémon/Palworld appeal, D28 and monetization.
- Exact weights, in row order. Small developer: 2,2,1,1,2,2,3,3,3,3,2,2,2,3,3,3,2,2,3. Ceiling: 3,3,3,3,2,2,2,2,2,3,2,2,2,1,1,1,3,1,1.
- A different owner weighting can change the ranking.

### Why each direction scores as it does
- **A** is the safest build, but it has the weakest pull on the audience the owner now wants. Our creatures never leave the sanctuary, which for a Pokémon fan is the main thing missing.
- **B** deepens discovery, but finds are solitary and it drops the shared herd (approved D-003). It costs a lot (a bigger world) for less social pull than A.
- **C** has the strongest genre appeal and the deepest progression. But:
  - **Combat is the most expensive system in this list**: balance, AI, hit validation, per-ability animation on every rig, and a mobile frame budget.
  - It sits **closest to the patents in dispute** (summon-to-battle, F6/F7).
  - It puts creature **power** at the centre. Power creep then decides value ("which creature is meta"), which **undermines size, coat and rarity as collectible value**: the economy that is our differentiator.
  - The Roblox creature-battle space is crowded with fan-made Pokémon-likes, and the one catch-and-tame game we checked faded fast (F4).
- **D (full)** has the **highest theoretical ceiling**: companions bring the Pokémon/Palworld appeal, the collectible economy brings the Roblox collect-and-show audience (F1), and shared events bring the social and short-video moments. It is also the easiest of the four to bloat.
- **D-scoped** keeps almost all of D's appeal at roughly a third of its extra cost by **deferring combat**, and it lowers the IP risk.

## 4. Strongest potential for a small developer vs highest ceiling
- **Highest theoretical commercial ceiling: D (full)**, with C close behind. OPINION, based on audience breadth (F1, F5), not on any revenue figure.
- **Strongest potential for a small developer: D-scoped.** It proves the one thing A lacks (your creature, with you, doing something only it can do) without committing to combat. It keeps a clear path to full D if telemetry and the owner say so.

## 5. Recommendation
**Build D-scoped: "Call the Wild: one-of-a-kind creatures that walk with you."**

If my own budget depended on it, I would build this, for four reasons:
1. **It sells the fantasy the target audience wants** (a creature of your own, by your side, doing things) on top of the loop that **actually tops Roblox charts today** (collect, earn, show off, trade).
2. **It keeps every creature a valuable collectible.**
   - Abilities are **utility and access, not power**: a Pocket-size creature gets into burrows, a Colossal one moves boulders.
   - Size stays exciting **in both directions**, and no single "best" creature makes the rest worthless.
3. **It keeps what is distinctive:** shared migrations, permanent individual identity, and size as access rather than strength. It avoids the most patent-sensitive verbs: throwing to capture or summon, battling summoned creatures, riding.
4. **It is buildable:** about +35-50 dev-days and +20 art-days over the v2 plan (ASSUMPTION; see [GAMEPLAY_V3 §9](GAMEPLAY_V3_PROPOSAL.md#9-development-cost-and-complexity)), against an estimated +120-200 dev-days for combat.

**Combat:** not at launch.
- After launch, run a contained **co-op "Wild Trials" experiment** (non-violent, ability-based). Consider optional tactical encounters only if D28 telemetry shows companion use is high, *and* the owner changes D-005, *and* counsel has reviewed the design.
- The full reasoning is in [CREATURE_COMPANION_SYSTEM_V3 §5](CREATURE_COMPANION_SYSTEM_V3.md#5-combat-is-it-worth-it).

**What would change this recommendation:**
- If the prototype shows that companions and field skills don't raise session length or return rate over the A-only greybox, fall back to A + Tracking (v2), which is cheaper.
- If the owner accepts the cost and IP review for combat from day one, go to full D, but only after the prototype.
