# Trait rarity system V4.1 (PROPOSED; every probability and effect value awaits owner approval)

> **V4.2 validation:** [TRAIT_RARITY_VALIDATION_V4_2](TRAIT_RARITY_VALIDATION_V4_2.md) corrects the numbers and rules below. The changes are marked **V4.2**: spawn-weighted visual odds, Ironhide 4%, and new rules for Gentle Hands, Echo, Kindred, Herdcaller and Wildheart. It also adds stacking rules and the wild/owned rule for visual traits. Every value is still PROPOSED.

V4.1 extends the V4 two-slot design ([HIDDEN_TRAIT_SECURITY_V4](HIDDEN_TRAIT_SECURITY_V4.md)) into one trait architecture with **two categories** and **six rarity tiers**. It replaces the V4 trait list; there's no second trait system.

**Simulation:** [trait_rarity.py](../../tools/sim/v4_1/trait_rarity.py), output in [trait_rarity_output.txt](../../tools/sim/v4_1/trait_rarity_output.txt). It ran in V4.1 and its self-checks passed. The first catalogue draft *failed* the power-balance check (a Mythical trait was 1.5× the best Rare/Epic at skirmishing) and was retuned.

## 1. Category is not tier
| | **Visual trait** | **Hidden trait** |
|---|---|---|
| Changes appearance | Yes: reusable appearance parts | Never |
| When generated | Server, at **wild spawn** | Server, at the **first valid owner inspection**. Not at spawn, not at capture |
| Visible before capture | Yes | No: neither identity nor tier exists yet |
| Stored in | The mint record (immutable) | A write-once **reveal record** beside the mint record |
| How many per creature | 0 or 1: **one weighted draw** over the species' eligible traits plus "none" (V4.2.1). **4.69% of wild spawns have one, 95.31% none** (4.83% of captures); V4.1 said ~7.6% | Exactly 1 once inspected (every creature gets one; Common tier is mild) |
| Tiers used | Uncommon to Mythical | Common to Mythical |

**The tier says how rare a trait is, not which category it's in:** a Rare visual trait and a Rare hidden trait are equally rare in their own category.

**Tiers:** Common, Uncommon, Rare, Epic, Legendary, Mythical. Card colours are grey, green, blue, purple, gold, and an iridescent shift for Mythical. Each tier also has a shape icon, so colour-blind players can read it.

## 2. Hidden trait catalogue (PROPOSED)
**Design rule:** higher tiers are **broader, more unique or a new mechanic**, never simply more damage. The sim asserts, for six jobs (income, swarm, skirmish, brute, exploration, capture):
- the best Legendary/Mythical trait is at most 1.25× the best Rare/Epic trait;
- no trait is the single best at more than two jobs;
- no trait gives more than +25% in any job.

