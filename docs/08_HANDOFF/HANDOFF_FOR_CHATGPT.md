# Handoff for ChatGPT (and any independent reviewer)

_Last updated 2026-12-11 by Claude (V4.2.2). Update whenever a major design or technical decision changes._

You are reviewing **Call the Wild** (working title), a commercial Roblox creature-collection game. You can't talk to Claude; this repo is the shared source of truth. Please read [AGENTS.md](../../AGENTS.md) first.

## 0. What is approved and what is not (read first)
> **Status key (current, 2026-12-11, V4.2.2):**
> 1. **Owner-approved (in force):** the broad combat-and-capture direction, **D-026** (amends D-001: companions fight alongside the player, never controlled, never workers) and **D-027** (supersedes D-005 and D-022: combat, capture with Wildbind Relics, relic crafting; still no survival needs, base-building, deep crafting, workers or PvP). Also D-002…D-004 and the other APPROVED rows in the [decision log](../00_FOUNDATION/DECISION_LOG.md).
> 2. **Proposed (NOT approved):** every V4, V4.1, V4.2, V4.2.1 and V4.2.2 detail: trait probabilities and effects, the size formula, capture odds, the capture deployment method (IP review pending), stacking rules, prototype budget A and budgets B/C.
> 3. **Awaiting owner decision now:** V4-01…V4-05 in [OWNER_DECISIONS_V4](../10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md). A-06…A-30 in the [consolidated sheet](V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md) stay open where V4 doesn't replace them.
> 4. **Not started:** Roblox implementation. Next milestone: [first playable tasks CTW-0082…0101](../06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype). Budget A is still PROPOSED; no spending is authorised.
>
> History: until 2026-12-10 the key said D-001 and D-005 forbade combat and companions. That's superseded; the v2…V3.2.2 blocks below keep their original wording as history.

## 1. Vision (APPROVED direction)
"Every creature is one of a kind, and the whole server sees it arrive." Creatures are **collectibles first** that may fight alongside the player as AI companions (D-026), never controlled and never workers. Each has a **permanent server-rolled size**. **Shared migrations** are the signature acquisition hook. Mobile-first combat and capture with Wildbind Relics are allowed (D-027). Original IP only; no survival needs, base-building, deep crafting, workers or PvP, and nothing that copies Palworld or Pokémon expression.

