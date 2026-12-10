# Wildbind capture system V4 (PROPOSED)

Capture with consumable devices is APPROVED as a direction (D-027). Everything below is PROPOSED. The deployment method is gated on an IP check (§7).

## 1. The relics (original designs)
A Wildbind Relic is **planted** near a target. It unfolds into a temporary binding structure around the creature, and a successful bind seals the creature into the relic as a carried token.

| Grade | Name | Look (original) | Unfold effect | Odds multiplier | Source | Stack |
|---|---|---|---|---|---|---|
| 1 | **Field Relic** | Hand-woven fibre hoop around a smooth river stone | Grass blades rise and braid into a dome | ×1.0 | Crafted (3 Fibre); 2/h from wildlife drops; Ranger gifts | 99 |
| 2 | **Copper Relic** | Hammered copper torc with three hinged petals | Petals fly out and pin a triangle of copper light | ×1.5 | Crafted (2 Fibre + 2 Copper ore) | 99 |
| 3 | **Verdant Relic** | Living-wood seed pod | Roots burst up and weave a cage that flowers on success | ×2.2 | Crafted (2 ore + 2 Verdant sap; sap is scarce) | 99 |
| 4 | **Azure Relic** | Tide-glass lantern | Rings of water-light spiral down | ×3.2 | Crafted with Elite cores; quest rewards | 50 |
| 5 | **Apex Relic** | Rune-carved obsidian keystone | Raises a circle of standing stones | ×4.5 | World-boss materials; rare nodes | 25 |
| 6 | **Ancient Relic** | Gold-banded reliquary of a Guardian's shed horn | An aurora dome closes from above | ×6.0 | Guardian-only material; very rare | 10 |

**Feedback:**
- **Success:** structure closes, light pulses, then a satisfying "seal" chime; the relic shows the creature's silhouette.
- **Failure:** the structure cracks and dissolves; the creature reacts by temperament (Skittish flees, Aggressive enrages for 5 s +10% damage, Docile stays put).
- **Near miss:** a "so close" crack sound when the roll missed by under 5 points. Honest; derived from the real roll.

**Trading:** every grade is tradable (owner requirement), same-server, with two-step confirmation. **No relic is sold for Robux** (recommendation, [MONETIZATION_V4](MONETIZATION_V4.md)).

## 2. Formula: odds form, capped
```
odds   = base/(1 − base) × M_device × M_health × M_condition
P      = min(cap, odds / (1 + odds))
M_health    = 1 + 2·(1 − h)^1.5            (h = health share; 100% → ×1, 50% → ×1.71, 10% → ×2.71)
M_condition = product of bait ×1.5, unaware/asleep ×1.3, dazed ×1.2; total capped at ×2.0
cap         = 95% wild, 60% Elite, 35% Guardian (shield phases: no capture at all)
```
**Why not the multiplicative start:** `base × device × health × condition` hits 100% for a Rare at 25% health with only a Verdant Relic, so every grade above that is pointless. The odds form keeps each grade meaningful and can never exceed 100%.

