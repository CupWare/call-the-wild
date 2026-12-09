# Data model

Status: **PROPOSED**. Short field names save space in DataStore; the Luau types document them.

## Player profile (ProfileStore, key `Player_<userId>`)
```lua
export type Creature = {
  sp: string,        -- species id
  sz: number,        -- sizeRoll, 3 decimals            IMMUTABLE
  pc: number,        -- percentile 0..1, 6 decimals     IMMUTABLE
  sc: string,        -- size class                       IMMUTABLE
  dv: number,        -- size distribution version        IMMUTABLE
  co: string,        -- coat                             IMMUTABLE
  tr: string?,       -- trait or nil                     IMMUTABLE
  bt: number,        -- born unix time                   IMMUTABLE
  og: string,        -- origin: "follower"|"leader"|"grand"|"stampede"|"admin"  IMMUTABLE
  fo: number,        -- first owner userId               IMMUTABLE
  po: boolean,       -- paidOrigin (policy gating)       IMMUTABLE
  gs: number,        -- grow seconds accumulated         mutable
  nn: string?,       -- nickname (filtered)              mutable
  lk: boolean?,      -- locked                           mutable
}

export type Profile = {
  schemaVersion: number,
  coins: number,
  creatures: { [string]: Creature },   -- key = uid (GUID)
  sanctuary: {
    spots: number,                     -- owned spots (6..30, +6 pass)
    placed: { [number]: string },      -- spot index -> uid
    showcase: string?,                 -- uid
    habitatLevel: number,
    decor: { [string]: number },       -- decorId -> count
  },
  bond: number,                        -- 1.0 .. 3.0
  rank: { level: number, xp: number },
  journal: { [string]: { seen: {[string]: boolean}, owned: {[string]: boolean}, best: number } },
  daily: { day: number, tasks: {any}, streak: number },
  tradeReady: boolean,
  lastSeen: number,                    -- for offline income
  receipts: { [string]: number },      -- PurchaseId -> time (keep last 200)
  appliedTrades: { [string]: number }, -- tradeId -> time (keep last 200)
  stats: { claims: number, leaderWins: number, trades: number, released: number },
  settings: { [string]: any },
}
```
Size estimate: ~140 bytes per creature JSON → 500 creatures ≈ 70 KB, far below the 4 MB value limit [S13].

## Species catalog
```lua
-- Shared/Config/Species.luau (MVP fields only)
clovertail = {
  name = "Clovertail", tier = "Common", habitat = "Meadow",
  rig = "QuadS", model = "Clovertail", baseScale = 1.0,
  variance = "High",            -- σ: Low .15 / Standard .20 / High .25
  elderCosmetic = "CloverCrown",
  palette = { primary = Color3.fromRGB(...), secondary = ..., accent = ... },
  nightOnly = false, enabled = true,
}
```
Derived from tier (not per species): base income, growth times, catalog odds. Deferred fields: perk pools, mutation compatibility, animation overrides, seasonal flags, lore.

## Other stores
| Store | Key | Value | Written when |
|---|---|---|---|
| `TradeLog` (DataStore) | `tradeId` | `{a, b, giveA, giveB, coinsA, coinsB, status, t}` | Before commit (COMMITTING), after (COMMITTED) |
| `PendingTrades` (DataStore) | `userId` | `{tradeId}` list | Before commit; cleared after both saves |
| `Records_<species>_big/_small` (OrderedDataStore) | `uid` | size × 1000 | New top-10 candidate |
| `LiveOps` (DataStore) | `config` | event flags | By admins |
| `Bans` (DataStore) | `userId` | reason, time | Admin action |

## Immutability enforcement
- `CreatureService` returns frozen tables (`table.freeze`) for immutable fields; mutable fields live under setter functions in SanctuaryService.
- Unit test: grep `src/` for assignments to `.sz`, `.pc`, `.sc`, `.dv`, `.co`, `.tr`, `.bt`, `.og`, `.fo`, `.po` outside `CreatureService.generate`; fail if found.
