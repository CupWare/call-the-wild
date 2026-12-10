# Size rarity: final proposal (V3.2)

**Status: PROPOSED.** Approved and unchanged: **D-002**, every creature's size is server-rolled, permanent and immutable; growth is separate.
- Code: [size_rarity.py](../../../tools/sim/v3_2/size_rarity.py).
- Output: [size_rarity_output.txt](../../../tools/sim/v3_2/size_rarity_output.txt) (exact formulas, plus 10M rolls per σ).
- Earlier records kept: [SIZE_RANDOMIZATION](../../02_GAME_DESIGN/SIZE_RANDOMIZATION.md) (v1), [V3.1 audit](../V3_1/SIZE_AND_SUPPLY_AUDIT.md).

## 1. Decisions in this document
| # | Proposal | Replaces |
|---|---|---|
| S1 | **One σ = 0.20 for every launch species** (option A). The variance field is kept only for clearly marketed event species, never Epic or Legendary | v1 per-species Low/Standard/High |
| S2 | **Store `z`** (the normal draw, full precision) at birth, alongside the existing immutable fields | v1's 6-decimal percentile, which can't rank anything rarer than ~1 in 2 million |
| S3 | **Exact rarity per creature** from `z`, shown as "1 in N" (§3) | Class-only odds in the rarity score |
| S4 | Size income: **1 / 1.1 / 1.35 / 1.75 / 2.5** (Normal / Small-Large / Tiny-Huge / Pocket-Colossal / Microscopic-Titanic) | v1 up to 5×, V3.1 up to 2× |

## 2. One σ vs species variance
Classes are percentile-based in both options, so 1 in 10,000 of every species is Titanic either way. The difference is what a size **number** means.

| | **A: one σ 0.20** | B: Low 0.15 / Standard 0.20 / High 0.25 (v1 catalog) |
|---|---|---|
| "Bigger number = rarer" across species | **Yes**: 2.0× is 1 in 3,782 for every species | No: 2.0× is 1 in 360 for Clovertail and 1 in 523,657 for Grovehorn |
| The 2.85× anchor | **1 in 12,227,473 for every species** | Clovertail, Reedwhistle, Pinecub: 1 in 71,468. Sunstag, Tidewing, Grovehorn: 1 in 6.9 × 10¹¹ (never) |
| ≥ 2.85× per year at 100k DAU (one Common species) | **7.5** (a genuine event) | **1,274** (routine) |
| ≥ 2.0× Grovehorns per year at 100k DAU | 561 | 4 |
| Titanic starts at | 2.10× (all) | 2.53× (High) / 2.10× / 1.75× (Low) |
| Visual drama | Same spread everywhere | Commons more dramatic; **Epic/Legendary giants barely look giant** |
| Per-species identity | From silhouette, verb and signature | Also from spread |
| Performance (giant big-body rigs) | Quad-L Titanics up to ~2.5× in practice | Lower for Low species |

**Recommendation: A.**
- The owner wants individual sizes to carry trading value. That needs one rule players can learn and trust: "2.5× is about 1 in 400,000, whatever the species."
- Under B, the Commons that flood the market get the biggest sizes, and the Legendaries everyone chases can never be headline giants. That's backwards for desirability (the same finding as v2 review R-07).
- **Risk of A:** large Quad-L creatures at 2.5×+ are big. Cap collision and camera scale per rig (visual scale stays immutable; only the collision proxy is capped). Performance test in [PROTOTYPE_REVISED](PROTOTYPE_REVISED.md).

## 3. Exact rarity of one creature
**Stored at birth:** `z` (double precision).

**Derived:**
- `size = clamp(exp(0.20·z), 0.25, 4.0)`;
- class from the percentile bands (unchanged);
- the v1 `pc` field (`Φ(z)`, kept for compatibility).

| Quantity | Formula | Use |
|---|---|---|
| One-sided tail (on its own side) | `t = Φ(−\|z\|)` | Card: "1 in N this big" or "this small" |
| Upper tail | `Φ(−z)` for z > 0 | Records: biggest |
| Lower tail | `Φ(z)` for z < 0 | Records: smallest |
| Size extremeness (both sides) | `2t` | Rarity score; comparing a giant with a runt |
| Size odds in the rarity score | `1 / (2t)`; equals 1 at the median, so normal creatures add nothing | Trade UI |

