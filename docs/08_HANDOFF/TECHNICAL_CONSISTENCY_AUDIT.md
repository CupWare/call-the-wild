# Technical consistency audit (v2 review)

**Status: PROPOSED.** Audit of the docs only: no game code exists and none was written. Each proposed value takes effect only after owner approval ([OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md)).

## 1. Numbers that must agree everywhere
**Rule after approval:** every number below lives in one config module (`Shared/Config/*.luau`). Docs link to it instead of repeating values where possible. A unit test asserts the cross-checks marked ✔.

| Quantity | Where it appears today (values) | Consistent? | Proposed single value |
|---|---|---|---|
| Max sanctuary spots | SANCTUARY "6 → 30"; GDD "6 → 30"; DATA_MODEL "6..30, +6 pass"; MONETIZATION "30 → 36"; MAP "30 × 8 = 240"; PERFORMANCE "8 × 36 = 288" | **No** (R-12) | v2: base 6 → 24, +4 per habitat zone (max 44 after 5 zones). Showcase Wing adds 4 **display-only** pedestals (no income). Worst-case displayed per server = 8 × (44 + 1 showcase + 4 wing) = **392** → PERFORMANCE must budget for it ✔ |
| Server size | D-015, PERFORMANCE, TECH (8) | Yes | 8 |
| Followers per herd | MIGRATION/D-012 `clamp(P+2, 6, 10)`; ECONOMY "8 Followers" | **No** (R-01, R-20) | **10 fixed** (= server size + 2) ✔ |
| Herd interval | MIGRATION 300 s; D-013; backlog CTW-0031 "5-min" | Yes (v1) | v2: 360 s + Grand at :00/:30 UTC |
| Leader tiers | MIGRATION 78/20/2 & Grand 88/12; economy_sim blended 75/22/3 | **No** (R-11) | Design tables; sims use them exactly ✔ |
| Herd speed vs walk speed | MIGRATION/MAP 12 studs/s; MAP walk 16 | Yes, but unfair (R-03) | 12 + 4 grazing stops × 9 s |
| Storage | SANCTUARY 150 (+350 pass = 500); DATA_MODEL estimate at 500 | Yes | 150 / 500 ✔ |
| Size clamp | D-008, SIZE, GDD 0.25-4.0 | Yes | Keep |
| Size σ | SIZE/GDD 0.15/0.20/0.25 by species; CREATURE_SYSTEM gives Epic/Legendary Low | Consistent but backwards (R-07) | 0.20 for every launch species |
| Percentile precision | SIZE, DATA_MODEL 6 dp | Insufficient (R-06) | Store `z` (5 dp) ✔ |
| Offline income | ECONOMY/SANCTUARY 30% for 8 h; Long Rest 50% for 16 h | Yes (v1) | v2: 30% for 8 h; Long Rest cap 14 h, same rate |
| Paid-origin | CREATURE `paidOrigin`; DATA_MODEL `po`; origin enum includes `"stampede"`; TRADING gating | Yes | v2: no paid random items at launch, so `po` stays false. Keep the field (future-proof). Remove `"stampede"` from the origin enum; add `"track"`, `"stray"`, `"welcome"` |
| Bond | MIGRATION/DATA_MODEL 1.0-3.0, +0.25 | Yes | Keep |
| Growth | CREATURE_SYSTEM stage table; economy_sim ignores growth | Sim gap | Sims include growth (done in economy_review_v2.py) |
| Rarity score | CREATURE_SYSTEM §5 formula; TRADING sums it | **Not a probability; sums meaningless** (R-09) | "1 in N spawns" from generator tables; trade compare uses medians |
| Triangle budget | PERFORMANCE ≤ 1,500 (D-025); Leo kit 3k-8k (fillers 500-1k) | **No** (R-19) | ≤ 1,500 via the kit's filler route |
| Rigs | CREATURE_SYSTEM: Quad-S/Quad-L/Bird; sheets ART-07, ART-10 upright | **No** | Redraw upright sheets four-legged |

