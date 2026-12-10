# Creature temperament V4 (PROPOSED)

**What temperament is:** how a wild creature behaves towards players. Each individual rolls it once, at spawn, from its species' distribution, and keeps it forever (it's stored in the mint record).

**What it isn't:** a trait. The temperament roll is **independent of every trait roll**, and no hidden trait changes how a wild creature behaves (see [HIDDEN_TRAIT_SECURITY_V4 §3](HIDDEN_TRAIT_SECURITY_V4.md#3-dormant-in-the-wild-rule)). Watching behaviour teaches players a species' personality, but never one creature's hidden trait.

## 1. The six temperaments
| Temperament | Wild behaviour | Detection | Capture route | Peaceful? |
|---|---|---|---|---|
| **Docile** | Grazes, wanders slowly; fights back only if hit | none (no alert state) | Walk up, deploy. Bait ×1.5 | Yes |
| **Curious** | Walks towards players within 30 studs, sniffs, follows for up to 20 s | 30 studs, 360° | Let it come; deploy. Bait ×1.5 | Yes |
| **Skittish** | Flees when a player enters its alert radius; runs to cover, returns after 30 s | 40 studs, 120° cone (20 studs when the player crouches) | Sneak (crouch halves detection), bait to hold it in place, or Small/Tiny companions corner it | Yes (with skill) |
| **Territorial** | Ignores players outside its nest ring (25 studs); warns (posture + sound, 2 s), then attacks those who stay | Nest ring 25 studs | Leave and come back with bait, or fight | Partly |
| **Aggressive** | Charges any player it sees | 45 studs, 140° cone, line of sight | Fight and weaken (peaceful capture unavailable) | No |
| **Ambush** | Hidden (burrowed, submerged, in foliage); bursts out when a player enters 12 studs | 12-stud trigger; reveal hint: a rustle VFX 1 s before | Fight; a Keen companion spots it at 24 studs | No |

## 2. Distribution per species (MVP catalogue; ASSUMPTION)
| Species | Tier | Habitat | Docile | Curious | Skittish | Territorial | Aggressive | Ambush |
|---|---|---|---|---|---|---|---|---|
| Clovertail | C | Meadow | 45% | 35% | 15% | 5% | — | — |
| Bumbleboar | U | Meadow | 10% | 5% | 5% | 40% | 40% | — |
| Dandelynx | R | Meadow | — | 15% | 60% | 10% | 5% | 10% |
| Sunstag | E | Meadow | 20% | 10% | 40% | 30% | — | — |
| Reedwhistle | C | Wetland | 30% | 40% | 30% | — | — | — |
| Lilypaw | U | Wetland | 15% | 15% | 20% | 10% | — | 40% |
| Mossmoose | R | Wetland | 40% | — | — | 45% | 15% | — |
| Tidewing | E | Wetland | — | 20% | 50% | — | 15% | 15% |
| Pinecub | C | Pine Ridge | 25% | 35% | 20% | 20% | — | — |
| Barkbeak | U | Pine Ridge | — | 20% | 30% | 20% | 10% | 20% |
| Ridgehorn | R | Pine Ridge | — | — | 10% | 40% | 50% | — |
| Grovehorn | L | Pine Ridge | 30% | 10% | — | 50% | 10% | — |

Each species has at least one peaceful route, so pacifist play can collect the whole catalogue (more slowly for Rares). The middle and outer **map bands** weight spawns towards the less peaceful temperaments ([WORLD_MAP_V4](WORLD_MAP_V4.md)).

## 3. Behaviour rules
- **Threat response:** an alert creature reacts by temperament: it approaches (Curious), flees (Skittish), warns then attacks (Territorial), or attacks (Aggressive/Ambush). Damage turns Docile/Curious into "defending" for 20 s: they fight back at 50% aggression, then calm down.
- **Aggression triggers:** sight cone + line of sight (raycast) for Aggressive; nest ring for Territorial; proximity for Ambush; any damage for all.
- **Flee:** move to the nearest cover node away from the threat at 1.3× walk speed for 6 s. Stamina means a flee lasts at most 3 times a minute. A Skittish creature that has fled 3 times despawns ("left the area"), which ends endless chasing.
- **Return to habitat (leash):** beyond 80 studs from its spawn point, or 12 s without a target, the creature walks home, regains health at 10%/s and resets aggro. Captures can't happen during the return walk (prevents pulling creatures into safe zones).
- **Groups:**
  - Packs of 2-4 share alert state within 20 studs: Aggressive packs join the fight, Skittish packs scatter together.
  - Herds (migration) move as one; their members are Docile/Curious only.
- **Safe zones:** the hub, sanctuary plots and camps. Wild creatures never enter them, and any creature chasing a player stops at the edge.

## 4. Multiplayer
- **Priority tag:** the first player to damage a creature, or to start a calm approach with bait, gets a **30 s capture priority** shown above it. Party members share it. Others can help fight; if the tagger leaves or 30 s pass without an attempt, the tag lapses. This stops capture sniping of weakened creatures (an ASSUMPTION; the prototype tests it with 2-4 players).
- **Aggro:** the target is whoever did the most damage in the last 5 s. Proximity breaks ties. A creature never switches more than once every 3 s (readable).
- **Spawn fairness:** rare spawns are server-wide events that every player can see on the minimap 10 s after they appear. No private spawns.

## 5. Respawn
- Each spawn point has a species table and a timer (Common 60 s, Uncommon 120 s, Rare 300 s after being emptied).
- Epic and Legendary spawn on server schedules (1 Epic per biome per ~20 min, Legendary ~1 per hour per server), announced by ambient cues.
- Population cap: **40 active wild creatures per server**, at most 15 per biome.

## 6. Server authority
- The server rolls species, size, coat, visual trait and temperament at spawn. The hidden trait doesn't exist until the owner's first inspection ([TRAIT_RARITY_SYSTEM_V4_1](TRAIT_RARITY_SYSTEM_V4_1.md#6-generation-flow)).
- It runs the AI state machine (Idle → Alert → Approach / Flee / Warn / Attack → Return), owns the creature's physics (network ownership stays with the server), and decides every hit.
- Clients only animate what the server replicates.

## 7. Performance
- **AI tick rates:** 5 Hz within 60 studs of a player, 1 Hz to 200 studs, asleep beyond (only the timers run).
- **Raycasts:** line-of-sight checks only against players inside the detection radius, at most every 0.5 s per creature.
- **Movement:** server-side movers on simple rigs. Path following uses precomputed waypoint graphs per band, not live pathfinding, for 40 creatures.
- **Budget (VERIFY in the prototype):** ≤ 3 ms server AI per heartbeat with 40 creatures and 8 players.
