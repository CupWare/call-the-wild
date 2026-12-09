# Sanctuary system

Status: **PROPOSED**.

## Purpose
The sanctuary is where collectibles become **visible status** and **passive income**. It's the calm between migrations and the "home" players come back to.

## Layout
- 8 plots per server on the Ring (see [map](MAP_AND_WORLD_DESIGN.md)); each plot 120 × 120 studs with a gate facing the Ring Trail.
- Three **habitat zones** per plot in MVP: Meadow, Wetland, Pine Ridge. Each zone has display **spots** (start: 2 per zone = 6 total).
- Creatures on spots idle-animate in their zone; storage creatures are not shown.

## Income
```
income/s = baseIncome[tier] × sizeMult[class] × coatMult × stageMult × traitMult
           × (habitat match ? 1.25 : 1.0) × (1 + 0.12 × habitatLevel)
```
- Coins accrue **directly to the wallet** (no collect chore, see [decision rationale](#why-no-collect-button)).
- Offline: 30% of income for up to 8 h (Long Rest pass: 50% for 16 h).
- Welcome-back screen: "Your sanctuary earned 41,200 coins. 2 creatures became Elders."

## Upgrades (coin sinks)
| Upgrade | Range | Cost | Effect |
|---|---|---|---|
| Extra spot | 6 → 30 | 2,000 × 1.75^(n − 7) for spot n | +1 displayed creature |
| Habitat level | 0 → 25 | 6,000 × 1.9^(L − 1) for level L | +12% all income per level |
| Decor | catalog | 500 to 5M coins | Cosmetic only (pure sink, status) |
| Plot theme | catalog | Robux or event rewards | Cosmetic only |

Costs are first-pass and validated only in simulation ([ECONOMY](ECONOMY.md)).

## Placement decisions (light strategy)
- Matching habitat: +25%.
- Herdmate traits buff their zone, which rewards grouping.
- Showpieces: players will put their giant or Gilded creatures by the gate for visitors to see. Support this with a **Showcase spot** at the gate (1 per plot, no income bonus, larger pedestal and a nameplate).

## Visiting
Anyone can walk into any sanctuary. Visitors can **Admire** (1 per sanctuary per day) → owner gets +1 Admiration (social stat on the Records Board) and +50 coins. No interaction can harm another player's sanctuary.

## Why no collect button
Steal a Brainrot-style manual collection creates return pressure, but in our design migrations already provide the active loop; a collect chore would compete for attention during migrations and punish mobile players. Revisit only if retention data shows a need.

## Storage
150 creatures free; Big Barn pass +350. Full storage blocks claiming (with a clear prompt to release or upgrade). Release pays 90 s of the creature's income (before sanctuary multipliers).
