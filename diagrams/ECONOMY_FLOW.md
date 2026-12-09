# Economy flow

```mermaid
flowchart LR
  subgraph Creatures
    MIG[Migrations<br/>supply fixed by odds] --> OWN[Owned creatures]
    OWN -- release --> GONE[(removed)]
    OWN <-- trade --> OWN2[Other players' creatures]
  end
  subgraph Coins
    OWN -- displayed income --> WAL[Wallet]
    OWN -- offline 30%/8h --> WAL
    GONE -- release value --> WAL
    TASK[Daily tasks · streak · Admire] --> WAL
    WAL -- spots --> SINK[(sinks)]
    WAL -- habitat levels --> SINK
    WAL -- decor --> SINK
    WAL -- 5% trade burn --> SINK
    WAL <-- coins in trades --> WAL2[Other wallets]
  end
  ROBUX[Robux] -- passes/sub/cosmetics/horn --> PERKS[Capacity · convenience · cosmetics · server event]
  PERKS -. never .-> MIG
```
Robux does not buy coins or creatures directly, and never changes Leader odds (D-014, D-016). The Stampede Horn adds a migration for the whole server (odds disclosed). Details: [ECONOMY](../docs/02_GAME_DESIGN/ECONOMY.md).
