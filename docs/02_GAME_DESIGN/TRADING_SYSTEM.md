# Trading system

Status: **PROPOSED** (D-017). Technical commit protocol: [SERVER_CLIENT_ARCHITECTURE](../03_TECHNICAL/SERVER_CLIENT_ARCHITECTURE.md#trade-commit-protocol).

## Purpose
Trading turns individual rarity into **value**, gives late-game players a reason to keep playing, and creates social status. It's also the biggest exploit and scam surface, so it ships with safety built in.

## Scope (MVP)
- Same-server, player-to-player trades. Cross-server market deferred (Phase 8).
- Each side offers up to 9 creatures plus optional coins (5% of coins burned).
- Gifting = a trade with one side empty (same protections).

## Eligibility
| Rule | Why |
|---|---|
| Ranger Rank 5 + 1 h total playtime | Understands values; slows alt farms |
| **Trade Ready** quiz (3 questions: never trade outside the game, check both sides, Ready resets on change) | Proven pattern (Adopt Me Trade License [S24]); our own questions and UI |
| Account age ≥ 7 days | Anti-alt, anti-RMT friction |
| `IsPaidItemTradingAllowed = false` → creatures with `paidOrigin` can't be offered or received by that player [S07] | Platform policy |

## Flow
1. Request: tap a player (player list or in-world) → Trade. Target accepts/declines (auto-decline 20 s).
2. Offer: both sides add creatures/coins. The **live preview** shows each creature's card and the side totals.
3. **Ready**: both press Ready. Any change un-readies both.
4. **Review** (5 s countdown, can't confirm before it ends): full summary of what you give and get.
5. **Confirm**: both confirm → server commits atomically → both see a receipt with trade ID.
6. Cancel at any time before both confirm.

## Scam prevention
- Changes un-ready both sides and restart the countdown (stops last-second swaps).
- **Lopsided trade warning:** if one side's summed rarity score is < 1/3 of the other, show a warning and require a 3 s hold to confirm.
- **Locked creatures** (player-set) can't be offered until unlocked, and unlocking has a 10 s delay.
- No "trust trades": only the exact items on screen move.
- No coins-for-Robux mechanisms, no gamepass-for-creature trades.
- Report button on the receipt → stores the trade ID with the report.

## Safety and integrity
- Server-authoritative ownership; client only sends intents (add uid, remove uid, ready, confirm).
- Both profiles must be session-locked in this server (ProfileStore).
- **Write-ahead journal**: trade record written before ownership changes; idempotent replay on next load if a server dies mid-commit (details in tech doc).
- Duplicate prevention: every creature has a GUID; commit verifies each uid is currently owned by the offering player and not in another pending trade; an audit job flags any uid seen in two profiles.
- Rate limits: 1 request / 10 s; 60 completed trades / hour / player; max 1 active trade per player.
- Logging: every trade → TradeLog DataStore (immutable record) + analytics event.

## Recovery procedure (support)
1. Player reports a lost/duped creature with trade ID (shown on receipt and in history).
2. Support tool (Studio command bar script, admin-only) reads TradeLog[tradeId] and both profiles.
3. If the journal shows COMMITTING without APPLIED on one side, replay is safe and idempotent.
4. If a dupe is detected, keep the creature on the side the journal says owns it and remove the other copy; log the action.
5. Rollbacks of finished trades are **not** offered for scams if the player confirmed (policy stated in the quiz). Exception: confirmed exploit.

## Value aids
- Trade history (last 50) with cards.
- Rarity score totals per side.
- Later: species price ticker from the trade log.

## Telemetry
Trades/DAU, % lopsided warnings shown and overridden, cancellations at review step, reports per 1k trades, coin share of trade value.
