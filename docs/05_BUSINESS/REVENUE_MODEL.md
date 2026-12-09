# Revenue model

> **Not a forecast.** Inputs are assumptions (A-08), not data. Real numbers come from soft launch. Script: [tools/sim/revenue_model.py](../../tools/sim/revenue_model.py).

## Conversion chain
Player spend ($) → Robux (~$0.0125 per Robux, ASSUMPTION; varies by package/region) → creator receives 70% of Robux on passes, products and Robux subscriptions → DevEx at **$0.0038 per Robux** [S36] → **developer receives ≈ 21% of player spend.** Spend by age-verified US 18+ players in qualifying games earns a higher DevEx rate (~$0.0054) [S36][S37]; not modeled (upside).

## Scenarios (steady state, per month)
| Scenario | Avg DAU | Payer %/day | Robux/payer-day | Robux/month | Player spend | **Developer DevEx** |
|---|---|---|---|---|---|---|
| Conservative | 2,000 | 1.0% | 150 | 90,000 | $1,125 | **$239** |
| Moderate | 25,000 | 1.5% | 200 | 2.25M | $28,125 | **$5,985** |
| Optimistic | 250,000 | 2.0% | 250 | 37.5M | $468,750 | **$99,750** |

Not included: Premium Payouts, rewarded video, 18+ rate uplift, subscription recurring effects, refunds, regional price differences, taxes and platform fees outside DevEx.

## Sanity check against the platform
Roblox platform bookings were ~$1.70B in Q3 2026 with ~138M DAU [S05], about **$4.1 per DAU per month** across *all* spending (including avatar items). Our moderate case assumes **~$1.13** player spend per DAU-month inside our game, deliberately below the platform average because we don't sell gacha or coins.

## What drives the outcome
**DAU dominates.** Going from 2k to 25k DAU matters 10× more than any pricing tweak. So the commercial priority order is:
1. Retention (D1/D7) → algorithmic recommendation on Roblox.
2. Shareable moments (Titanic arrivals) → discovery.
3. Payer conversion on fair, value-dense passes.
4. Price optimization (managed pricing [S19]) after launch.

## Break-even framing
With a 2-person team, costs are mainly time plus Roblox ads spend. At the moderate case (~$6k/month), a small team is roughly sustainable; at conservative, the project is a hobby. Decide the go/no-go thresholds for soft launch now: see [MILESTONES](../06_PRODUCTION/MILESTONES.md) (Phase 6 completion criteria).