**Factors deliberately *not* in the formula:**
- **Hidden trait:** it doesn't exist yet; it's generated at the first inspection ([HIDDEN_TRAIT_SECURITY_V4 §3](HIDDEN_TRAIT_SECURITY_V4.md#3-dormant-in-the-wild-rule)).
- **Player level:** there are no levels.
- **Size:** a rare size shouldn't be harder to keep. Players will chase it anyway.

Temperament enters only through which conditions are available: Docile and Curious allow bait at full health; Aggressive creatures can't be baited.

## 3. Probability tables (fresh, from [v4_balance_output.txt §2](../../tools/sim/v4/v4_balance_output.txt))
P(catch) per attempt, with the expected relics per catch in brackets. Each block lists Field / Copper / Verdant / Azure / Apex / Ancient in turn.

| Target (base) | 100% HP | 75% | 50% | 25% | 10% |
|---|---|---|---|---|---|
| **Common (45%)**: Field | 45% (2.2) | 51% | 58% | 65% | 69% (1.5) |
| Copper | 55% | 61% | 68% | 74% | 77% |
| Verdant | 64% | 69% | 75% | 81% | 83% |
| **Rare (20%)**: Field | 20% (5.0) | 24% | 30% | 36% | 40% (2.5) |
| Copper | 27% | 32% | 39% | 46% | 50% |
| Verdant | 35% | 41% | 48% | 56% | 60% (1.7) |
| Azure | 44% | 50% | 58% | 65% | 68% |
| **Legendary (5%)**: Field | 5% (20) | 6% | 8% | 11% | 12% (8.0) |
| Verdant | 10% | 13% | 17% | 21% | 24% |
| Apex | 19% | 23% | 29% | 35% | 39% (2.6) |
| Ancient | 24% | 28% | 35% | 42% | 46% (2.2) |
| **Elite (4%, cap 60%)**: Azure | 12% | 14% | 19% | 23% | 27% |
| **Guardian (1.5%, cap 35%)**: Apex | 6% | 8% | 10% | 14% | 16% (6.4) |
| Ancient | 8% | 10% | 13% | 17% | 20% (5.0) |

Uncommon and Epic rows are in the output file.

**Peaceful captures are real options:**
- A baited Common at full health with a Field Relic: **55%**.
- A baited Rare with a Copper Relic: **36%**.

**Self-checks (run):** with every bonus stacked, the probability never exceeds its cap. A healthy wild creature is always capturable (≥ 4% per attempt).

## 4. Interaction (mobile first, no aiming)
1. **Target:** tap the creature (or the auto-target ring picks the nearest valid one). The top bar shows its name, health and size class.
2. **Range:** the Capture button appears within **12 studs** and pulses when health is ≤ 50% or bait is active.
3. **Deploy:** tap Capture. The character steps forward and **plants** the relic, which unfolds around the target (assisted, ~0.8 s). PC: press **E**, or click the button. Same range, same odds.
4. **Server:** validates (§5), consumes the relic, rolls, and returns `Bound`, `Failed(nearMiss)` or `Rejected(reason)`.
5. **Retry:** 2 s per-player cooldown on the same target. The creature's reaction may open or close the window.

**Parity:** no manual aiming bonus exists, so PC gets nothing extra from a mouse.

## 5. Server validation and atomicity
The server checks, in order:
- the player is alive and not in a trade;
- the player owns a relic of that grade (counted on the server, never trusted from the client);
- inventory space (or archive room);
- the target exists, is `Wild`, isn't `Returning`, and isn't shielded;
- distance ≤ 12 studs plus a latency slack of 2 studs;
- line of sight (one raycast);
- capture priority (the tagger or their party, [CREATURE_TEMPERAMENT_V4 §4](CREATURE_TEMPERAMENT_V4.md#4-multiplayer));
- per-player rate limit (2 s per target, 5 requests per 10 s overall).

- **Health, odds and grade** are read from server state only; the client sends just `{creatureId, relicGrade}`.
- **Atomic bind:** each creature has a state machine, `Wild → Binding (lock, 0.8 s) → Bound | Wild`. Only one request can hold the lock: others get `Rejected(busy)` and keep their relic. On `Bound`, ownership, the mint record and inventory are written in one ProfileStore update. Despawn and the success reply happen after the write.
- **Failure path:** the relic is consumed only once the roll happens. A rejected request (busy, gone, out of range) never consumes one.
- **Duplicates:** a request id per attempt, idempotent for 10 s, so a network retry can't double-roll.

## 6. Mint record additions (immutable, extends V3.2.2)
- `source = wild_capture`, plus temperament, visual trait and `hiddenTable` (the tier table stamped at capture). The hidden trait itself goes into a separate write-once reveal record at the first inspection (V4.1).
- Capture context: relic grade, health share at capture, attempt number, biome band, server id, time.
- `mint_odds` stays the spawn odds of the individual (species, size, coat and traits from the actual spawn table). Capture chance is kept as provenance ("bound with a Field Relic at 9% health on the 3rd try"), never as rarity.

## 7. IP and originality
- **Risk:** the IP register's item IP-04 already flags Nintendo's patent family asserted against Palworld. **JP 7545191** concerns aiming and throwing an item at a character to capture it [S48]; US 12,403,397 (summoning a sub-character to battle) had a non-final rejection [S47].
- **What we do:** our relics, effects and names are original. Planting with assisted deployment avoids the thrown-projectile mechanic. Companions are never summoned from a capture item; they follow the player from the sanctuary.
- **What we don't claim:** this isn't legal clearance.

**Owner decision V4-02:**
- **Recommended:** prototype with the *planted* deployment, and commission a freedom-to-operate review (JP, US, EU) before any thrown variant is built.
- **Alternative:** a thrown variant only after counsel clears it.
