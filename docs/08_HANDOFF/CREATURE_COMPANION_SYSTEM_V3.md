# Creature companion system v3

**Status: PROPOSED.** This needs the owner to amend **D-001** (APPROVED: "creatures are collectibles, not playable characters, fighters or workers") before any of it can be built. The proposal keeps the spirit of D-001:

> **V3.1 corrections (2026-12-10):** three tiers in this doc's ability table are wrong (Bumbleboar is Uncommon; Reedwhistle and Pinecub are Common), and "Pocket Bumbleboar 0.41×" is **Microscopic**. The corrected, complete 12-species mapping is in [COMPANION_SYSTEM_V3_1](V3_1/COMPANION_SYSTEM_V3_1.md). This doc is kept unchanged otherwise as the record.
- Creatures are **never playable characters** (the player never controls one).
- They are **never workers** (no production chains).
- They **do not fight** at launch.

They may **accompany** a player and use **one field skill**. D-005 (no survival, combat, crafting or workers) stays as is.

## 1. The question: what can a creature *do*?
Every candidate system was judged on four tests:
1. **Does it make a player want a *specific* creature?** This drives collecting and trading.
2. **Does it keep size, coat and rarity valuable**, without one creature becoming best at everything?
3. **Does it create social or short-video moments?**
4. **Is it cheap enough for a small team, on mobile?**

