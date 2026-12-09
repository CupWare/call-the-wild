# Project structure

Status: **PROPOSED**. Rojo maps `src/` to the DataModel.

```
/ (repo root)
├── default.project.json          Rojo project
├── selene.toml, stylua.toml
├── src/
│   ├── server/                   → ServerScriptService.Server
│   │   ├── Main.server.luau      bootstrap: require services, init(), start()
│   │   └── Services/
│   │       ├── DataService.luau        ProfileStore wrapper, load/save, schema migrations
│   │       ├── CreatureService.luau    the ONLY place creatures are created; RNG
│   │       ├── MigrationService.luau   herd schedule, Follower claims, Calling Circle draw
│   │       ├── SanctuaryService.luau   plot assignment, placement, income tick, offline income
│   │       ├── EconomyService.luau     coins add/spend with reason codes; ledger
│   │       ├── TradeService.luau       trade sessions, validation, journal commit
│   │       ├── ShopService.luau        passes, products, ProcessReceipt, PolicyService gates
│   │       ├── ProgressionService.luau XP/rank, daily tasks, Field Journal
│   │       ├── RecordsService.luau     records boards, global news
│   │       ├── AnalyticsService.luau   custom/economy/funnel events
│   │       └── RemoteGate.luau         remote validation + rate limiting
│   ├── shared/                   → ReplicatedStorage.Shared
│   │   ├── Config/
│   │   │   ├── Species.luau  SizeClasses.luau  Coats.luau  Traits.luau
│   │   │   ├── Economy.luau  Migration.luau  Progression.luau  Products.luau
│   │   ├── Lib/
│   │   │   ├── SizeMath.luau     normal sampling, percentile (Φ), class lookup (pure)
│   │   │   ├── Income.luau       income formula (pure)
│   │   │   ├── Rarity.luau       "1 in N" score (pure)
│   │   │   ├── HerdPath.luau     deterministic herd position at time t (pure)
│   │   │   └── Format.luau       number/size formatting
│   │   └── Net.luau              remote names + payload shapes (single list)
│   ├── client/                   → StarterPlayerScripts.Client
│   │   ├── Main.client.luau
│   │   └── Controllers/
│   │       ├── HudController  CallController  HerdController
│   │       ├── CollectionController  InspectController  SanctuaryController
│   │       ├── TradeController  ShopController  TutorialController
│   ├── ui/                       → StarterGui (only if UI is code-built; otherwise in Studio)
│   └── Packages/ProfileStore.luau  vendored, with license header
├── assets/                       source art (Blender files, textures) via Git LFS
├── tests/                        Lune unit tests for shared/Lib
├── tools/sim/                    Python design simulations
└── docs/, diagrams/
```

## Module responsibilities and rules
| Module | Owns | Must not |
|---|---|---|
| DataService | Profile lifecycle, schema migrations | Contain game rules |
| CreatureService | Generation, immutable fields, uid | Be called from client paths without a server-side reason (migration, purchase, admin) |
| MigrationService | Schedule, herd state, claims, Bond | Grant coins directly (goes through EconomyService) |
| SanctuaryService | Spots, placement, income cache, growth clock | Change creature immutable fields |
| EconomyService | All coin changes | Accept client-provided amounts |
| TradeService | Sessions, validation, journal | Trust client lists (re-validates every uid) |
| ShopService | Receipts, passes, PolicyService checks | Grant before profile is saved |
| RemoteGate | Type checks, rate limits, logging of violations | Contain feature logic |
| Shared/Lib | Pure functions | Touch Instances or services |
| Client controllers | Rendering, input, UI | Decide outcomes |
