# Master game design V4.0

**Status key.** **APPROVED**: the owner's V4.0 direction (D-026, D-027). **PROPOSED**: every system, rule and number in the V4 docs. **ASSUMPTION**: values not yet playtested. Nothing in V4 is implemented; no Luau code exists for it.

## 1. What Call the Wild is now
An original Roblox creature world: **Creature Collection + Action Adventure + Combat + Capture + Sanctuary Economy + Trading** (APPROVED direction, owner V4.0 brief, 2026-12-10).

Players explore three habitats around a shared hub and meet wild creatures that each have their own temperament. They approach, sneak or fight; weaken or calm a creature; then deploy a **Wildbind Relic** to capture it. Back home, they inspect it to reveal its hidden trait, display it in their sanctuary for income, take it exploring as a companion, beat bosses with friends, and trade rare individuals.

**Collection stays the heart:** combat, exploration and capture exist to make finding and owning individual creatures more exciting.

## 2. What carries over, and what changes
| Area | Before V4 | V4 (status) | Doc |
|---|---|---|---|
| Creatures as collectibles | D-001: never fighters | Collectibles first; companions fight alongside the player (**D-026 APPROVED**) | [CORE_GAMEPLAY_LOOP_V4](CORE_GAMEPLAY_LOOP_V4.md) |
| Combat, crafting | D-005: none | Mobile-first action combat, relic crafting; still no survival needs, base-building or workers (**D-027 APPROVED**) | [MOBILE_COMBAT_SYSTEM_V4](MOBILE_COMBAT_SYSTEM_V4.md) |
| Permanent log-normal size (D-002, D-008) | Income and rarity only | Kept unchanged; adds combat and environment roles through explicit, capped formulas (PROPOSED) | [SIZE_AND_ABILITY_SCALING_V4](SIZE_AND_ABILITY_SCALING_V4.md) |
| Traits | 4 traits, Night Glow visible | V4.1: **visual** traits (rolled at spawn, visible) and **hidden** traits (generated at the first owner inspection), each in six tiers, Common to Mythical (PROPOSED) | [TRAIT_RARITY_SYSTEM_V4_1](TRAIT_RARITY_SYSTEM_V4_1.md), [HIDDEN_TRAIT_SECURITY_V4](HIDDEN_TRAIT_SECURITY_V4.md) |
| Acquisition | Migration claim (D-003 APPROVED) | Wild capture becomes the main source. **D-003 is still in force**: migration herds become a shared peaceful-capture event (owner decision V4-05) | [WILDBIND_CAPTURE_SYSTEM_V4](WILDBIND_CAPTURE_SYSTEM_V4.md) |
| Rarity, mint record (V3.2.2) | Exact mint odds, frozen record | Kept; adds temperament, capture context and the relic used (PROPOSED) | [TRADING_AND_COLLECTIBLE_VALUE_V4](TRADING_AND_COLLECTIBLE_VALUE_V4.md) |
| Sanctuary, income, growth, archive, Research | V3.2.2 proposals | Kept; growth stage also scales combat; trophies (PROPOSED) | [SANCTUARY_ECONOMY_INTEGRATION_V4](SANCTUARY_ECONOMY_INTEGRATION_V4.md) |
| Companion team | 3 Out Exploring | 1 active + 2 passive support (PROPOSED) | [MOBILE_COMBAT_SYSTEM_V4](MOBILE_COMBAT_SYSTEM_V4.md) |
| Map | Ring Trail, 3 biomes + locked Dunes | Kept; adds danger bands, camps, crafting, bosses (PROPOSED) | [WORLD_MAP_V4](WORLD_MAP_V4.md) |
| Prototype | Stage 0.5 collection greybox (~฿61.5k) | **Superseded** by a combat-and-capture micro prototype (~฿292k, PROPOSED) | [PROTOTYPE_SCOPE_V4](PROTOTYPE_SCOPE_V4.md) |

Older docs remain the record. Where they conflict with this table, the V4 doc is the proposed replacement, and it's approved only where it says so.

