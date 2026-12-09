# System architecture

```mermaid
flowchart LR
  subgraph Client["Client (StarterPlayerScripts)"]
    HUD[HudController]
    CALL[CallController]
    HERD[HerdController<br/>renders HerdPath]
    COL[Collection/Inspect]
    TRC[TradeController]
    SHC[ShopController]
  end
  subgraph Shared["ReplicatedStorage.Shared"]
    CFG[Config/*]
    LIB[Lib: SizeMath · Income · Rarity · HerdPath]
    NET[Net]
  end
  subgraph Server["ServerScriptService"]
    GATE[RemoteGate]
    MIG[MigrationService]
    CRE[CreatureService]
    SAN[SanctuaryService]
    ECO[EconomyService]
    TRS[TradeService]
    SHP[ShopService]
    PRG[ProgressionService]
    RECS[RecordsService]
    DAT[DataService]
    ANA[AnalyticsService]
  end
  Client <--> NET <--> GATE
  GATE --> MIG & SAN & TRS & SHP & PRG
  MIG --> CRE --> DAT
  SAN --> ECO --> DAT
  SHP --> ECO
  TRS --> DAT
  PRG --> DAT
  CRE --> RECS
  MIG & TRS & SHP & ECO --> ANA
  Client -.uses.-> LIB
  Server -.uses.-> LIB
  DAT --> PS[(Profiles · ProfileStore)]
  TRS --> TL[(TradeLog · PendingTrades)]
  RECS --> ODS[(OrderedDataStore records)]
  RECS --> MSG[(MessagingService news)]
```
Details: [TECHNICAL_ARCHITECTURE](../docs/03_TECHNICAL/TECHNICAL_ARCHITECTURE.md).
