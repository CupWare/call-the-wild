# Core gameplay loop V4 (PROPOSED)

The loop direction is APPROVED (owner V4.0 brief). Its timings and rules are PROPOSED.

## 1. The loop
```
EXPLORE → SPOT a wild creature (species, size and coat visible; temperament shown by its behaviour)
  → READ its temperament → APPROACH calmly / SNEAK / FIGHT
  → PREPARE: weaken it, calm it with bait, or catch it unaware
  → DEPLOY a Wildbind Relic → server rolls → SUCCESS (bound) or FAILURE (creature reacts)
  → INSPECT (hidden trait revealed, never rerolled) → COLLECTION
  → TEAM (1 active + 2 support) → harder areas, Elites, bosses → materials and relics
  → SANCTUARY (display income, growth, trophies, Research, archive) → TRADE / CRAFT / UPGRADE
  → explore more dangerous bands and new biomes
```
**Balance guard:**
- **The sanctuary can't overshadow adventure.** Income buys sanctuary upgrades and decor, but never relics above Copper, and never combat power. Relics and boss access come from playing.
- **Combat can't make collection irrelevant.** Combat strength comes from *which individual* you bring (size, trait, growth stage), not from grinding levels. Capture is the only way to get new individuals apart from trading and migration herds.

## 2. A new player's first 15 minutes
| Minute | What happens | Teaches |
|---|---|---|
| 0-1 | Spawn in the Crossroads; the Ranger gives 3 Field Relics and points to the Meadow | Hub, goal |
| 1-3 | Peaceful glade: a Curious Clovertail walks up. Tap it, then tap **Capture**: the relic plants and unfolds, and the creature is bound (guaranteed first capture) | Target → Capture |
| 3-4 | The sealed relic opens on the spot: **Inspect** reveals size ("Among the largest 4% of Clovertails") and generates the hidden trait on the spot: a tiered reveal, Common to Mythical ([traits V4.1](TRAIT_RARITY_SYSTEM_V4_1.md#8-inspection-screen)) | Inspection excitement |
| 4-6 | Set it as your **lead companion**; it follows you. Its size gives a small perk | Companion |
| 6-9 | Middle band: a Skittish Dandelynx flees. Bait or sneak (crouch button) gets close; capture at full health with bait | Temperament, peaceful capture |
| 9-12 | Outer band: an Aggressive Bumbleboar charges. The red telegraph tells you to **Dodge**; the companion auto-attacks; the special staggers it; at low health the Capture button pulses | Combat + weakened capture |
| 12-15 | Walk home to your plot (~20 s). Place the creatures on display spots, watch income tick, compare the cards | Sanctuary, comparison |

## 3. Session shapes (ASSUMPTION; measure in the prototype and the vertical slice)
| Player | Session | Typical content |
|---|---|---|
| Casual (1 × 20 min/day) | Collect offline income, a band loop with 3-5 capture attempts, display | Peaceful and skittish captures |
| Regular (2 × 30 min) | Plus an Elite hunt, craft Copper/Verdant, 1 trade | Weakened captures, crafting |
| Dedicated (3 × 45 min) | Plus a world boss, Guardian attempts with friends, trading | Bosses, rare-hunting |

## 4. What counts as progress
1. **Collection:** species × size class × coat × traits (Field Journal pages, records board).
2. **Team power:** the individuals you own, and their growth stage. **No XP levels** (avoids an RPG stat system).
3. **Access:** biome unlocks by Journal milestones (Wetland at 6 species caught, Pine Ridge at 10). Guardians need a team of the right size roles.
4. **Sanctuary:** spots, habitats, trophies, decor.
5. **Market:** relics and rare individuals.
