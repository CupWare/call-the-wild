# Economy

Status: **PROPOSED**. All numbers are first-pass and validated only in simulation: [tools/sim/economy_sim.py](../../tools/sim/economy_sim.py). Diagram: [ECONOMY_FLOW](../../diagrams/ECONOMY_FLOW.md).

## 1. Two economies
1. **Coin economy** (faucets and sinks we control): coins from income, release and tasks; spent on spots, habitat levels and decor.
2. **Creature economy** (supply we control, prices players control): creatures enter via migrations and leave via release. Their trade value comes from scarcity (rarity score) and desirability (income, looks, status).

The creature economy is what makes trading meaningful. The coin economy is what paces progression. Keep them loosely coupled: coins can be included in trades, but **coins can't buy creatures from the system** (no shop for creatures in MVP), so creature supply is set *only* by migrations.

## 2. Faucets (coins in)
| Source | Formula | Share (est.) |
|---|---|---|
| Passive income (online) | Σ creature income/s × multipliers | ~65% |
| Offline income | 30% of income/s, cap 8 h | ~25% |
| Release | 90 s of the creature's base income | ~5% |
| Daily tasks / streaks / Admire | ≈ 10 min of income each | ~5% |

## 3. Sinks (coins out)
| Sink | Formula | Role |
|---|---|---|
| Spots 7-30 | 2,000 × 1.75^(n−7) | Early/mid progression |
| Habitat levels 1-25 | 6,000 × 1.9^(L−1) | Mid/late, effectively endless within 90 days |
| Decor catalog | flat prices, 500 to 5M | Status sink, any time |
| Trade coin burn | 5% of coins moved in a trade | Anti-inflation, anti-RMT friction |
| Later: Sanctuary Tier 2, seasonal decor | | Late-game sink when habitat levels run out |

## 4. Creature supply and sinks
- Supply per server ≈ (8 Followers + 1 Leader) × 12 migrations/h ≈ 108 creatures/h/server.
- Sinks: **release** (main), storage cap 150 (forces choices), Field Journal keeps "owned" after release so releasing doesn't hurt completion.
- Rare supply is fixed by odds × migrations, so it **doesn't inflate with player wealth**. This is the core anti-inflation property.

## 5. Simulation results (median of 30 runs per play style)
Play styles: Casual 20 min/day, Regular 60 min/day, Dedicated 180 min/day. Greedy spending on the cheaper of next spot / next habitat level.

| Style | Day | Spots | Habitat lvl | Income/s | Coins banked |
|---|---|---|---|---|---|
| Casual | 1 | 12 | 4 | 19 | 24k |
| Casual | 7 | 20 | 11 | 460 | 2.5M |
| Casual | 30 | 26 | 15 | 1,805 | 51M |
| Casual | 90 | 29 | 18 | 4,455 | 401M |
| Regular | 1 | 15 | 6 | 69 | 114k |
| Regular | 7 | 22 | 13 | 1,182 | 8.5M |
| Regular | 30 | 27 | 17 | 3,987 | 109M |
| Regular | 90 | 30 | 20 | 8,179 | 943M |
| Dedicated | 1 | 17 | 8 | 150 | 411k |
| Dedicated | 7 | 25 | 15 | 2,806 | 25M |
| Dedicated | 30 | 29 | 19 | 8,151 | 468M |
| Dedicated | 90 | 30 | 22 | 15,573 | 5.4B |

**What this tells us**
- **Day 1** feels fast (6 → 12-17 spots): good for the first session hook.
- **Week 1**: casual players are at ~2/3 of spots; dedicated near the end of spots. Habitat levels take over as the main sink.
- **Month 1-3**: income grows ~10× from day 7 to day 90, mostly from better creatures. Banked coins grow because the next habitat level costs more than the bank, so the sink still holds, but **coin prices in trades will inflate ~10× over 3 months**. That's why creature-for-creature trading (not coins) is the stable value store, and why a 5% coin burn exists.
- **Gap between styles** at day 30: dedicated earns ~4.5× casual, which is a reasonable spread with no paywall.
- **Months 4+**: dedicated players approach habitat 25 → we need Sanctuary Tier 2 or seasonal sinks by then (task CTW-0074).

Earlier tuning (rejected): spot cost growth 1.42 and habitat 1.62 let casual players max spots by day 7. Raised to 1.75/1.90 and cut offline rate from 50% to 30%.

## 6. Model limitations (be honest)
- Leader tiers use a blended table (Rare 75 / Epic 22 / Legendary 3) instead of the exact normal/Grand split.
- Assumes 80% of creatures are placed in a matching habitat; ignores growth stages (assumes Adult).
- Ignores trading entirely (trading moves value between players; it doesn't create coins except the burn).
- Ignores purchases (passes would raise income ~10-30% for payers).
- No real player behavior: alpha telemetry replaces this.

## 7. Inflation and wealth-concentration safeguards
1. Creature supply is fixed by odds, not wealth.
2. No coin purchase of creatures; no coin packs (D-016).
3. Exponential sinks + decor + trade burn.
4. Records and status depend on *finds*, not coins.
5. Live-ops levers: new sinks per season, Species of the Week to shift demand, limited-time coats to create dated scarcity.

## 8. Price discovery for players
- The inspection card shows the **rarity score** ("1 in N") as a neutral anchor.
- Trade screen shows both sides' summed rarity score and warns on lopsided trades.
- Later: an in-game "Recent trades" ticker per species (median coin-equivalent from the trade log), so players don't depend on outside value sites (an Adopt Me pain point [S25]).
