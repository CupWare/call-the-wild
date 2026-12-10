# Trading and collectible value V4 (PROPOSED)

The V3 collectible economy is kept: exact size rarity, coats, traits, the frozen mint record (V3.2.2), same-server trading with two-step confirmation and a trade journal (D-017).

## 1. Where an individual's value comes from (independent axes)
| Axis | Visible to others? | Changes after mint? | Example of value |
|---|---|---|---|
| Species and tier | Yes | No | A Grovehorn is wanted, but it's not automatically worth more than every Common |
| Exact size (z) and size class | Yes | No | "Among the largest 0.05%": records boards; combat role (area or precision) |
| Coat | Yes | No | Aurora (1 in 4,000) |
| Visual trait and tier (V4.1) | Yes | No | Aurum (Legendary) on a Titanic |
| Hidden trait and tier (V4.1) | Doesn't exist until the first owner inspection; then shown to buyers | Generated once, then never | Echo on a Titanic for swarms |
| Temperament | Yes (on the card) | No | Story value; some collectors want "Docile Titanic" |
| Combat usefulness | Derived from the above | Growth stage only | Titanic + Resilient tank |
| Provenance | Yes | No | "First owner Maya, bound at 9% health with a Field Relic, Lily Falls Guardian" |
| Generation source | Yes | No | Guardian capture, migration Leader, wild |
| Growth stage | Yes | Grows only | An Elder looks finished; a Young one can be raised |

**Sealed creatures:**
- An uninspected creature can be traded **sealed**. The server guarantees `revealed = false` and shows it truthfully. The buyer gets the reveal moment.
- Sealed odds are honest: the trade screen shows the stamped table (standard, event or Guardian) and its tier odds ([V4.1 §5](TRAIT_RARITY_SYSTEM_V4_1.md#5-species-pools-events-and-bosses)).
- This creates a fair mystery market without paid randomness.

## 2. The trade screen
- Shows every visible axis, the mint record, the size percentile text, and the hidden trait if it's revealed (or "Sealed").
- **Value warning:** if one side gives a creature with an attribute index 100× rarer than anything on the other side, it shows "This looks uneven" (V3 rule, kept).

## 3. Relics as currency
| Risk | Signal | Control |
|---|---|---|
| Relics too rare: exploring stalls | Players with < 3 relics after 10 min of play | Gathering covers 100% of wanted attempts with plain relics ([sim §4](../../tools/sim/v4/v4_balance_output.txt)); Ranger gifts 3 Field Relics a day to players with none |
| Relics too common: grades meaningless | Most Rare captures use Verdant+ | Sap and Elite cores are bottlenecks; Azure+ only from Elites and bosses |
| Inflation via hoarding | Stock per player keeps rising | Stack caps (99/50/25/10); relics are consumed on every rolled attempt |
| Real-money trading | Off-platform sales | Same-server trades only, logging, value warnings; no relic sold for Robux |

**Expected relative trade values** (relics consumed per catch from the tables, ASSUMPTION):
- 1 Verdant ≈ 3-4 Field;
- 1 Apex ≈ 2 Azure ≈ 6 Verdant;
- Ancient: no meaningful Field equivalent; Guardian supply only.

Measure in the vertical slice before tuning.

## 4. Immutable history
- The mint record (V3.2.2 schema plus V4 capture fields) is written once at capture and checksummed.
- Inspection, growth, trades, team use and trophies are stored **beside** it.
- Trades append to the creature's provenance log; they never edit it.
