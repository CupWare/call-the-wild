# Core gameplay loop

Status: **PROPOSED**. Diagram: [GAMEPLAY_FLOW](../../diagrams/GAMEPLAY_FLOW.md).

## The loop in one line
**Spot → Call → Own → Display → Earn → Upgrade → (Trade) → Spot rarer**

```mermaid
flowchart LR
  A[Herd sighted] --> B[Spot a special one<br/>size · coat · trait]
  B --> C[Hold CALL<br/>Follower]
  B --> D[Join Calling Circle<br/>Leader draw]
  C --> E[Own a unique creature]
  D --> E
  D -- lost --> F[Bond +0.25]
  F --> D
  E --> G[Display in sanctuary]
  G --> H[Earn coins · grow to Elder]
  H --> I[Buy spots / habitat levels / decor]
  I --> G
  E --> J[Trade / show off / records]
  J --> E
  H --> A
```

## Loops by timescale
| Loop | Length | Player does | Hook |
|---|---|---|---|
| **Micro** | 5 min | Watch preview → claim a Follower → enter Circle → place creature | Visible random reward every 5 min |
| **Session** | 15-45 min | 3-9 migrations, 1 Grand, upgrades, a trade, daily tasks | Grand Migration counter, near-miss Bond |
| **Daily** | 1 day | Return to offline earnings and new Elders, daily tasks, streak | Welcome-back payout |
| **Weekly** | 1 week | Weekly Expedition, Species of the Week, content update | New species, new coats |
| **Long** | months | Field Journal, records, rare trades, seasonal collections | Status, completion, history |

## Short session (10-15 min, phone)
Join → welcome-back coins → herd in ~2 min → claim Follower → enter Circle → place creature → buy a spot → second migration → daily task done → leave with "Elder in 3 h" reminder.

## Long session (1-2 h)
All of the above + 1-2 Grand Migrations + trading at the Trading Post + sanctuary redesign + hunting a specific species for the Field Journal + Records Board checks.

## How systems connect
| System | Feeds | Fed by |
|---|---|---|
| Migrations | Creatures (supply), social moments | Server schedule |
| Creatures | Income, trades, records, journal | Migrations |
| Sanctuary | Coins, status | Creatures, coins |
| Coins | Upgrades, decor, trade sweetener | Sanctuary, release, tasks |
| Trading | Distribution of value, status | Creatures, coins |
| Progression | Unlocks, goals | All actions |
Every system feeds at least one other; nothing is standalone (owner rule: "every system must have a clear purpose").
