# Market research

_First pass, 2026-12-10. Facts carry a source `[S##]` ([library](../07_REFERENCES/SOURCES.md)). Our own interpretations are marked **Interpretation**._

## 1. Platform state (late 2026)
| Fact | Source |
|---|---|
| Q3 2026: ~138M daily active users (down 9% YoY, up 12% QoQ); bookings ~$1.70B (down 12% YoY); ~30M average monthly unique payers (down 16%); bookings per payer up 5% | [S05] |
| Q4 2026 bookings guidance $1.89-2.00B, down 10-15% YoY | [S06] |
| 2025 was an outlier: Grow a Garden peaked at ~21-22M concurrent players and the platform hit ~47M concurrent | [S02][S03][S32] |
| Since 2025-26 Roblox splits users into **Kids (5-8), Select (9-15), standard (16+)**. Games for under-16s must pass an evaluation; Kids/Select catalogs exclude social hangouts by default | [S08][S09] |
| Chat requires an age check globally since Jan 2026; under-9 chat off by default | [S10][S11] |
| DevEx base rate $0.0038 per Robux; spend by age-verified US 18+ players in eligible games pays ~42% more | [S36][S37] |
| Rewarded video ads are open to all ads-eligible creators (since Feb 2026) | [S16][S17] |
| Regional/managed pricing exists for passes and developer products; Roblox warns of trade/gift price arbitrage | [S18][S19][S38] |

**Interpretation:**
- The market is **huge but post-peak and trend-driven**. Hits rise fast on simple, social, collectible loops ([S01] Grow a Garden was reportedly built in days) and audiences move quickly to the next one ([S03]). We should plan to **ship a small, polished MVP fast and update often** rather than build a big game slowly.
- **Fewer, higher-spending payers** ([S05]) favors fair, value-dense purchases (passes, subscriptions, cosmetics) over aggressive gacha.
- **Age tiers matter commercially.** Our natural audience is 9-15 → we must qualify for **Roblox Select** ([S08]): verified creator account with 2SV, a fee or Premium, Moderate-or-lower content, and a 60-day engagement evaluation. A trading-and-hangout game might be read as a "social hangout"; our gameplay must clearly be the main activity. **VERIFY** with Roblox how trading-heavy games are classified.
- **Chat can't carry the social design.** Many players won't have chat. Trading, migrations and showing off must work through UI and world signals, not text.

## 2. What's winning in the collection/simulator space
Pattern across the top games ([competitor analysis](COMPETITOR_ANALYSIS.md)):
1. **Random rolls on owned items**: weight/size (Grow a Garden pets and crops [S20]; Fisch fish weight [S27]), mutations with multipliers ([S21][S26]), "Huge" variants ([S22]).
2. **Passive income base** that you arrange and upgrade (Steal a Brainrot [S30], Grow a Garden).
3. **Player trading** as the long-term economy (Adopt Me [S24], PS99 Trading Plaza [S23], Grow a Garden trading update).
4. **Server-wide events** that spike concurrency (Grow a Garden admin events, weather [S02]).
5. **Weekly updates** with new collectibles.

## 3. The gap we target
| Common in market | Our angle |
|---|---|
| Rarity rolled privately (egg hatch, seed pack) | Rarity is **visible in the world**: you see the giant before it's claimed |
| Size/weight as a side stat | Size is **the** signature stat, with a clean percentile class system ("Top 0.04%") |
| Many stacking multipliers (hard to read) | Three readable axes + "1 in N" summary |
| Monetization through paid eggs/gacha | No paid random rolls on core content; spend on capacity, convenience, cosmetics and server events |
| Stealing/griefing loops (Steal a Brainrot) | Competitive but non-destructive: you never lose what you own |

## 4. Risks from the market
- **Trend timing**: the creature/garden wave may cool. Mitigation: low build cost, ship MVP in months not years.
- **Discovery**: most Roblox games never find an audience. Mitigation: thumbnail-friendly giant-creature hook, short-form-video-friendly moments (Titanic arrivals), creator partnerships ([LIVE_OPERATIONS](../05_BUSINESS/LIVE_OPERATIONS.md)).
- **Copycats**: if the hook works, others will copy fast. Mitigation: content cadence, community, records history (a 2027 "first Titanic" can't be copied).

## 5. Unknowns to research next
See the gaps list in [SOURCES](../07_REFERENCES/SOURCES.md#gaps-not-yet-researched-dont-treat-as-known). Priority: live competitor CCU snapshots, Roblox Select classification for trading games, and trademark search.