**Examples at σ 0.20** (from the output file):
| Size | Class | v1 6-decimal percentile | **One-sided: 1 in** | Both sides: 1 in |
|---|---|---|---|---|
| 2.11× | Titanic | 0.999906 | **10,589** | 5,294 |
| 2.30× | Titanic | 0.999984 | **64,108** | 32,054 |
| 2.50× | Titanic | 0.999998 | **433,130** | 216,565 |
| 2.85× | Titanic | **1.000000** | **12,227,473** | 6,113,737 |
| 3.00× | Titanic | **1.000000** | **50,629,671** | 25,314,836 |
| 0.47× | Microscopic | 0.000080 | **12,505** | 6,253 |
| 0.41× | Microscopic | 0.000004 | **241,746** | 120,873 |
| 0.351× | Microscopic | 0.000000 | **12,112,174** | 6,056,087 |

So a 2.11× and a 2.85× Titanic are no longer equal: about 1 in 10.6k against 1 in 12.2M. The v1 6-decimal percentile can't tell 2.85×, 3.0× and 4.0× apart: all store as 1.000000.

### What players see
| Place | Shows |
|---|---|
| Herd preview and quick card | Size `2.31×` and the class badge (**Titanic**). Short, readable while running |
| Inspection card | `2.31× · Titanic · 1 in 64,108 this big`, a bell-curve bar with the creature's mark, and "Bigger than 99.9984% of Clovertails" |
| Rare-size flourish | Anything rarer than 1 in 100,000 gets a gold size label and a server announcement when claimed |
| Records board | Exact size per species (biggest and smallest), owner, date, provenance |
| Trade window | Size, class, the "1 in N" and the combined rarity score per side |
| Odds info page | The class table and the formula ("how rare is my creature?"), published |

**Rounding:**
- "1 in N" is shown to 3 significant figures (1 in 64,100; 1 in 12.2 million). It is never rounded *up* past a class boundary.
- Size is shown to 2 decimals, or 3 on the inspection card.

## 4. Size income: how much should size pay?
| Table | Titanic vs Normal | Mean multiplier | What it does |
|---|---|---|---|
| v1 (up to 5×) | 5× | 1.041 | A Titanic Common out-earns a Normal Rare at the V3.2 tier table. Strong pull, but Titanics are 1 in 10,000, so its average effect is small. It makes size the main reason to display a Common |
| V3.1 (up to 2×) | 2× | 1.021 | Size barely matters to income. Rarity is almost cosmetic |
| **V3.2 (up to 2.5×)** | 2.5× | 1.036 | A Titanic Common earns half a Normal Rare. Size visibly matters, but tier and coat still lead |

Economy effect (median paired runs): [ECONOMY_SIMULATION_V3_2 §5](ECONOMY_SIMULATION_V3_2.md#5-tier-coat-and-size-income-compared).

**Why not drive income from the exact rarity?** Income should be readable ("Huge = +35%"). Exact rarity drives **status and trading**: records, card text, the rarity score. Size *class* drives income. The two never disagree in direction, because the class is derived from the same `z`.

## 5. Monte Carlo (10,000,000 rolls per σ)
| σ | Worst class \|z-score\| | ≥ 1.5× | ≥ 2.0× | ≥ 2.5× | ≥ 2.85× |
|---|---|---|---|---|---|
| 0.15 | 1.28 | 34,348 expected / 34,399 seen | 19 expected: **exact only** | exact only | exact only |
| 0.20 | 2.59 | 213,146 / 212,726 | 2,644 / 2,604 | 23 expected: **exact only** | 0.8 expected: **exact only** |
| 0.25 | 1.18 | 524,166 / 522,688 | 27,806 / 28,162 | 1,236 / 1,230 | 140 / 157 |

Monte Carlo is used only where 10M rolls expect at least 30 hits.

The 1 in 12,227,473 for 2.85× (σ 0.20) comes from the exact formula `Φ(−ln 2.85 / 0.20)`. **No simulation can confirm it at this sample size**, and none is claimed to.

## 6. Data model change (proposed)
Add `z: number` (IMMUTABLE, written only by `CreatureService.generate`).
- Keep `pc`, `sc` and `dv` as they are.
- The class stays stored for fast queries.
- `dv` is bumped only if σ or the bands ever change, and then only for new rolls.
