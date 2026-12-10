# Roblox technical architecture V4 (PROPOSED)

Extends [TECHNICAL_ARCHITECTURE](../03_TECHNICAL/TECHNICAL_ARCHITECTURE.md) and [PROJECT_STRUCTURE](../03_TECHNICAL/PROJECT_STRUCTURE.md): Rojo + Git, Luau with `--!strict` where practical, ProfileStore (D-019 PROPOSED).

## 1. Authority split
| Server owns | Client handles |
|---|---|
| Creature generation (species, z, coat, visual trait, temperament at spawn; hidden trait at first inspection), wild AI and physics, health, damage, status effects, capture odds and results, relics and materials inventory, crafting, ownership, mint records, inspection, currency, sanctuary income, trades, boss state and reward eligibility | Input, camera, UI, animation playback, VFX/SFX, **cosmetic prediction only** (e.g. starting the deploy animation before the server replies). The client never decides a capture, a hit or a reward |

## 2. Services (one ModuleScript each, started by one bootstrap; no "god script")
| Service | Responsibility | Depends on |
|---|---|---|
| DataService | ProfileStore sessions, schema versions, autosave, migrations | — |
| CreatureGenerationService | Seeded rolls from the shared rarity/size modules; returns `{public, secret}` | Shared `Rarity`, `Size` modules |
| CreatureService | Live wild creatures: spawn points, population caps, despawn, network ownership kept on the server | Generation |
| TemperamentService | AI state machines, detection, leash, packs, tick-rate tiers | CreatureService |
| CombatService | Hits, damage, caps, status effects, aggro, telegraph scheduling, defeat/respawn | CreatureService, ExpeditionService |
| WildbindService | Relic definitions, crafting, consumption, stack caps | InventoryService |
| CaptureService | Validation, priority tags, the per-creature bind lock, odds roll, atomic ownership write; stamps the hidden-trait **table name and version only** (never generates the trait) | Combat, Wildbind, Inventory, Data |
| InspectionService | Ownership check; generates the hidden trait once from the stamped table; saves before replying; returns the stored record afterwards | Data |
| InventoryService | Creatures (active/archive), relics, materials; server counts only | Data |
| SanctuaryService | Display spots, income, growth, trophies, offline allowance | Inventory, Economy |
| EconomyService | Coins ledger, prices, sinks | Data |
| TradingService | Same-server trades, two-step confirmation, write-ahead journal, sealed state | Inventory, Data |
| BossService | Schedules, phases, contribution tracking, capture window (rule B), chests | Combat, Capture |
| ExpeditionService | Team (lead + 2 support), support bonuses, lead swap rules | Inventory |
| TelemetryService | Server-side analytics events (no trait data to clients) | — |

Shared pure modules (`src/shared/`): `Size`, `Rarity`, `CaptureMath`, `CombatMath`. They're unit-tested, and the same test vectors are used by the Python sims (V3.2.2 rule: sims and docs updated together).

## 3. Remote contracts (client → server; everything validated and rate-limited)
| Remote | Payload | Validation | Rate limit | Reply |
|---|---|---|---|---|
| `SelectTarget` (event) | creatureId | Exists, within 60 studs | 10/s | — (the server sets the target) |
| `UseSpecial` (event) | — | Lead alive, cooldown elapsed (server clock) | 4/s | Replicated effect |
| `Dodge` (event) | direction (unit vector) | Cooldown, alive; the server applies i-frames | 2/s | — |
| `AttemptCapture` (function) | creatureId, relicGrade, requestId | See [capture doc §5](WILDBIND_CAPTURE_SYSTEM_V4.md#5-server-validation-and-atomicity) | 1 per 2 s per target; 5 per 10 s | `Bound`, `Failed{nearMiss}`, `Rejected{reason}` |
| `Inspect` (function) | creatureId | Owner, not in a trade or mid-inspection; first call generates (save-then-show) | 1/s | `{hiddenTrait, tier, table}` |
| `Craft` (function) | recipeId, count | Materials (server), bench nearby | 2/s | New stack counts |
| `Gather` (event) | nodeId | Distance, node ready | 2/s | — |
| `SetTeam` (function) | lead, support1, support2 | Owned, distinct, out of combat 5 s | 1/s | Team state |
| `PlaceOnSpot`, `TradeOffer`, `TradeConfirm` | as in V3 | as in V3 | as in V3 | as in V3 |

- **Server → client:** a typed `Sync` with an **allowlisted serializer**. Every outgoing table is built from a per-message field list, and secret fields have no path out.
- **Never accepted from a client:** damage, health, odds, grade ownership, positions of creatures, reward amounts.

## 4. Data (ProfileStore)
- **Profile:** coins, materials, relic stacks, active creatures (≤ capacity + storage), team, sanctuary layout, settings, Journal.
- **Archive:** separate keys in pages (archive cap 5,000; VERIFY the per-key limit).
- **Creature:** `{id, mint{…immutable, checksum}, revealed, growth, location, locked, provenance[]}`.
- **Reveal record** (V4.1, write-once, beside the mint): `hiddenTrait, tier, gen_version, table, inspected_by, time, server_id, checksum`.
- **Mint record:** `gen_version, species, z, coat, visualTrait, hiddenTable, temperament, source, spawn_table, herd/boss id, capture{relic, health, attempt}, first_owner, claim_time, server_id, mint_odds, attribute_index, checksum`.
- **Writes:** capture and trade use one update each (atomic). Session locking prevents dupes on server hop.

## 5. Security
- **Exploit-test checklist** before any public test:
  - remote fuzzing (wrong types, NaN, huge counts);
  - replay and duplicate request ids;
  - teleport-then-capture;
  - capture of creatures that have despawned or are returning;
  - an inspection attempt on a wild id;
  - a payload scan for `hiddenTrait`;
  - two clients capturing in the same frame.
- **Logging:** suspicious rejects are logged per player (server-side).
- **Performance budgets** (VERIFY in the prototype): server heartbeat ≤ 8 ms total, AI ≤ 3 ms, ≤ 40 wild creatures, ≤ 30 replicated effects/s per player, low-end Android ≥ 30 FPS.
