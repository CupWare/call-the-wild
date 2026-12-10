# Creature system

Status: **PROPOSED** unless noted. Approved: creatures are collectibles (D-001); permanent size (D-002).

## 1. Anatomy of a creature
Every owned creature = **species** + four immutable birth attributes + a few mutable fields.

| Field | Immutable? | Example | Purpose |
|---|---|---|---|
| `uid` | yes | GUID | Ownership, trade journal, dupe detection |
| `species` | yes | `clovertail` | Catalog lookup |
| `sizeRoll`, `percentile`, `sizeClass`, `distVersion` | yes | 1.942, 0.99941, Colossal, 1 | Signature value ([size](SIZE_RANDOMIZATION.md)) |
| `coat` | yes | Gilded | Visual rarity ([perks & mutations](PERKS_AND_MUTATIONS.md)) |
| `trait` | yes | Thrifty / none | Utility rarity |
| `bornAt`, `origin`, `firstOwner` | yes | 2027-03-02, migration-leader, userId | Provenance: "Original claimer: Maya" adds collector value |
| `paidOrigin` | yes | false | Policy gating for trades [S07] |
| `growSeconds` | mutable | 5400 | Growth stage |
| `nickname`, `locked`, `spot` | mutable | "Big Ted", true, 4 | Player customization |

## 2. Species tiers and catalog odds
Catalog odds = share of all creatures generated (from migration tables in [MIGRATION_EVENTS](MIGRATION_EVENTS.md)); recomputed whenever those tables change.

| Tier | Where from | Catalog odds | Base income (coins/s, Adult, Normal) |
|---|---|---|---|
| Common | Followers | ~1 in 2 | 1 |
| Uncommon | Followers | ~1 in 4 | 3 |
| Rare | Followers (8%) and Leaders | ~1 in 7 | 10 |
| Epic | Leaders | ~1 in 32 | 35 |
| Legendary | Leaders (2% normal, 12% Grand) | ~1 in 280 | 120 |

## 3. MVP species (12) (names and designs PROVISIONAL, pending IP checks IP-02/IP-03)
| ID | Name | Tier | Habitat | Base rig | Concept (original; real-animal + plant inspiration) | Variance |
|---|---|---|---|---|---|---|
| clovertail | Clovertail | Common | Meadow | Quad-S | Round rabbit-like grazer, clover-leaf ears | High |
| bumbleboar | Bumbleboar | Uncommon | Meadow | Quad-S | Fuzzy piglet with soft amber stripes, tiny wings that don't fly | Standard |
| dandelynx | Dandelynx | Rare | Meadow | Quad-S | Lynx with a dandelion-puff mane that sheds seeds | Standard |
| sunstag | Sunstag | Epic | Meadow | Quad-L | Deer whose antlers bloom with sunflower discs | Low |
| reedwhistle | Reedwhistle | Common | Wetland | Bird | Small wader with a reed-like crest | High |
| lilypaw | Lilypaw | Uncommon | Wetland | Quad-S | Otter with a lily-pad tail | Standard |
| mossmoose | Mossmoose | Rare | Wetland | Quad-L | Moose with moss-carpeted antlers and dripping fern beard | Standard |
| tidewing | Tidewing | Epic | Wetland | Bird | Crane whose wing-tips trail ribbons of water | Low |
| pinecub | Pinecub | Common | Pine Ridge | Quad-S | Bear cub with pinecone-scale back | High |
| barkbeak | Barkbeak | Uncommon | Pine Ridge | Bird | Owl-woodpecker with bark-textured feathers | Standard |
| ridgehorn | Ridgehorn | Rare | Pine Ridge | Quad-L | Mountain goat with spiral stone horns | Standard |
| grovehorn | Grovehorn | Legendary | Pine Ridge | Quad-L | Great elk whose antlers are a small living tree with a glowing hollow | Low |

Habitats map to sanctuary zones (matching gives +25% income) and to the trail gate a herd enters from.

## 4. Growth (D-011)
| Tier | Young → Adult | Adult → Elder | Notes |
|---|---|---|---|
| Common | 15 min | 4 h | |
| Uncommon | 20 min | 6 h | |
| Rare | 30 min | 10 h | |
| Epic | 1 h | 18 h | |
| Legendary | 2 h | 24 h | |

- Growth time counts while **displayed** in the sanctuary, online *and* offline. Creatures in storage don't grow, which is a reason to display.
- Stage effects: **Young** visual ×0.6, income ×0.5 · **Adult** ×1.0, ×1.0 · **Elder** ×1.0 visual, ×1.25 income + species Elder cosmetic (e.g. Grovehorn's tree blossoms).
- Growth persists through trades (an Elder Grovehorn is a premium trade).
- Why this design: it gives a reason to return (elders finishing overnight) without touching the collectible size roll, and it costs no extra models (just a scale and one cosmetic attachment).

## 5. Rarity score
A single "1 in N" on every inspection card:
```
N = tierOdds × sizeClassOdds × coatOdds × traitOdds
```
`sizeClassOdds` for Normal = 1 (so plain creatures show the tier odds only). `traitOdds` = odds of that specific trait (1 in 30-50) or 1 for none.
Example: Colossal (1,111) Gilded (400) Clovertail (2) → **1 in 888,800**.

> **Correction (V3.2.1, PROPOSED):** this product uses the class share instead of the exact size and leaves out the named species, the trait and the acquisition source. It isn't the probability of any real event. See [SIZE_RARITY_CORRECTIONS](../08_HANDOFF/V3_2_1/SIZE_RARITY_CORRECTIONS.md).
Purpose: makes rarity instantly comparable across all axes and gives traders a common language. It is **not** a price; the market decides prices.

## 6. Creature data definition (catalog row)
See [DATA_MODEL](../03_TECHNICAL/DATA_MODEL.md#species-catalog) for the Luau schema. MVP fields:
`id, name, tier, habitat, rig, baseScale, variance, baseIncome (from tier), growth (from tier), elderCosmetic, modelAsset, palette, nightOnly, enabled`.
**Deferred** (post-MVP, add when a feature needs it): perk pools per species, mutation compatibility lists, animation overrides, seasonal flags, lore text.

## 7. Content cadence
MVP 12 species. Each content update: +1 habitat or +4 species (1 Common, 1 Uncommon, 1 Rare, 1 Epic/Legendary), reusing rigs. See [LIVE_OPERATIONS](../05_BUSINESS/LIVE_OPERATIONS.md).
