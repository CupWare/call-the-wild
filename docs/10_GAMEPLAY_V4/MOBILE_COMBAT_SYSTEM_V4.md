# Mobile combat system V4 (PROPOSED)

**Goal:** easy hands, deep choices. The depth comes from *which individual* you bring and how you read an encounter, not from execution.

## 1. Architecture
| Part | Rule |
|---|---|
| Team | 1 **active** companion (fights, visible) + 2 **passive support** (stay in their sanctuary display spots, earning, as in V3.2.2; they grant team bonuses) |
| Support bonuses | Each support creature gives one passive by its verb: Sniff (+20% detection range), Dig (+15% materials), Glow (+10% capture odds multiplier in dark areas), Shove (+15% stagger). Size class scales it (×M). Total support bonus cap +30% per stat |
| Swap lead | Out of combat only (5 s out of combat), from the team panel. A quick swap in combat is a **later** feature, evaluated after the vertical slice |
| Basic attack | Automatic every 1.2 s against the current target, when within the companion's range (melee 6 studs; ranged species 18) |
| Targeting | Auto-targets the nearest hostile that threatens you; tap another creature to switch. A target ring shows the choice |
| Special | 1 per species, 10 s base cooldown (size and Swift reduce it, cap −35%). Examples: Clovertail **Burrow Rush** (dash + daze), Bumbleboar **Tusk Sweep** (arc, knockback), Dandelynx **Pollen Flash** (blind 2 s), Mossmoose **Moss Wall** (blocks a lane 4 s) |
| Dodge | Player roll, 1.5 s cooldown, **0.35 s invulnerability**; the companion also hops clear of a telegraph it's inside |
| Capture | Contextual; see the [capture doc](WILDBIND_CAPTURE_SYSTEM_V4.md#4-interaction-mobile-first-no-aiming) |

## 2. Mobile layout (landscape; thumbs only)
```
┌──────────────────────────────────────────────────────────────┐
│ [♥ You 500]  [Companion ♥ 700]      TARGET: Bumbleboar  Large │
│                                      ███████░░░ 68%  ⚠ Aggr.  │
│                                                              │
│                                                              │
│                                                  (CAPTURE)   │  ← appears in range; pulses ≤50% HP
│   ( joystick )                         (SPECIAL ⟳) (DODGE)   │
│                                              (INTERACT)      │
└──────────────────────────────────────────────────────────────┘
```
- **Sizes:** buttons ≥ 64 px, Dodge 88 px. Thumb arcs place the most-used buttons (Dodge, Special) under the resting right thumb.
- **Rules:** no combos; no hold-to-charge; no mashing (holding nothing does nothing extra); no aiming.
- **Accessibility:** a left-handed mirror option; a colour-blind-safe telegraph palette (shape plus colour); reduced-flash mode; scalable HUD.

## 3. Telegraph language (readable on a 5-inch screen)
| Cue | Means | Shape + colour | Minimum warning |
|---|---|---|---|
| Ground circle filling | Area attack | Filling disc, red-orange, with a dashed edge | 0.8 s |
| Lane stripe + body lowering | Charge | Long rectangle with arrows | 0.8 s |
| Glowing wind-up + rising pitch | Heavy hit: dodge | Glint on the creature, sound cue | 0.6 s |
| Dizzy stars + slump | Vulnerable: use the special | Yellow stars, 2 s | — |
| Blue sparkles around the creature | Capture window improved (dazed) | Sparkles | — |

**Parity rule:** every telegraph is ≥ 0.8 s on all platforms. The sim showed mobile dodge success (70%, ASSUMPTION) leads to **+34%** damage taken vs PC (80%). Longer telegraphs plus 0.35 s i-frames (≈77% mobile) cut the gap to **+13%** ([battle balance](CREATURE_BATTLE_BALANCE_V4.md#4-mobile-vs-pc)).

## 4. Rules for fights
- **Health:** player 500 (regenerates 5%/s after 6 s out of combat); companion 700 × tier stat × growth stage.
- **Defensive stats:** only two, damage reduction and evasion, both capped (30% / 25%).
- **Status effects (three only):**
  - **Stagger:** interrupts the wind-up, delays the next attack 1.5 s.
  - **Slow:** −30% move for 3 s.
  - **Daze:** no attacks for 2 s, and capture condition ×1.2.
- **Aggro:** as in the temperament doc. The companion draws aggro when it hits harder than you in the last 5 s.
- **Knockback:** from big companions; small enemies fly further (scaled by mass ratio), bosses resist.
- **Defeat:**
  - At 0 health the **companion faints**: it returns to the sanctuary to rest for 60 s, and you can swap in a support creature.
  - The **player** at 0 health respawns at the nearest camp (≤ 15 s walk back to the band).
  - Nothing is lost: no relic loss, no creature loss, no coin loss.
- **Not built:** player weapons, armour, gear stats, PvP, creature permadeath, mana/energy bars.
