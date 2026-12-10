# Prototype scope V4: combat-and-capture micro prototype (PROPOSED; needs owner budget approval V4-01)

It **replaces** the V3.2.1 Stage 0.5 collection greybox, which no longer tests the game.

**Nothing is built yet.** Building starts only after V4-01 (budget) and V4-02 (deployment method) are approved.

## 1. Scope
| Item | In the prototype |
|---|---|
| Environment | One small Meadow (≈ 250 × 250 studs): peaceful glade, skittish patch, aggressive nest, boss clearing, 1 camp, 1 sanctuary plot per player |
| Species (3 original placeholders on 2 rigs) | **Clovertail** (Docile/Curious), **Dandelynx** (Skittish), **Bumbleboar** (Territorial/Aggressive; the enemy, with 3 attack patterns: charge, tusk sweep (area), stomp (ring)) |
| Generation | Server roll at spawn: species, z (size), coat, visual trait (Verdant, Luminous), temperament. Hidden trait generated at first inspection: one trait per tier, test odds ([V4.1 §9](TRAIT_RARITY_SYSTEM_V4_1.md#9-prototype-subset)) |
| Inspection | Server-verified reveal, stored value, sealed card before it |
| Relics | Field and Copper (planted deployment); fibre and ore nodes; one craft bench |
| Capture | Odds formula, health factor, bait, cap; atomic bind; priority tag |
| Combat | 1 active companion, auto-attack, 1 special per species, dodge with i-frames, assisted targeting, 3 telegraph types |
| Boss | **Elder Bumbleboar** (Huge, 3× health, 3 patterns + enrage at 30%); capturable, cap 60% |
| Sanctuary | 4 display spots, passive income counter, card compare view |
| Trading | **Mock** comparison only: two cards side by side with value axes. No real exchange |
| Platforms | Roblox mobile (iOS and Android phones, one low-end Android) and PC. Tested on real devices |
| Data | Session only (no DataStore); a seeded generator so test sessions can be reproduced |

## 2. The sequence players go through
1. Enter the Meadow.
2. Find a Curious Clovertail.
3. Capture it with a Field Relic.
4. Return to the sanctuary.
5. Inspect it: the hidden trait is generated and revealed, with its tier.
6. Notice its size on the card.
7. Make it the lead companion.
8. Meet an Aggressive Bumbleboar.
9. The companion fights automatically.
10. Dodge a telegraphed charge.
11. Weaken the boar.
12. Deploy a relic.
13. The server rolls the capture.
14. Return home.
15. Compare both creatures.

Then optionally: craft a Copper Relic, and fight the Elder Bumbleboar with 2-4 players.

## 3. Tests and evidence (kept separate)
| Question | Evidence | Pass signal (go) |
|---|---|---|
| Mobile usability | Observed sessions on phones; task success without help | ≥ 80% finish steps 1-15 unaided |
| PC usability and parity | Same tasks; telemetry by platform | PC advantage < 10% on capture rate, damage taken, time to win |
| Combat readability | Dodge success per telegraph type; "what hit me?" interviews | Mobile dodge ≥ 70% on 0.8 s telegraphs |
| Capture clarity | Can players say why a capture failed? | ≥ 75% explain it (health, grade, bait) |
| Capture excitement, trait reveal, size appreciation, attachment | Stated-preference survey after the session (separate from usability) | Mean ≥ 4/5 on each; companion picks driven by size or trait in ≥ 50% of cases |
| Performance | MicroProfiler on the server; FPS on a low-end Android | Server AI ≤ 3 ms; ≥ 30 FPS with 8 players and 20 creatures |
| Network security | Exploit script pass (remote fuzzing, payload inspection for hidden traits) | 0 hidden-trait leaks; 0 accepted forged captures |
| Multiplayer race conditions | 4 testers capturing the same creature in the same second; 50 scripted bot clients in Studio's multi-client test | Exactly one bind; no relic lost on rejected requests |

**What this can't prove:** retention (D1/D7). A solo Studio test is never taken as proof of multiplayer reliability.

## 4. Not in the prototype
Wetland and Pine Ridge, more species, Verdant+ relics, world bosses and Guardians, real trading, persistence, offline income, growth timers (stage shown statically), Research, archive, monetisation, migration, cosmetics.

## 5. Team and time
See [PRODUCTION_ROADMAP_V4 §A](PRODUCTION_ROADMAP_V4.md#a-combat-and-capture-micro-prototype). About 69 person-days, 6-7 calendar weeks.
