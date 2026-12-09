# Server/client architecture

Status: **PROPOSED**.

## Remotes (all defined in `Shared/Net.luau`)
| Remote | Dir | Payload | Server checks | Rate limit |
|---|---|---|---|---|
| `CallStart` | C→S | memberId | member exists, unclaimed, player hasn't claimed this herd, distance ≤ 20 (+4) | 4/s |
| `CallStop` | C→S | | | 4/s |
| `CircleHold` | C→S | bool | inside circle (checked every 0.25 s server-side) | 4/s |
| `PlaceCreature` | C→S | uid, spot | owns uid, spot owned, not in trade | 5/s |
| `Release` | C→S | uid[] | owns, not locked/placed/in trade, ≤ 50 per call | 1/s |
| `Buy` | C→S | upgradeId | price from config, enough coins | 2/s |
| `TradeRequest/Respond/Offer/Ready/Confirm/Cancel` | C→S | ids | eligibility, ownership, session state | 1/10 s (request), 5/s others |
| `Admire` | C→S | plotOwnerId | once/day, in range | 1/s |
| `HerdSpawned` | S→All | herdId, seed, habitat, startTime, members[] | | |
| `HerdUpdate` | S→All | memberId claimed/by, leader state | | |
| `ProfileDelta` | S→C | coins, creatures added/removed, etc. | | |
| `Banner` | S→All | text key + args | | |
Use RemoteEvents only (no RemoteFunctions server→client). The client never sends numbers that become game state.

## Deterministic herd
`HerdPath.positionAt(herd, memberIndex, t)` → CFrame on the lane + ring spline with a per-member offset from the seed. Server sends herd once; clients animate locally (zero per-frame network). Server validates distance using the same function at `workspace:GetServerTimeNow()`.

## Trade commit protocol
1. Both Confirm → `TradeService` validates again (ownership, locks, policy flags, coins).
2. Mark all offered uids as `inTrade` (in-memory) so no other action can touch them.
3. Write `PendingTrades[a]` and `PendingTrades[b]` (UpdateAsync), **then** `TradeLog[tradeId] = {status="COMMITTING", ...}`. The TradeLog write is the commit point. If any write fails → abort, unlock, tell players "try again". Nothing has moved; stray pending entries without a TradeLog record are discarded on load.
4. Apply to both in-memory profiles in one synchronous block (Luau runs it without yielding): remove/add creatures, move coins (minus 5% burn), add `appliedTrades[tradeId]` to both.
5. Request immediate save of both profiles.
6. On both saves OK → `TradeLog` status = COMMITTED, clear `PendingTrades` entries.
7. **Recovery:** on every profile load, read `PendingTrades[userId]`. For each tradeId not in `appliedTrades`, read `TradeLog`; if COMMITTING/COMMITTED, apply this player's side (idempotent: check uid presence before add/remove). This closes the server-crash-between-saves gap that would otherwise allow dupes or losses.

## Purchase protocol
`ProcessReceipt` → if `receipts[PurchaseId]` exists → return PurchaseGranted. Else grant → save profile → on success record receipt and return PurchaseGranted; on failure return NotProcessedYet (Roblox retries).

## Server tick budget
| Job | Frequency | Cost |
|---|---|---|
| Income tick | 1 Hz per player | O(1) with cached rate |
| Growth tick | 0.1 Hz | O(displayed) |
| Herd claim validation | event-driven | O(1) |
| Circle membership | 4 Hz during 20 s window | O(players) |
| Autosave | ProfileStore default | async |
