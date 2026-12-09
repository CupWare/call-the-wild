"""Revenue scenarios for Call the Wild. ILLUSTRATIVE ONLY: every input is an ASSUMPTION.

Developer USD per Robux spent on passes/products/Robux subscriptions:
  creator share 70% x DevEx $0.0038 per Robux  [S36]
Consumer price ~ $0.0125 per Robux (400 Robux ~ $4.99; varies by package/region) - ASSUMPTION.
Run: python tools/sim/revenue_model.py
"""
CREATOR_SHARE = 0.70
DEVEX_USD = 0.0038
USD_PER_ROBUX_CONSUMER = 0.0125

SCENARIOS = {
    #              avg DAU, daily payer %, Robux per paying user-day
    "Conservative": (2_000, 0.010, 150),
    "Moderate": (25_000, 0.015, 200),
    "Optimistic": (250_000, 0.020, 250),
}


def monthly(dau, payer_rate, robux_per_payer_day, days=30):
    robux = dau * payer_rate * robux_per_payer_day * days
    dev_usd = robux * CREATOR_SHARE * DEVEX_USD
    consumer_usd = robux * USD_PER_ROBUX_CONSUMER
    return robux, dev_usd, consumer_usd


if __name__ == "__main__":
    print("| Scenario | Avg DAU | Payer %/day | Robux/payer-day | Robux/month | Player spend $/month | Developer DevEx $/month | Dev $ per DAU-month |")
    print("|---|---|---|---|---|---|---|---|")
    for name, (dau, pr, rpp) in SCENARIOS.items():
        r, dev, cons = monthly(dau, pr, rpp)
        print(f"| {name} | {dau:,} | {pr:.1%} | {rpp} | {r:,.0f} | ${cons:,.0f} | ${dev:,.0f} | ${dev/dau:.3f} |")
    # self-check: developer gets 0.7*0.0038/0.0125 = 21.3% of consumer spend
    r, dev, cons = monthly(1000, 0.01, 100)
    assert abs(dev / cons - 0.2128) < 0.001
    print("\nDeveloper share of player spend: %.1f%%" % (100 * CREATOR_SHARE * DEVEX_USD / USD_PER_ROBUX_CONSUMER))
    print("self-check passed")
