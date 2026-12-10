# Sanctuary economy integration V4 (PROPOSED)

Kept from V3.2.2:
- display spots and passive income (8 h per UTC day offline; 20% recommended);
- growth Young → Adult → Elder (×3 durations);
- archive (cap 5,000);
- voluntary Sanctuary Research with guarded donation;
- the opt-in filter.

## 1. Links between combat and the sanctuary (each one optional)
| Link | Combat → sanctuary | Sanctuary → combat | Mandatory? |
|---|---|---|---|
| Team | The 2 support companions keep earning in their spots | The active companion is the one you raised; growth stage scales combat (×0.8 / 1.0 / 1.1) | No |
| Trophies | Elite and boss kills drop trophies, displayed on trophy plinths (cosmetic, plus a Journal stamp) | — | No |
| Training ring | — | A sanctuary upgrade where displayed Young creatures grow 25% faster while you're online (cosmetic training animation). **No stat gain beyond normal growth** | No |
| Crafting bench | Materials from exploring | Bench upgrades (coins) cut crafting time; they never add capture odds | No |
| Expedition prep | — | Team panel at home: pick lead/support, bait, relics; shows the size roles | No |
| Research | Plain duplicates from captures feed Research ranks (cosmetic) | — | No |
| Habitat upgrades | Boss materials unlock habitat decor themes | Income (V3 values) | No |

## 2. Keeping either system from becoming mandatory
- **A pacifist player** can collect every species through peaceful routes, migration and trading, and earns the same sanctuary income per creature.
- **A fighter** gets materials, trophies and Elite/Guardian individuals, but no extra income per creature.
- **Income can never buy combat power or capture odds:** coins buy sanctuary upgrades, decor, storage and bench speed, and Field/Copper relic *recipes'* fibre at the shop as a convenience (capped 10 a day).

## 3. Economy effect (needs a new sim before the vertical slice)
- **Captures replace herd claims as the main supply.** Supply per hour depends on relics and skill: 3.8-4.2 catches per hour in the [relic sim](../../tools/sim/v4/v4_balance_output.txt), against ~15 creatures a day for a V3 Regular player.
- **Task:** rerun the V3.2.2 economy with a capture-based supply stream once the prototype measures real attempts per hour.

Until then, the V3.2.2 income and storage numbers are **historical, for a different supply model**.