## 3. Design rules for every V4 system
1. **Server-authoritative:** generation, traits, health, capture rolls, ownership, currency and rewards.
2. **Individuals matter more than tiers:** a Titanic or Tiny Common with the right trait can beat a plain Legendary in specific jobs ([CREATURE_BATTLE_BALANCE_V4](CREATURE_BATTLE_BALANCE_V4.md) shows where).
3. **Mobile first:** no precision aiming, no combos, no button mashing. PC gets no meaningful advantage.
4. **Nothing stacks without a cap:** capture probability, damage, cooldown, evasion and damage reduction all have hard caps.
5. **Original expression only:** relic designs, creatures, UI and animation are our own. The capture deployment method needs an IP freedom-to-operate check (D-027; [§7 of the capture doc](WILDBIND_CAPTURE_SYSTEM_V4.md#7-ip-and-originality)).
6. **Every system earns its cost:** the micro prototype tests the loop before anything else is built.

## 4. Document map
| # | Doc | Purpose |
|---|---|---|
| 2 | [CORE_GAMEPLAY_LOOP_V4](CORE_GAMEPLAY_LOOP_V4.md) | Loop, first session, session shapes |
| 3 | [CREATURE_TEMPERAMENT_V4](CREATURE_TEMPERAMENT_V4.md) | Six temperaments, AI, multiplayer, performance |
| 4 | [HIDDEN_TRAIT_SECURITY_V4](HIDDEN_TRAIT_SECURITY_V4.md) | Visible vs hidden traits, generation, inspection, threat model |
| 5 | [SIZE_AND_ABILITY_SCALING_V4](SIZE_AND_ABILITY_SCALING_V4.md) | Size perk formulas and per-ability formulas |
| 6 | [WILDBIND_CAPTURE_SYSTEM_V4](WILDBIND_CAPTURE_SYSTEM_V4.md) | Relics, capture formula and tables, flow, security, IP |
| 7 | [MOBILE_COMBAT_SYSTEM_V4](MOBILE_COMBAT_SYSTEM_V4.md) | Combat architecture and mobile layout |
| 8 | [PC_COMBAT_CONTROLS_V4](PC_COMBAT_CONTROLS_V4.md) | PC layout and parity |
| 9 | [CREATURE_BATTLE_BALANCE_V4](CREATURE_BATTLE_BALANCE_V4.md) | Stats, caps, simulation results |
| 10 | [BOSS_AND_WORLD_EVENTS_V4](BOSS_AND_WORLD_EVENTS_V4.md) | Elites, world bosses, Guardians, boss capture |
| 11 | [TRADING_AND_COLLECTIBLE_VALUE_V4](TRADING_AND_COLLECTIBLE_VALUE_V4.md) | Value sources, sealed creatures, relic market |
| 12 | [SANCTUARY_ECONOMY_INTEGRATION_V4](SANCTUARY_ECONOMY_INTEGRATION_V4.md) | How combat connects to the sanctuary |
| 13 | [MONETIZATION_V4](MONETIZATION_V4.md) | Products and what we never sell |
| 14 | [WORLD_MAP_V4](WORLD_MAP_V4.md) | Revised map |
| 15 | [PROTOTYPE_SCOPE_V4](PROTOTYPE_SCOPE_V4.md) | Combat-and-capture micro prototype |
| 16 | [ROBLOX_TECHNICAL_ARCHITECTURE_V4](ROBLOX_TECHNICAL_ARCHITECTURE_V4.md) | Services, remotes, data, replication |
| 17 | [PRODUCTION_ROADMAP_V4](PRODUCTION_ROADMAP_V4.md) | Budgets A/B/C and stages |
| 18 | [OWNER_DECISIONS_V4](OWNER_DECISIONS_V4.md) | What the owner must decide |
| V4.1 | [TRAIT_RARITY_SYSTEM_V4_1](TRAIT_RARITY_SYSTEM_V4_1.md) | Trait categories, six tiers, catalogue, probabilities, inspection reveal |
| V4.2.2 | [FINAL_TECHNICAL_REVIEW_V4_2_2](FINAL_TECHNICAL_REVIEW_V4_2_2.md) | Final technical pass: sealed hidden traits and growth in the economy sim, size class vs exact size, a harder encounter, Eternal Bond narrowed, income concentration, per-player rarity; last documentation pass |
| V4.2.1 | [TRAIT_VALIDATION_V4_2_1](TRAIT_VALIDATION_V4_2_1.md) | Final simulation corrections: single-slot visual draw, per-target marks, Herdcaller attempts, paired build comparison, economy check, first-playable tasks |
| V4.2 | [TRAIT_RARITY_VALIDATION_V4_2](TRAIT_RARITY_VALIDATION_V4_2.md) | Table C results, spawn-weighted visual odds, mechanic sims, stacking rules, catalogue fixes |

**Simulations:**
- [v4_balance.py](../../tools/sim/v4/v4_balance.py), output in [v4_balance_output.txt](../../tools/sim/v4/v4_balance_output.txt). It ran in V4, and every self-check passed.
- [trait_rarity.py](../../tools/sim/v4_1/trait_rarity.py), output in [trait_rarity_output.txt](../../tools/sim/v4_1/trait_rarity_output.txt). It ran in V4.1, and every self-check passed.
- [trait_validation.py](../../tools/sim/v4_2/trait_validation.py), output in [trait_validation_output.txt](../../tools/sim/v4_2/trait_validation_output.txt). It ran in V4.2, and every self-check passed.
- [economy_v4_2_1.py](../../tools/sim/v4_2/economy_v4_2_1.py), output in [economy_v4_2_1_output.txt](../../tools/sim/v4_2/economy_v4_2_1_output.txt). It ran in V4.2.1, and its self-checks passed.
- [draw_map_v4.py](../../tools/map/draw_map_v4.py) draws [MAP_TOPDOWN_V4.png](../../diagrams/MAP_TOPDOWN_V4.png).