### Exploration
| System | Value | Cost | Verdict |
|---|---|---|---|
| **Follow the player** | High: the core fantasy ("my creature, with me"), constant show-off in every server | Low-medium (pathing, teleport-to-catch-up, idle animations on shared rigs) | **Build (MVP)** |
| Find hidden resources | Medium: if it finds *coins* it adds income outside the economy model | Low | **Build only as cosmetic caches** (decor pieces, journal stamps), not coins |
| Detect nearby creatures | High for Tracking: reveals clues | Low (it's a Tracking hint) | **Build (MVP)** as the Sniff skill |
| Reveal secret locations | High: "only a Pocket-size creature can get into this burrow" stories | Low per node (a prop + a size gate) | **Build (MVP)** with size gates |
| Interact with environmental objects | High: the visible "my creature did something" moment | Medium (one animation per skill verb per rig) | **Build (MVP)**: 4 verbs |
| Unlock traversal | Medium: riding and gliding are popular | High, plus **possible patent sensitivity** (press reports a later Palworld patch changed Pal gliding during the case; single outlet, VERIFY with counsel) | **Don't build.** Traversal at most as *bridges* a creature creates (e.g. a big creature pushes a log across a stream), never riding |

### Abilities
| Type | Proposal | Verdict |
|---|---|---|
| Passive ("Knack") | Small, informational or cosmetic: shows clue direction, a footprint trail, extra Journal hints | **Build (MVP)**, one per species, never income or odds |
| Active ("Field Skill") | One verb per species: **Sniff** (reveal clues), **Dig** (open burrows and buried caches), **Shove** (move boulders and logs), **Glow** (light dark hollows) | **Build (MVP)**: 4 verbs × shared rigs = cheap |
| Environmental interactions | Skill nodes placed in biome wedges and on tracks | **Build (MVP)** |
| Team synergies | Two players' companions combine skills at "Big Tracks" (e.g. Glow + Dig) | **Post-launch**, with Big Tracks |
| Rare-creature perks | Epic/Legendary get a **second cosmetic flourish**, not a stronger skill | **Build**: rarity stays about *status*, not power |

### Combat
See §5. Not at launch.

### Sanctuary
| System | Proposal | Verdict |
|---|---|---|
| Habitat specialization | Zones (Meadow/Wetland/Pine) already in v2: +match bonus | **Keep** |
| Creature interactions | Displayed creatures play, nap together, react to visitors; idle "friend pairs" | **Build** (cheap; it's animation, and it's great for screenshots) |
| Resource production | Creatures produce materials for crafting | **Don't build**: it turns creatures into workers (D-005), sits close to Palworld's base loop, and adds a second currency |
| Creature care | Pet, feed a treat (free, cooldown) → a short "happy" glow, and a growth tick shown | **Build, light**: no fail state, no neglect penalty (kids) |
| Sanctuary upgrades | Spots, habitat levels, zones (v2/v3 economy) | **Keep** |

## 2. The MVP companion design
- **One companion at a time.** You choose it at your sanctuary gate with the **Whistle**: the creature walks out to you. Nothing is thrown, carried in an item or summoned from an object.
- While it is your companion it is **not on display, so it earns nothing.** That is a real trade-off: showing off vs income.
- **Follows** at 6-10 studs. If it falls more than 60 studs behind, it catches up off-screen. On a phone the followers of other players beyond 120 studs show at LOD1.
- **Field Skill** (active, one per species, 4 verbs) used at **skill nodes** in the world: hold the context button by a node and your companion performs the verb. Results:
  - Clue reveals (Tracking).
  - Hidden encounters (a creature found by Dig or Glow).
  - Cosmetic caches (decor, journal stamps).
  - Shortcuts (Shove a log to make a bridge).
- **Knack** (passive, one per species): a hint or cosmetic.
- **Kinship** (per creature, cosmetic progression): rises with time spent as a companion and with skill uses. Levels unlock **companion cosmetics** (bandanas, flower crowns) and a Journal entry, **not stats.**
  - Kinship stays with the creature through trades, which adds provenance value: "Kinship 10 Gilded Clovertail".
  - This replaces the "companion training" sink idea: the v3 sim shows training is too small to be an economy sink anyway ([ECONOMY_SIMULATION_AUDIT_V3 §3](ECONOMY_SIMULATION_AUDIT_V3.md#3-economy-v3-results)).

## 3. Randomized size: valuable, never simply "bigger is better"
| Size class | What it adds | Why it isn't strictly better |
|---|---|---|
| Microscopic / Pocket | **Burrow and nook nodes** (Pocket-only hidden finds); Pocket Pal shoulder ride | Can't Shove |
| Tiny / Small | Small burrows; quicker Sniff pulse | Can't open the heaviest nodes |
| Normal | Every standard node | No exclusive nodes |
| Large / Huge | Bigger Shove (heavy logs); deeper footstep presence | Can't enter burrows |
| Colossal / Titanic | **Ancient boulders and old gates** (giant-only finds); slow, earth-shaking walk | Can't enter burrows; slower follow |

- **Rules:**
  - Size **gates access** to a minority of nodes (~20% of nodes have a size window; 80% accept any size). It never scales a number like damage or income from skills.
  - Both extremes have exclusive content, so a 0.3× and a 2.5× are both wanted.
  - Size classes are percentiles, so every species has its extremes, and Common extremes are useful too.
- Size stays **permanent and server-rolled** (D-002). Kinship, growth and cosmetics never touch it.

## 4. Abilities by species (MVP catalog example, original creatures)
| Species | Tier | Field Skill | Knack |
|---|---|---|---|
| Clovertail | Common | Sniff | Leaves a clover trail |
| Bumbleboar | Common | Dig | Snorts at buried caches within 15 studs |
| Reedwhistle | Uncommon | Glow | Hums near hidden nooks |
| Pinecub | Uncommon | Dig | Picks up a cosmetic pinecone |
| Mossmoose | Rare | Shove | Moss grows where it naps (cosmetic) |
| Sunstag | Epic | Glow | Morning light sparkle (cosmetic) |
| Grovehorn | Legendary | Shove | Flowers bloom along its path (cosmetic) |

Two species per verb means trading demand comes from *verbs × sizes × coats*: "I need a Pocket Digger for the burrows in Pine Ridge."

## 5. Combat: is it worth it?
**Evidence and reasoning (FACT vs OPINION marked):**
- FACT: Roblox's biggest 2026 audiences are in collect, earn and show-off loops (S42, S51). The catch-and-tame game we checked faded within months (S50).
- FACT: The most active patent dispute in this genre covers summon-and-battle and capture-throwing mechanics (S46-S48, S54).
- OPINION:
  - Combat would cost more than every other v3 system combined: an ability system with numbers, AI, balance, hit validation, per-rig attack animations, VFX and a mobile frame budget.
  - It would also make *power* the measure of a creature. Once players ask "what's the best creature", value collapses onto a few species, and size, coat and provenance stop mattering. That harms the collectible economy, which is our differentiator against both Pokémon-likes and Steal-a-style games.
- **Non-combat alternatives with the same "team-up" excitement:**
  - **Wild Trials** (co-op, timed, ability-based). Examples:
    - A storm sweeps a herd off the trail: players' companions Glow the way and Shove debris to guide it home.
    - A giant boulder fall blocks Lily Falls: three Shovers together clear it.
  - Success gives everyone a Journal stamp and a cosmetic, and the biggest helper gets a Records Board entry.
  - These reuse the field-skill verbs, so they need no new combat system.
- **Recommendation:** no combat at launch.
  - Launch with Wild Trials (1-2 at launch, more as live ops).
  - Re-evaluate optional tactical encounters at D28 using telemetry. Do it only if the owner changes D-005 and counsel reviews the design ([IP_DISTINCTIVENESS_V3](IP_DISTINCTIVENESS_V3.md)).

**If combat is ever added**, the guard rails are:
- Player-controlled actions with automatic creature assistance.
- Co-op versus the environment, never player versus player.
- No capture-by-defeat.
- Creature stats come from tier and Kinship, **never from size** (size stays access and looks).
- No summoning from thrown objects.

## 6. Commercial value summary
| Feature | Commercial value | Dev cost | Keep? |
|---|---|---|---|
| Companion follows you | **High** (core fantasy, show-off) | Low-medium | MVP |
| Field skills × size gates | **High** (demand for specific creatures) | Medium | MVP |
| Kinship + companion cosmetics | **High** (monetizable, no power) | Low | MVP/launch |
| Sanctuary interactions | Medium (screenshots) | Low | Launch |
| Wild Trials (co-op) | High (social, video) | Medium | Launch (1-2) |
| Team synergies / Big Tracks | Medium | Medium | Post-launch |
| Resource production | Low (and against D-005) | High | No |
| Riding / gliding traversal | Medium | High + patent risk | No |
| Tactical combat | Potentially high | Very high + IP + economy risk | Post-launch experiment at most |
