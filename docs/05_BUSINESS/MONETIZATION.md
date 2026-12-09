# Monetization strategy

Status: **PROPOSED**. Policy facts from official Roblox docs [S07][S08][S12][S16][S18]; re-verify before implementing because policies change.

## Principles
1. **Sell capacity, convenience, cosmetics and shared moments. Never sell odds in the shared claim** (D-014).
2. **No coin packs at launch** (D-016): keeps progression earned and coin purchases non-random.
3. **No paid random items on core content.** The only paid random item is the Stampede Horn (a server-wide event), with full odds disclosure and PolicyService gating [S07].
4. **Free players can reach every system.** Payers go faster or look fancier; they don't get exclusive power.
5. Every price uses dynamically scripted prices so managed/regional pricing can be enabled later [S19].

## Catalog (each item: what · why buy · gameplay effect · retention · revenue · complexity · risk)
| Item | Type | Price (Robux, test) | What you get | Why buy | Gameplay effect | Retention impact | Revenue potential | Complexity | Risks |
|---|---|---|---|---|---|---|---|---|---|
| **Bigger Sanctuary** | Pass | 199-299 | +6 spots (30 → 36) | Display more, earn more | ~+15% income late game | + (more to fill) | High (classic best-seller pattern) | Low | Mild P2W; capped at +6 |
| **Big Barn** | Pass | 99-149 | Storage 150 → 500 | Hoarders/traders | None on income | + for traders | Medium | Low | None |
| **Long Rest** | Pass | 149-199 | Offline 30%/8 h → 50%/16 h | Busy players | +offline income | ++ (rewards returning) | Medium-high | Low | Mild P2W |
| **Ranger Club** | Subscription | $4.99/mo or Robux equivalent [S12] | Long Rest effect while subscribed, 1 Growth Tonic per day, club nameplate, monthly exclusive decor set, club emote (no coins: keeps D-016) | Ongoing value | Small | ++ (daily reason) | Medium; recurring | Medium | Must deliver benefits all term; no revocation [S12] |
| **Decor & plot themes** | Products / bundles | 49-399 | Cosmetic sanctuary items | Show-off | None | + (personalization) | Medium, scales with content | Low-medium (art) | Art cost |
| **Stampede Horn** | Product | 149-249 | Summons an extra **Grand Migration** for the whole server + buyer's name in banner | Social flex, generosity | More creatures for everyone; buyer has normal odds | ++ server hype | Medium-high (server-luck purchases are common on Roblox; unverified for us) | Medium | Paid random item → odds UI with "Info" button before purchase, hidden for `ArePaidRandomItemsRestricted` users [S07]; creatures from horn migrations tagged `paidOrigin` for the buyer |
| **Growth Tonic** | Product | 25-49 | Instantly grows one creature to Adult | Impatience | Small | Neutral | Low-medium | Low | Undercuts return loop if too cheap |
| **Trail Pass (season)** | Pass per season | 399-499 | Premium cosmetic track: decor, nameplates, emotes, 1 fixed-size (1.00×, "Pass" origin) seasonal creature | Collectors | Small | ++ (season goals) | High at scale | High (season content) | Pass creature must not be random (else odds rules) |
| **Private server** | Roblox feature | 0-100/mo | Own server | Play with friends | Leader odds population-scaled (no farming edge) | + | Low-medium | Low | Alt farming; handled by scaling |
| **Rewarded video** | Ads [S16][S17] | free | Opt-in: 2× income for 15 min (max 3/day) | Free boost | Small | + | Low-medium | Low | Eligibility rules; frequency must feel optional |
| **Premium Payouts** | Platform | n/a | Engagement-based payout from Premium users | n/a | None | n/a | Passive | None | None |

## Deliberately not sold
Coins (for now), creatures directly, Leader odds or Bond, size/coat/trait rerolls, trade bypasses, "luck" boosts on rolls.

## Age and policy notes
- Under-16 players are in Kids/Select accounts [S09]; design and copy must suit them, with no pressure tactics (no fake timers, no "only 1 left" lies).
- `IsPaidItemTradingAllowed`: paid-origin creatures are untradable for ineligible users [S07].
- Odds disclosure UI: percentages summing to 100%, a labeled "Info/Details" control (not a bare (i)), shown before purchase [S07].
- Regional pricing: if enabled, watch trade arbitrage; paid-origin creatures may need price-level checks [S18].

## Monetization roadmap
| Phase | What |
|---|---|
| MVP/Alpha | No monetization (test the fun) except a placeholder shop UI |
| Beta (soft launch) | Bigger Sanctuary, Big Barn, Long Rest, decor bundle 1, private servers |
| Launch | + Ranger Club, Stampede Horn (after odds UI review), rewarded video |
| Live ops | Trail Pass seasons, themed decor, event cosmetics |

Revenue math: [REVENUE_MODEL](REVENUE_MODEL.md).
