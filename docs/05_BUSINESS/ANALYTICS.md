# Analytics

Status: **PROPOSED**. Use Roblox's built-in analytics (retention, engagement, monetization dashboards) plus `AnalyticsService` custom, funnel and economy events (VERIFY current API names before implementing).

## Funnels
1. **Onboarding:** join → tutorial step 1-5 → first claim → first placement → first spot bought → first Circle.
2. **Trading:** unlock → quiz passed → first request → first completed trade.
3. **Purchase:** shop open → item view → prompt → purchase.

## Economy events
Every coin change with reason code (`income`, `offline`, `release`, `task`, `spot`, `habitat`, `decor`, `tradeBurn`) → source/sink balance per day.

## Custom events (key ones)
| Event | Fields | Question it answers |
|---|---|---|
| `migration_seen` | herdType, players | Are herds reaching everyone? |
| `follower_claim` | tier, sizeClass, coat, secondsToClaim | Is claiming fair and fast? |
| `follower_none` | reason | Who gets nothing, and why? |
| `circle_entry` | entrants, bond | Do people show up for Leaders? |
| `leader_win` | tier, bondAtWin, entrants | Is pity working? |
| `creature_release` | tier, sizeClass | What do players value? |
| `trade_complete` | items, coins, rarityRatio | Is trading healthy? |
| `trade_warning_override` | ratio | Scam risk |
| `exploit_flag` | remote, reason | Security |

## Dashboards
Daily: DAU, D1/D7, session length, migrations joined per session, % sessions with a claim, coins source/sink ratio, trades/DAU, revenue per DAU.