## 2. Latest mechanics (all PROPOSED unless marked)
> **V4.2.2 (2026-12-11, current):** [FINAL_TECHNICAL_REVIEW_V4_2_2](../10_GAMEPLAY_V4/FINAL_TECHNICAL_REVIEW_V4_2_2.md) is the last documentation pass. It covers:
> - the economy sim with sealed hidden traits, per-creature growth, real habitat match and zones;
> - size class (1 in 10,000) vs exact size (1 in 12-13 million);
> - a harder encounter that can be lost (with dodging labelled as a random stand-in);
> - Eternal Bond narrowed to +9% damage and health;
> - income concentration with alternatives;
> - per-player rarity odds.
>
> Python does not test Roblox security or mobile usability.
>
> **History (superseded summaries, newest first):**
>
> **V4.2.1 (2026-12-10):** [TRAIT_VALIDATION_V4_2_1](../10_GAMEPLAY_V4/TRAIT_VALIDATION_V4_2_1.md) is the final simulation correction pass. It covers:
> - the single-slot visual draw (4.69% / 95.31% none);
> - per-target marks and Herdcaller attempts;
> - a paired build comparison;
> - the economy check and the first-playable task list.
>
> Design documentation stops here.
>
> **V4.2 (2026-12-10):** [TRAIT_RARITY_VALIDATION_V4_2](../10_GAMEPLAY_V4/TRAIT_RARITY_VALIDATION_V4_2.md) validates the V4.1 traits. It uses table C throughout, spawn-weighted visual odds, mechanic sims and soft-cap stacking, and found and fixed four over-powered rules. All values PROPOSED.
>
> **V4.1 (2026-12-10):** a tiered trait system in [TRAIT_RARITY_SYSTEM_V4_1](../10_GAMEPLAY_V4/TRAIT_RARITY_SYSTEM_V4_1.md). Hidden traits are generated at the first owner inspection, from a table stamped at capture; all values PROPOSED.
>
> **V4.0 (2026-12-10): read this first.** The owner approved a new direction: creature collection + action adventure + combat + capture + sanctuary economy + trading. It's logged as D-026 and D-027.
> - Start at [MASTER_GAME_DESIGN_V4](../10_GAMEPLAY_V4/MASTER_GAME_DESIGN_V4.md); the owner's open decisions are [OWNER_DECISIONS_V4](../10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md).
> - Every V4 system and number is PROPOSED.
> - Key risks: the capture-throw patent area (IP-04), mobile combat feel, and the cost increase (launch ~1,520 person-days).
>
> **V3.2.2 final consistency pass (2026-12-10):** [FINAL_CONSISTENCY_REPORT](V3_2_2/FINAL_CONSISTENCY_REPORT.md) corrects the V3.2.1 rarity event, provenance, mint record, team selection, donation guard, filter and archive behaviour, and compares offline rates. The [approval sheet](V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md) is the owner's only decision interface; only A-01…A-05 are needed now.
>
> **V3.2.1 correction pass (2026-12-10):** All files are in [V3_2_1/](V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md):
> - [CONSOLIDATED_OWNER_APPROVALS](V3_2_1/CONSOLIDATED_OWNER_APPROVALS.md): every open owner decision on one sheet (A-01…A-30); the five core ones come first.
> - [SIZE_RARITY_CORRECTIONS](V3_2_1/SIZE_RARITY_CORRECTIONS.md), [COMPANION_ECONOMY_MODEL](V3_2_1/COMPANION_ECONOMY_MODEL.md), [CREATURE_SINK_AND_STORAGE](V3_2_1/CREATURE_SINK_AND_STORAGE.md), [OFFLINE_INCOME_MODEL](V3_2_1/OFFLINE_INCOME_MODEL.md), [GROWTH_PROGRESSION_REVIEW](V3_2_1/GROWTH_PROGRESSION_REVIEW.md), [PROTOTYPE_SCOPE_REVIEW](V3_2_1/PROTOTYPE_SCOPE_REVIEW.md).
> - Code: `tools/sim/v3_2_1/` (shared `rarity.py`; the economy extends V3.2's unchanged model).
>
> **V3.2 balance integrity (2026-12-10).** All files are in [V3_2/](V3_2/BALANCE_CONFIGURATION_V3_2.md):
> - [BALANCE_CONFIGURATION_V3_2](V3_2/BALANCE_CONFIGURATION_V3_2.md): one canonical (still PROPOSED) value per balance parameter, generated from `tools/sim/v3_2/balance_config.py`.
> - [TRACKING_STATE_MODEL](V3_2/TRACKING_STATE_MODEL.md): the V3.1 charge formula overcounted (Regular 8.0 → 5.6 trails a day).
> - [SIZE_RARITY_FINAL](V3_2/SIZE_RARITY_FINAL.md): exact rarity from the stored z; 2.85× is 1 in 12.2M.
> - [ECONOMY_SIMULATION_V3_2](V3_2/ECONOMY_SIMULATION_V3_2.md), [MIGRATION_VALIDATION](V3_2/MIGRATION_VALIDATION.md), [CREATURE_COLLECTION_AND_TRADING](V3_2/CREATURE_COLLECTION_AND_TRADING.md), [PROTOTYPE_REVISED](V3_2/PROTOTYPE_REVISED.md), [PRODUCTION_APPROVAL_PLAN](V3_2/PRODUCTION_APPROVAL_PLAN.md).
> 
> Supply is now **14.6 creatures per DAU per day** (Legendary 1 in 252). Owner decisions B-01…B-10 are in [PRODUCTION_APPROVAL_PLAN §6](V3_2/PRODUCTION_APPROVAL_PLAN.md#6-owner-decisions-for-v32). Nothing is approved. The V3.1 block below is history where V3.2 differs.
>
> **V3.1 final design audit (2026-12-10).** It corrects V3 and recommends **Scope B "D-plus"** with the **Balanced** budget:
> - an expedition team of 3 (1 visible lead + 2 pack);
> - 12 species signature abilities;
> - 3 size-gate tiers;
> - Wild Trials and Ancient Visits;
> - **no combat at launch** (D-005 kept; *superseded by D-027 on 2026-12-10*).
> 
> Corrected numbers:
> - Supply is **15.3 creatures per DAU per day** (V3 double-counted Leaders).
> - Tracking yields 0.72 creatures per charge.
> - The 0.41× creature is Microscopic.
> - Companions keep earning ("Out exploring").
> 
> Nothing is approved. The owner's list is [V3_1/OWNER_FINAL_DECISIONS](V3_1/OWNER_FINAL_DECISIONS.md) (F-01…F-13). All V3.1 docs are in [V3_1/](V3_1/OWNER_FINAL_DECISIONS.md). The V3 block below is history.

> **V3 product direction review (2026-12-10, superseded by V3.1 where they differ).** The owner asked to reach Pokémon/Palworld players while keeping the collectible economy. v3 compares four directions and recommends **D-scoped**:
> - One companion follows you and has one field verb (Sniff/Dig/Shove/Glow).
> - **Size gates access** (Pocket-only burrows, Colossal-only boulders), never strength.
> - Co-op non-combat Wild Trials; **no combat at launch** (*superseded by D-027*).
> - Leader Trust replaced by **Pledge**; a 24 h Sanctuary Vault; Long Rest removed (12 h offline for all).
>
> This needs D-001 amended (owner decision). Docs: [comparison](GAME_DIRECTION_COMPARISON_V3.md), [companions](CREATURE_COMPANION_SYSTEM_V3.md), [gameplay](GAMEPLAY_V3_PROPOSAL.md), [sim audit](ECONOMY_SIMULATION_AUDIT_V3.md), [monetization](MONETIZATION_REVIEW_V3.md), [IP](IP_DISTINCTIVENESS_V3.md), [decisions](OWNER_DECISIONS_V3.md).
>
> **Independent review v2 (2026-12-10) proposes changes to several items below; none is approved yet.** Start with [INDEPENDENT_REVIEW_V2](INDEPENDENT_REVIEW_V2.md) and [OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md). Headline proposals:
> - Direction C, "Herds and Tracks": the migration stays the shared heartbeat, and Tracking in the existing biome wedges fills the gaps between herds ([comparison](GAME_DIRECTION_COMPARISON.md), [gameplay v2](GAMEPLAY_V2_PROPOSAL.md)).
> - Migration: 10 fixed Followers + Straggler guarantee, 1.0 s contest window, grazing stops, Leader Trust, Grand at :00/:30.
> - Size: one σ 0.20 for every launch species; store the raw roll `z`; exact "1 in N"; Pocket Pal for tiny creatures.
> - Economy: flatter income and polynomial costs, with renewable sinks ([economy v2](ECONOMY_REVIEW_V2.md)).
> - Monetization: no capacity, offline-rate or growth sales; Stampede Horn replaced by a non-random Festival Horn ([monetization v2](MONETIZATION_V2.md)).
> - Doc number mismatches are listed in the [audit](TECHNICAL_CONSISTENCY_AUDIT.md).

- **Size:** log-normal, median 1.00×, σ by species variance (0.15/0.20/0.25), clamp 0.25-4.0×; 9 percentile classes from Microscopic (1/10,000) to Titanic (1/10,000); stored with percentile and distribution version; immutable. 10M-roll simulation verified. → [SIZE](../02_GAME_DESIGN/SIZE_RANDOMIZATION.md)
- **Rarity axes:** species tier (5) + size class + coat (Standard/Dusk 1:40/Gilded 1:400/Aurora 1:4,000) + trait (~10%, 4 traits). One "1 in N" rarity score. → [CREATURE](../02_GAME_DESIGN/CREATURE_SYSTEM.md), [PERKS](../02_GAME_DESIGN/PERKS_AND_MUTATIONS.md)
- **Migration:** every 5 min. 6-10 visible Followers (each player claims one with a 3 s hold) + 1 Leader (Rare+) won by weighted draw in the Calling Circle; Bond pity 1.0-3.0×; every 8th is a Grand Migration; Leader tier odds scale with server population to stop private-server farming; Robux never affects Leader odds. → [MIGRATION](../02_GAME_DESIGN/MIGRATION_EVENTS.md)
- **Sanctuary:** 6-30 spots, habitat zones (+25% match), habitat levels (+12%/level), offline 30%/8 h, no collect chore. → [SANCTUARY](../02_GAME_DESIGN/SANCTUARY_SYSTEM.md)
- **Growth:** Young → Adult → Elder while displayed; income/visual only; never touches size roll.
- **Economy:** one soft currency (Coins), **not sold for Robux at launch**; creature supply fixed by odds; exponential sinks; 5% coin burn on trades. → [ECONOMY](../02_GAME_DESIGN/ECONOMY.md)
- **Trading:** same-server; Ready resets on change; 5 s review; lopsided warning; Trade Ready quiz; write-ahead journal with idempotent replay; PolicyService gating. → [TRADING](../02_GAME_DESIGN/TRADING_SYSTEM.md)
- **Map:** Ring Trail (hub center, 8 plots on a ring, herd loop between); River Valley rejected for fairness. → [MAP](../02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md)
- **Tech:** Rojo + Git, plain service modules, ProfileStore, deterministic herd path rendered client-side. → [ARCH](../03_TECHNICAL/TECHNICAL_ARCHITECTURE.md)
- **Monetization:** passes (spots, storage, offline), subscription, cosmetics, Stampede Horn (server event with odds disclosure), private servers, rewarded video. → [MONETIZATION](../05_BUSINESS/MONETIZATION.md)

## 3. Important decisions
See [DECISION_LOG](../00_FOUNDATION/DECISION_LOG.md). APPROVED: D-002…D-004, D-006, D-007, D-025 (low-poly art), D-026 and D-027 (D-001 amended by D-026; D-005 superseded by D-027). PROPOSED: D-008…D-021 (D-010's trait axis is replaced in proposal by the V4.1 visual + hidden traits).

## 4. Roadmap status
Phase 0 done (first pass); Phase 1 design finished and waiting on owner decisions V4-01…V4-05. No game code yet. Next: the first playable (CTW-0082…0101). → [ROADMAP](../06_PRODUCTION/MASTER_ROADMAP.md), [BACKLOG](../06_PRODUCTION/TASK_BACKLOG.md)

## 5. Recent changes
2026-12-11: V4.2.2 final technical review (simulation lifecycle, growth, size rarity, hard encounter, concentration, rarity reading).
2026-12-10: Project created; full documentation and simulations. Low-poly art (D-025) and 29 concept images. Independent review v2, V3 direction review, V3.1 final audit, V3.2 balance integrity and the V3.2.1 correction pass (proposals only). → [CHANGELOG](../../CHANGELOG.md)

## 6. Open questions
→ [OPEN_QUESTIONS](OPEN_QUESTIONS.md) (title trademark risk, team/budget, Rojo, size class names).

## 7. Top risks
1. **Discovery/market timing**: the creature/garden trend may cool; Roblox bookings fell YoY in Q3 2026 [S05].
2. **Hook unproven**: is a visible shared herd more exciting than private rolls? (A-01) Test with greybox first.
3. **Title trademark conflict** (IP-01).
4. **Trade integrity bugs** (dupes destroy economies): mitigated by journal + chaos tests.
5. **Art throughput**: 12 species + map is the longest MVP track.

## 8. Please review independently
0. Review the **v3 direction** first: is D-scoped the right balance, and is "size gates access, never strength" enough to keep collectible value once creatures do things? Then the **v2 proposals**, especially direction C and the Leader Trust rule: are they the simplest fix?
1. Is the **Follower + Leader** split the simplest exciting version of the migration? Would you cut anything?
2. Are **three rarity axes** too many for 9-12 year olds? Is the "1 in N" score enough to make them legible?
3. Is the **log-normal σ = 0.20** spread visually exciting enough? Would a fat-tailed mixture be better?
4. Monetization: is excluding coin packs leaving too much revenue on the table, or is it the right trust trade-off?
5. Any **policy or IP risks** we missed (Roblox paid-random-item rules, Select eligibility for trading games)?
6. Economy: is the day-1 pace (6 → 12-17 spots) too fast? Late-game sink plan sufficient?
Write findings into [OPEN_QUESTIONS § Reviewer findings](OPEN_QUESTIONS.md#reviewer-findings).