## 2. Data model changes needed for v2 (if approved)
```lua
-- Creature (additions/changes)
z: number,          -- raw normal roll, 5 dp           IMMUTABLE (replaces pc as the source of truth)
pc: number?,        -- DEPRECATED: derived from z for display; stop writing it
og: string,         -- "follower"|"leader"|"grand"|"stray"|"track"|"welcome"|"pass"|"admin"   IMMUTABLE
cv: number,         -- catalog version at birth (which source tables generated it)           IMMUTABLE

-- Profile (additions)
sanctuary.zones: number,            -- habitat zones unlocked (0..5)
sanctuary.wing: { [number]: string }?,  -- Showcase Wing pedestals (display only, no income)
pocketPal: string?,                 -- uid carried (not displayed, earns nothing)
wishlist: { { sp: string, minClass: string? } },   -- 5 slots (+5 Wishlist+/Club)
tracking: { charges: number, nextAt: number, freeDay: number },   -- server-authoritative
trust: (not persisted)              -- per herd, server memory only
```
- **Immutability:** extend the v1 rule (the data layer exposes immutable fields read-only, plus a unit test that scans for writes) to `z`, `og` and `cv`.
- **Catalog versioning:** source tables (Follower/Leader/Grand/Track weights and condition modifiers) carry a `catalogVersion`. The "1 in N spawns" display uses the probabilities of the creature's `cv`, so old creatures keep honest numbers after content updates change the mix.

## 3. Server authority and remotes (new or changed in v2)
| Remote | Dir | Server checks | Rate limit |
|---|---|---|---|
| `CallStart(targetId)` / `CallStop` | C→S | Target exists (herd member, track encounter or welcome stray) and belongs to this player when personal; distance to the server-computed position ≤ 20 (+6 tolerance); one Follower per herd; storage not full | 4/s |
| `TrackStart(biomeNodeId)` | C→S | Has a charge (or the daily free track); node is valid for current conditions; player within 30 studs of the node | 1/s |
| `TrackClue(clueIdx)` | C→S | Clues in order; distance to the server-known clue position; minimum 1 s between clues (anti-teleport) | 2/s |
| `PocketPalSet(uid?)` | C→S | Owns uid; class is Pocket or Microscopic; not placed | 1/s |
| `WishlistSet(list)` | C→S | ≤ slot count; valid species and class ids; text never accepted | 1/10 s |
| `CircleHold(bool)` | C→S | unchanged (checked every 0.25 s) | 4/s |

- **Trust** is computed only on the server (25-stud radius, 1 per 5 s, cap 6). There is no client remote.
- **Personal encounters:** the server picks the encounter position and rolls the creature, then tells only that client to render it. The claim is validated against the server's position, so another client cannot claim or see it.
- **Contest window:** the server records the receive time of each `CallStart` per target. Calls within 1.0 s of the first join the contest, resolved by the server RNG at completion.

## 4. Trade transactions
The v1 protocol (PendingTrades for both players → TradeLog COMMITTING as the commit point → apply → save → COMMITTED, idempotent replay) is sound and stays.

v2 additions:
- The trade compare UI needs **per-bucket medians** (species × size class × coat). Compute them from the TradeLog in a scheduled job into an OrderedDataStore or MemoryStore summary, at most hourly. Never compute them per request.
- Wishlist counts are **server-scoped** ("Wanted by N rangers here"), computed in memory from players present. No DataStore cost.

## 5. DataStore budget (8 players)
- v1 estimate is unchanged: ProfileStore autosave plus trade writes, well under the 380 writes/min per-server budget [S13].
- Tracking claims are profile changes saved by the normal autosave. There are no extra writes per clue.

## 6. Mobile performance
| Item | v1 | v2 | Action |
|---|---|---|---|
| Displayed creatures per server (worst case) | 240 or 288 (docs disagree) | **392** | Idle-only beyond the streaming radius; LOD1 ≤ 400 tris; freeze pose beyond 150 studs; budget test with 392 |
| Herd animated | ≤ 11 | ≤ 11 | |
| Tracking | none | 1 personal encounter + clue props per player | Clue props static; the encounter renders on its owner's client only |
| Grazing stops | none | herd idles 4 × 9 s | Reuse the graze clip |

## 7. Content pipeline
- One species = mesh + attachments on a shared rig + palette entries + catalog row + condition modifiers + Field Journal hint text. The kit sheet format is in [CREATURE_ART_GUIDELINES](../04_UX_AND_ART/CREATURE_ART_GUIDELINES.md#reference-sheet-format).
- Size-tier attachments: 2 per species (giant detail, tiny fluff).
- Condition tables are data (config). New weather or time conditions need no code.

## 8. Testing requirements to add
1. Config cross-check test: spots, Followers ≥ server size + 2, Leader tables sum to 1, the size class table matches the σ thresholds.
2. Immutability scan for `z`, `og` and `cv`.
3. "1 in N" unit tests against size_review_v2.py values (e.g. 2.85× → 12,227,473 ± 0.1%).
4. Contest-window fairness test (simulated RTT 50 vs 300 ms; ≤ 5 pp difference).
5. Straggler guarantee test (0 eligible players empty-handed in 500 simulated herds).
6. Tracking supply test: claims/hour per player ≤ 10 + 2 banked + 1 daily.
7. Performance budget test at 392 displayed creatures on a 2021-class phone.
