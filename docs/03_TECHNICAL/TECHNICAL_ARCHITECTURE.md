# Technical architecture

Status: **PROPOSED** (D-019). Nothing is built yet. Platform limits come from official docs [S13][S14][S15]; re-check them before implementation because they change. Diagram: [SYSTEM_ARCHITECTURE](../../diagrams/SYSTEM_ARCHITECTURE.md).

## 1. Principles
1. **Server is the authority** for randomness, ownership, currency, timers, trades. The client renders and sends intents.
2. **Pure logic in shared modules** (size math, income formula, rarity score, herd path) so it is unit-testable outside Roblox and identical on client and server.
3. **One service per domain**, no frameworks. Plain ModuleScripts with `init()`/`start()` called by one bootstrap script. Add an abstraction only when a second use appears.
4. **Data safety first**: session-locked profiles, idempotent writes, write-ahead journal for trades and purchases.
5. **Config as data**: species, odds, costs in `Shared/Config/*`. Balancing never touches logic.

## 2. Toolchain
| Tool | Use | Why |
|---|---|---|
| **Rojo** | Sync `src/` ↔ Studio | Code lives in Git (our source of truth, readable by Claude and ChatGPT) |
| **Git + GitHub** | Version control, reviews | Already set up |
| **ProfileStore** (open source, by loleris) | Player data with session locking | Proven, prevents two servers writing one profile; vendored into `src/Packages` (no package manager needed yet) |
| **Lune** | Run pure-Luau unit tests from the command line / CI | Tests size math and economy without Studio |
| **Selene + StyLua** | Lint and format | Consistency across human and AI authors |
| Studio Team Create | Building maps and models | Art stays in Studio; scripts come from Rojo |
Owner decision needed: Rojo workflow vs Studio-only (Q-05).

## 3. Runtime overview
```mermaid
flowchart TB
  subgraph Client
    UI[UI controllers] --> Net
    Herd[Herd renderer<br/>deterministic path] --> Net
    Net[Net remotes]
  end
  subgraph Server
    Net --> Gate[Remote gate<br/>validate + rate-limit]
    Gate --> Mig[MigrationService]
    Gate --> Sanc[SanctuaryService]
    Gate --> Trade[TradeService]
    Gate --> Shop[ShopService]
    Mig --> Cre[CreatureService<br/>RNG + generation]
    Trade --> Data
    Cre --> Data[DataService<br/>ProfileStore]
    Sanc --> Eco[EconomyService<br/>coins ledger]
    Shop --> Eco
    Eco --> Data
    Rec[RecordsService] --> ODS[(OrderedDataStore)]
    Rec --> MS[(MessagingService)]
    Trade --> TL[(TradeLog DataStore)]
    Data --> PS[(Profiles DataStore)]
    Ana[AnalyticsService] --> RA[(Roblox Analytics)]
  end
```

## 4. Key flows (summary; details in [SERVER_CLIENT_ARCHITECTURE](SERVER_CLIENT_ARCHITECTURE.md))
- **Creature generation:** `CreatureService.generate(speciesId, origin)` rolls size (Box-Muller on the server `Random`), coat, trait, and returns an immutable record with a GUID. It's the only creation path.
- **Migration:** server creates herd state `{herdId, seed, habitat, startTime, members[]}` and fires it to all clients once. Clients compute positions from `HerdPath.positionAt(t)`. Server validates Calls with the same function.
- **Income:** server ticks every 1 s per player: `coins += incomePerSecond` (cached; recomputed on placement/stage change). Offline income on join from `lastSeen`.
- **Trades:** TradeService session → write-ahead TradeLog → apply to both in-memory profiles → save both → mark committed.
- **Purchases:** `MarketplaceService.ProcessReceipt` → idempotent by `PurchaseId` stored in profile → grant → return `PurchaseGranted` only after the profile save succeeds.
- **Records:** on generation of Huge+ creatures, compare to per-species OrderedDataStore keys; publish global news via MessagingService (throttled).

## 5. Cross-server needs (minimal)
| Need | Service | Limits to respect |
|---|---|---|
| Global news ticker | MessagingService | ~1 KB messages, best-effort delivery [S15] (VERIFY quotas) |
| Global records per species | OrderedDataStore (write only when a new top-10 candidate appears) | Ordered write budget per server [S13] |
| Live ops flags (event on/off, Species of the Week) | DataStore key read at server start + MessagingService push | Read budget |
Not needed for MVP: MemoryStore (only if a cross-server trade board is built later [S14]).

## 6. DataStore budget sanity check
Per-server write budget = 60 + 40 × players per minute for standard stores [S13]. With 8 players = 380 writes/min. Our use: ProfileStore autosave (~1 write/player/5 min, plus the save on trade/purchase) + trade log (≤ 1/trade) + records (rare). Expected peak < 30 writes/min. Per-key 4 MB/min write cap is far above profile size (< 200 KB).

## 7. Error handling and logging
- All DataStore calls wrapped with retries (exponential backoff, 3 tries) inside DataService/ProfileStore; never block gameplay on them.
- If a profile fails to load → kick with a friendly message (never play on an unsaved profile).
- Structured server logs: `Log.info(event, fields)`; errors also sent as analytics custom events for dashboards.
- Every coin change goes through `EconomyService.add/spend(player, amount, reason)`, which keeps an in-memory ledger for analytics and debugging.

## 8. Data migration
`profile.schemaVersion` + ordered migration functions `migrations[n](data)` applied on load. Never delete fields in the same release that stops writing them.

## 9. Mobile
Touch-first UI, single CALL context button, low draw-call creature materials, streaming enabled, texture budget 512² per species, max 2 particle emitters per rare creature.

## 10. What we deliberately don't build
Custom networking/replication framework, ECS, dependency injection, client-side prediction for claims. Plain modules and remotes are enough for this game's scale.