| Tier | Trait | Effect (owned creatures only) | Job it's best at |
|---|---|---|---|
| Common | **Hardy** | +3% max health | — |
| Common | **Forager** | +8% gathered materials while it's the lead | Exploring (minor) |
| Common | **Homebody** | +5% own sanctuary income | Income (minor) |
| Common | **Steady** | Stagger and Slow last 20% shorter on it | — |
| Uncommon | **Keen** | Sees Ambush creatures and hidden nodes at 1.5× range; +10% precision | Exploring |
| Uncommon | **Swift** | −8% special cooldown | — |
| Uncommon | **Herdmate** | +2% income to same-zone creatures (cap +10%) | Income |
| Rare | **Thrifty** | +20% own sanctuary income | **Income (best)** |
| Rare | **Iron Will** | −14% damage taken while below 50% health | Brutes |
| Rare | **Pathfinder** | Shows hidden burrows and material caches within 60 studs | **Exploring (best)** |
| Rare | **Gentle Hands** | Bait lasts twice as long; **V4.2:** a failed capture keeps the relic 25% of the time (was: condition ×1.12, which overlapped Tamer's Calm under the ×2.0 cap) | Relic efficiency |
| Epic | **Fortune Keeper** | +1 extra *material* roll on Elite and boss chests; +8% gathering | Exploring |
| Epic | **Pack Leader** | Support-creature bonuses +25% (still inside the +30% support cap) | Swarms |
| Epic | **Second Wind** | Once per fight, at 25% health: heals 20% and clears status | **Brutes (best)** |
| Legendary | **Eternal Bond** | Grows with time spent as your lead: up to **+9% damage and +9% health** after 10 h in total (V4.2.2: narrowed from "all combat stats" to what the sims model). Never decays; no daily streak | Even, all fights |
| Legendary | **Echo** | Its special repeats 1 s later at 40% power, **on the primary target only (V4.2)** | **Swarms (best)** |
| Legendary | **Tamer's Calm** | Docile, Curious and Skittish creatures within 20 studs don't flee; peaceful-capture condition ×1.15 | **Capture (best)** |
| Mythical | **Wildheart** | **Once per 30 min of play (V4.2; was once per biome visit)**, the server points to the nearest existing notable creature (size or visual trait; never announced species spawns) | Exploring |
| Mythical | **Kindred** | When its special lands, each support strikes the primary target for 40 power; Glow and Sniff supports also mark that target only (+10% damage taken for 4 s, per-target, refreshes, never stacks; V4.2.1). **Never adds a second control (V4.2)** | Team synergy |
| Mythical | **Herdcaller** | **One additional calm capture attempt per active hour** (V4.2.1 wording; an attempt at normal odds that uses a relic, max 4 a day, 1 banked; V4.1's 2 per herd gave +73% catches) | Migration |

**Stacking (V4.2):** bonuses add within a stat, then pass through a soft cap. Traits act from the lead only; supports give only their verb bonus. Full rules in [V4.2 §6](TRAIT_RARITY_VALIDATION_V4_2.md#6-combined-attribute-stacking).

**Rules that stop snowballing:**
- No trait changes the odds of traits, sizes or coats.
- No trait adds coins directly beyond its income percentage.
- Every effect goes through the V4 combat and capture caps.

**Renames from V4:** Resilient → Iron Will, Fortunate → Fortune Keeper. Keen and Swift are kept with smaller values. Night Glow moves to the visual trait **Luminous**. V3 mint records keep their own names and `gen_version`.

## 3. Visual trait catalogue (PROPOSED)
| Tier | Trait | Look (reusable parts) | Gameplay (owned creatures) | Chance per wild spawn | Species pool |
|---|---|---|---|---|---|
| Uncommon | **Verdant** | Leaf and moss clusters (one attachment kit per rig) | Skittish creatures detect you at −25% range while it's your lead; +12% fibre and sap | 3.0% | Meadow and Pine Ridge species |
| Uncommon | **Luminous** | Emissive marking decals (replaces Night Glow) | Lights dark caves and Glow mechanics; +8% income averaged (night bonus) | 2.5% | Meadow and Wetland species |
| Rare | **Frostbound** | Frost-crystal attachments plus a pale tint | Basic hits apply Slow for 1 s | 1.0% | Pine Ridge and Wetland species |
| Rare | **Ironhide** | Armour-plate attachments | −12% damage from charges and area hits | **4.0% (V4.2; 1% made it nearly Legendary-rare)** | Four-legged large rigs |
| Legendary | **Aurum** | Golden crystal growths (one material swap on a shared crystal kit) | +15% own income; its trophies shimmer on display | 1 in 2,000 | Every species |
| Mythical | **Astral** | Star-field coat overlay + one light particle trail (the only VFX) | Reveals rare material nodes at night; its special leaves a 3 s star trail | 1 in 20,000 | Every species |

**Cost control:** four attachment kits × two rigs, plus decals, tints and one shared crystal kit, cover every visual trait. Rarity is shown by the card and the tier colour, not by expensive effects.

**Visual traits in the wild (V4.2 rule):**
- **Body effects** apply in the wild exactly as when owned. A Frostbound wild creature slows you; an Ironhide one shrugs off charges.
- **Owner effects** (income, gathering, node reveals, the player's stealth) apply only when owned.
- No visual trait changes capture odds.

The per-trait table is in [V4.2 §7](TRAIT_RARITY_VALIDATION_V4_2.md#7-visual-traits-in-the-wild-one-consistent-rule).

## 4. Probabilities: three tier tables compared (hidden traits, from the sim)
Assumption: 1,000 daily players catch 3,850 creatures a day (Casual 1.3, Regular 4, Dedicated 12 per player, from the V4 relic sim).

| Table | Common | Uncommon | Rare | Epic | Legendary | Mythical | Regular owns ≥ 1 Legendary by day 180 | Regular owns a Mythical | Casual owns a Mythical | Copies of each Mythical trait after 180 days, per 1,000 daily players |
|---|---|---|---|---|---|---|---|---|---|---|
| A soft | 50% | 28% | 14% | 6% | 1.8% | 0.2% | 100% | 78% | 39% | 485 |
| B steep | 60% | 25% | 10% | 4% | 0.9% | 0.1% | 100% | 53% | 22% | 245 |
| **C very steep (recommended)** | 62% | 25% | 9.5% | 3% | 0.45% | 0.05% | 97% | **31%** | **12%** | **124** |

Within a tier, each trait is equally likely.

**Finding:** players catch a lot (a Regular makes ~720 catches in 180 days), so a 1% tier isn't rare to an active player. Under A or B almost every Regular owns a Mythical-tier trait within six months.

**Recommendation: C.** Full table C results for 30, 90 and 180 days, and the partial-inspection scenario, are in [V4.2 §1 and §4](TRAIT_RARITY_VALIDATION_V4_2.md#1-corrected-table-c-results-all-captured-creatures-inspected).
- Mythical stays a story ("about one in three Regulars has found one").
- Legendary is common enough that most players get to use one.
- **Trade value comes from combinations:** the right trait on the right species and size (e.g. an Echo Titanic) is far rarer than the tier alone.

**Hoarding sealed creatures for events gains nothing.** The tier table a creature uses is **stamped at capture** (`hiddenTable` in the mint record). Inspecting it during a later event doesn't change its odds.

**Stamping is not generating (V4.2.2 clarification).** Capture records only *which table and table version* the first inspection will use. The hidden trait does not exist until the first valid inspection generates it, saves it and only then shows it. Reinspection returns the stored trait. A sealed creature has no hidden trait and no hidden-trait bonus.

## 5. Species pools, events and bosses
| Option | Proposal | Why |
|---|---|---|
| Hidden traits: species-independent or species-specific | **Independent:** every species can roll every hidden trait | Every species stays worth inspecting; less content to balance |
| Visual traits: species pools | **Specific for Uncommon/Rare** (by biome or rig); **universal for Legendary/Mythical** | Biome identity and cross-biome trading ("no Frostbound Sunstag exists"); every species can carry a crown jewel |
| Event modifier | Creatures captured during an announced event get the **event table** stamped: Epic+ weights ×2 (about 5% of catches). Events may add a themed visual trait to a biome pool for their duration. They never raise Aurum or Astral odds | Events matter without devaluing old collections |
| Boss opportunities | Guardian captures get the **Guardian table**: Rare floor; Rare 60%, Epic 28%, Legendary 10%, Mythical 2% | A reward for the hardest captures. No boss-exclusive traits (that would make bosses a mandatory chore for completionists) |
| Trading | The sealed card shows its stamped table ("Sealed: standard / event / Guardian table") and that table's tier odds | Sealed creatures trade at an honest expected value; a revealed Mythical is a fixed asset |

## 6. Generation flow
```
Wild spawn (server): species, z, coat, visualTrait, temperament  -> replicated: visible fields only
Capture (server, atomic): mint record {…, visualTrait, hiddenTable: "std_v1" | "event_<id>_v1" | "guardian_v1"}
                          reveal record: none yet. Card shows "Hidden trait: sealed"
First valid Inspect (server):
  checks: owner, creature not in a trade or mid-inspect, rate 1/s, no reveal record yet
  roll:   tier from the stamped table, then trait in tier, from a server Random (not seeded from client data or time)
  write:  reveal record {hiddenTrait, tier, gen_version, table, inspected_by, time, server_id, checksum}
          SAVE FIRST (ProfileStore update committed), THEN reply to the client
Later Inspect: returns the stored record. Never rolls again
Trade while sealed: the creature moves with no reveal record; the new owner's first inspection generates it
```
**Save-then-show** blocks the main new exploit: inspect, dislike the result, force a crash or server hop before autosave, and roll again. The client never sees a result that isn't saved. A save failure means no reveal; the client can retry.

## 7. Collectible value: separate dimensions, never one fake probability
| Dimension | Shown as | Exact? |
|---|---|---|
| Species rarity | "Species: Rare tier" + spawn-table odds | Exact for spawning |
| Size rarity | "Among the largest 0.80% of Pinecubs" | Exact (V3.2.2) |
| Coat rarity | "Dusk, 1 in 40" | Exact |
| Visual trait | "Frostbound (Rare), 1 in 100 in its pool" | Exact; part of mint odds |
| Hidden trait | "Iron Will (Rare), 1 in 42 from the standard table" | Exact for that table; **not** multiplied into mint odds (it didn't exist at mint) |
| Temperament | "Territorial" + the species table share | Exact |
| Provenance | "Wild capture, Copper Relic, 22% health, attempt 2, Pine Ridge" | Record, not odds |

**Collectible rank:** a combined index may rank creatures in the Journal. It's labelled "Collectible rank", never "1 in X" or "odds".

## 8. Inspection screen
**Before the first inspection:**
- Species, exact size, size percentile, coat, visual trait and its tier, temperament and generation history are all shown.
- The hidden slot shows only "Sealed" and the stamped table name. **No tier colour or icon.**

**The reveal (server result arrives first, then the client plays it):**
1. The relic seal glows.
2. Cracks spread; the build-up lasts 1.5 s for Common up to 4 s for Mythical. The tier is already decided, so the timing reveals nothing early.
3. The tier gem lights in its colour and shape.
4. The trait name and icon appear.
5. The ability text shows exact numbers ("−14% damage taken below 50% health").
6. Legendary and Mythical get a server-wide toast if the owner opted in ("Maya revealed a Mythical Kindred Clovertail!").

Replays are skippable. The first reveal plays in full once.

**After the reveal the card shows:**
- species;
- exact size and percentile;
- coat;
- visual trait and tier;
- hidden trait and tier;
- the ability details for both traits and the size role;
- generation history: the mint record, the reveal record ("Revealed by Maya, 2027-02-03, standard table") and the trade log.

## 9. Prototype subset
- **Visual:** Verdant and Luminous.
- **Hidden:** one trait per tier (Hardy, Swift, Iron Will, Second Wind, Echo, Kindred), with **test odds** (all tiers boosted so testers see each tier). Labelled as test values, never balance.
- Purpose: measure reveal excitement and whether players can tell what each trait does.
