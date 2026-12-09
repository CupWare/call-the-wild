# Game Design Document: Call the Wild (working title)

Version 0.1, 2026-12-10, **PROPOSED** (first full proposal). This is the master overview: each section summarizes and links to the detailed doc, which wins if they disagree.

## 1. Executive summary
An original Roblox creature-collection game where every creature is a one-of-a-kind collectible with a permanent, server-rolled **size**, a rare **coat** and sometimes a **trait**. Every 5 minutes a **migration** crosses the server: players hold **Call** to claim one herd Follower each, then gather at the Crossing Stone where one player wins the herd's rare **Leader**. Creatures live in a public **sanctuary**, earn coins and grow, and are **traded** between players. The design targets Roblox Select players (9-15) with a 16+ trading segment, is mobile-first, and is cheap to extend with new species. Brief: [PROJECT_BRIEF](../00_FOUNDATION/PROJECT_BRIEF.md).

## 2. Game vision
"Every creature is one of a kind, and the whole server sees it arrive." [GAME_VISION](../00_FOUNDATION/GAME_VISION.md)

## 3. Target audience
Primary: collectors 9-15 on phones, often without chat. Secondary: 16+ traders. Tertiary: relaxers. [TARGET_AUDIENCE](../01_RESEARCH/TARGET_AUDIENCE.md)

## 4. Unique selling proposition
1. **Rarity you can see before you claim it**: rolled creatures walk through the world at their real size and coat.
2. **Size as a clean, percentile-based collectible stat** ("Colossal · Top 0.06%").
3. **A shared claim moment** (Calling Circle) that's fair (Bond pity, no paid odds) and social.
4. **No paid random rolls on core content**, which builds trust and makes trade value feel earned.

## 5. Core gameplay pillars
One of a kind · The herd arrives · Show it off · Simple to play, deep to master. [GAME_PILLARS](../00_FOUNDATION/GAME_PILLARS.md)

## 6. Core gameplay loop
Spot → Call → Own → Display → Earn → Upgrade → Trade → Spot rarer. [CORE_GAMEPLAY_LOOP](CORE_GAMEPLAY_LOOP.md)

## 7. Short-session gameplay
10-15 min: welcome-back coins, 2-3 migrations, one Follower each, one Circle entry, one upgrade, a daily task. [Loop doc §Short session](CORE_GAMEPLAY_LOOP.md#short-session-10-15-min-phone)

## 8. Long-session gameplay
1-2 h: Grand Migrations (every 8th), trading, sanctuary design, Field Journal hunting, records. [Loop doc §Long session](CORE_GAMEPLAY_LOOP.md#long-session-1-2-h)

## 9. Daily progression
Offline earnings + Elders finishing, 3 Field Tasks, login streak (gentle step-back on a miss). [PROGRESSION_SYSTEM](PROGRESSION_SYSTEM.md#daily)

## 10. Weekly progression
Weekly Expedition goal, Species of the Week, weekly content/event cadence. [PROGRESSION_SYSTEM](PROGRESSION_SYSTEM.md#weekly), [LIVE_OPERATIONS](../05_BUSINESS/LIVE_OPERATIONS.md)

## 11. Creature discovery
Discovery happens in migrations: tap any herd member for a quick card (species, size class, coat, trait) before claiming; the Watchtower previews the next Leader; the Field Journal records "Seen" vs "Owned". [MIGRATION_EVENTS](MIGRATION_EVENTS.md)

## 12. Creature collection
12 MVP species in 3 habitats, 5 tiers; each creature an individual with immutable birth attributes, provenance and a "1 in N" rarity score. [CREATURE_SYSTEM](CREATURE_SYSTEM.md)

## 13. Randomized size mechanics
Log-normal (σ 0.15/0.20/0.25 by species variance), clamp 0.25-4.0×, 9 percentile classes from Microscopic (1 in 10,000) to Titanic (1 in 10,000). Stored forever with distribution version. 10M-roll simulation verified. [SIZE_RANDOMIZATION](SIZE_RANDOMIZATION.md)

## 14. Creature growth
Young → Adult → Elder by time on display (online and offline); changes visual scale (Young only) and income; never the size roll. [CREATURE_SYSTEM §4](CREATURE_SYSTEM.md#4-growth-d-011)

## 15. Creature perks
Traits: Thrifty, Herdmate, Night Glow, Keen Caller; ~10% of creatures, max one, never affect Leader odds. [PERKS_AND_MUTATIONS](PERKS_AND_MUTATIONS.md)

## 16. Mutations
Coats: Standard, Dusk (1/40, 2×), Gilded (1/400, 5×), Aurora (1/4,000, 15×). Material/palette driven, near-zero art cost per species. [PERKS_AND_MUTATIONS](PERKS_AND_MUTATIONS.md)

## 17. Passive income
Per-creature income from tier × size class × coat × stage × trait × habitat match × habitat level; direct to wallet; offline 30% up to 8 h. [SANCTUARY_SYSTEM](SANCTUARY_SYSTEM.md#income)

## 18. Sanctuary progression
6 → 30 spots, habitat levels 0-25, decor, Showcase spot, visiting/Admire. [SANCTUARY_SYSTEM](SANCTUARY_SYSTEM.md)

## 19. Migration events
Every 5 min; 6-10 Followers (one claim each, 3 s hold) + 1 Leader (weighted draw, Bond pity 1-3×); every 8th is Grand; population scaling stops private-server farming. [MIGRATION_EVENTS](MIGRATION_EVENTS.md)

## 20. Trading
Same-server, 9 creatures + coins per side, Ready → 5 s review → Confirm, lopsided-trade warning, Trade Ready quiz, write-ahead journal, PolicyService gating. [TRADING_SYSTEM](TRADING_SYSTEM.md)

## 21. Economy
One soft currency (Coins, not sold for Robux). Creature supply fixed by odds; exponential coin sinks; 90-day simulation for three play styles. [ECONOMY](ECONOMY.md)

## 22. Social systems
Chat-independent: shared herd, banners, global ticker, shareable cards, visits/Admire, Records Board, emotes. [SOCIAL_SYSTEMS](SOCIAL_SYSTEMS.md)

## 23. UI/UX
Mobile-first; one big CALL button; inspection card as the hero screen. [UI_UX_DESIGN](../04_UX_AND_ART/UI_UX_DESIGN.md)

## 24. Monetization
Passes (spots, storage, offline), subscription, cosmetics, Stampede Horn (server event, disclosed odds), private servers, rewarded ads. No paid odds on Leaders, no coin packs at launch. [MONETIZATION](../05_BUSINESS/MONETIZATION.md), [REVENUE_MODEL](../05_BUSINESS/REVENUE_MODEL.md)

## 25. Live operations
Weekly species/coat drops, monthly habitat or event, seasonal coats, community records. [LIVE_OPERATIONS](../05_BUSINESS/LIVE_OPERATIONS.md)

## 26. Content updates
Data-driven species catalog on shared rigs: a new Common takes ~1-2 artist days ([ASSET_PIPELINE](../04_UX_AND_ART/ASSET_PIPELINE.md)); a new habitat needs a biome wedge, a gate and 4 species.

## 27. Technical requirements
Rojo + Git, service modules, ProfileStore, deterministic herd paths, write-ahead trade journal. [TECHNICAL_ARCHITECTURE](../03_TECHNICAL/TECHNICAL_ARCHITECTURE.md)

## 28. Performance requirements
60 FPS on mid PC, ≥ 30 FPS on 2021-class phones, < 1.2 GB client memory, server heartbeat ≥ 55 Hz with 8 players. [PERFORMANCE](../03_TECHNICAL/PERFORMANCE.md)

## 29. Anti-exploit requirements
Server-authoritative RNG, ownership and currency; validated, rate-limited remotes; position checks; dupe audits. [SECURITY_AND_ANTI_EXPLOIT](../03_TECHNICAL/SECURITY_AND_ANTI_EXPLOIT.md)

## 30. Launch requirements
Policy compliance (odds UI, PolicyService), Select eligibility, analytics, support tooling, soft-launch KPIs met. [LAUNCH_CHECKLIST](../06_PRODUCTION/LAUNCH_CHECKLIST.md)

## 31. Deliberately cut or deferred
| Feature | Why cut/deferred |
|---|---|
| Combat, riding, creature workers | Owner decisions D-001, D-005 |
| Breeding | Big system; would flood supply and break size scarcity |
| Combining duplicates (Neon-style) | Extra system; revisit as late sink |
| Paid eggs / gacha | Policy burden, trust cost, pay-to-win feel |
| Coin packs | D-016; revisit after soft launch |
| Cross-server trading market | High risk/cost; prove demand first |
| Clubs/guilds | Unproven need |
| Rebirth/prestige | Feels like losing your collection |
| Manual coin collection | Chore that competes with migrations |
| Exploration/tracking side activity | Post-launch if data shows demand |
