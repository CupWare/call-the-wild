# CALL THE WILD (working title)

An original Roblox creature-collection game. Players explore, meet wild creatures with their own temperaments, fight alongside AI companions, and capture creatures with crafted **Wildbind Relics**. Every creature is a **collectible** with a **permanent, server-rolled size**, a coat, visual and hidden traits, and a provenance record. **Shared migrations** cross every server. Players show creatures off in their **sanctuary**, earn passive income and **trade**.

> Status: **Phase 1: V4 design proposed; design documentation finished (V4.2.2).** No game code yet. Everything marked PROPOSED needs owner approval. See [CURRENT_STATE.md](CURRENT_STATE.md).
>
> **Approved:** the broad direction, creature collection + action adventure + combat + capture + sanctuary economy + trading (D-026, D-027, 2026-12-10), plus D-002…D-004.
> **Proposed:** all details, including probabilities, trait effects, size formula, capture deployment and budgets (latest corrections: [V4.2.2 review](docs/10_GAMEPLAY_V4/FINAL_TECHNICAL_REVIEW_V4_2_2.md)). The prototype budget is **not** approved; no spending is authorised.
> **Next milestone:** the first playable Roblox build, [V4 first playable tasks CTW-0082…0101](docs/06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype), after the owner answers V4-01 and V4-02.
> Start at the [V4 master design](docs/10_GAMEPLAY_V4/MASTER_GAME_DESIGN_V4.md) and the [owner decisions](docs/10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md). Earlier reviews (v2…V3.2.2) are in `docs/08_HANDOFF/` as history. See the [status key](docs/08_HANDOFF/HANDOFF_FOR_CHATGPT.md#0-what-is-approved-and-what-is-not-read-first).

## Start here
| If you want to… | Read |
|---|---|
| Understand the game in 5 minutes | [Project brief](docs/00_FOUNDATION/PROJECT_BRIEF.md) → [Game vision](docs/00_FOUNDATION/GAME_VISION.md) |
| See what's decided vs proposed | [Decision log](docs/00_FOUNDATION/DECISION_LOG.md) |
| Know what to do next | [Next actions](docs/08_HANDOFF/NEXT_ACTIONS.md) |
| Review as ChatGPT / an outside reviewer | [Handoff for ChatGPT](docs/08_HANDOFF/HANDOFF_FOR_CHATGPT.md) |
| Work in this repo as an AI agent | [CLAUDE.md](CLAUDE.md) and [AGENTS.md](AGENTS.md) |

## Documentation map
**00 Foundation**: [Project brief](docs/00_FOUNDATION/PROJECT_BRIEF.md) · [Game vision](docs/00_FOUNDATION/GAME_VISION.md) · [Pillars](docs/00_FOUNDATION/GAME_PILLARS.md) · [Glossary](docs/00_FOUNDATION/GLOSSARY.md) · [Assumptions](docs/00_FOUNDATION/ASSUMPTIONS.md) · [Decision log](docs/00_FOUNDATION/DECISION_LOG.md)

**01 Research**: [Market research](docs/01_RESEARCH/MARKET_RESEARCH.md) · [Competitor analysis](docs/01_RESEARCH/COMPETITOR_ANALYSIS.md) · [Target audience](docs/01_RESEARCH/TARGET_AUDIENCE.md) · [Player psychology](docs/01_RESEARCH/PLAYER_PSYCHOLOGY.md) · [IP risk register](docs/01_RESEARCH/IP_RISK_REGISTER.md)

**02 Game design**: [GDD (master)](docs/02_GAME_DESIGN/GAME_DESIGN_DOCUMENT.md) · [Core loop](docs/02_GAME_DESIGN/CORE_GAMEPLAY_LOOP.md) · [Creatures](docs/02_GAME_DESIGN/CREATURE_SYSTEM.md) · [Size randomization](docs/02_GAME_DESIGN/SIZE_RANDOMIZATION.md) · [Perks & mutations](docs/02_GAME_DESIGN/PERKS_AND_MUTATIONS.md) · [Migration events](docs/02_GAME_DESIGN/MIGRATION_EVENTS.md) · [Sanctuary](docs/02_GAME_DESIGN/SANCTUARY_SYSTEM.md) · [Progression](docs/02_GAME_DESIGN/PROGRESSION_SYSTEM.md) · [Economy](docs/02_GAME_DESIGN/ECONOMY.md) · [Trading](docs/02_GAME_DESIGN/TRADING_SYSTEM.md) · [Social](docs/02_GAME_DESIGN/SOCIAL_SYSTEMS.md) · [Map & world](docs/02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md)

**03 Technical**: [Architecture](docs/03_TECHNICAL/TECHNICAL_ARCHITECTURE.md) · [Project structure](docs/03_TECHNICAL/PROJECT_STRUCTURE.md) · [Data model](docs/03_TECHNICAL/DATA_MODEL.md) · [Server/client](docs/03_TECHNICAL/SERVER_CLIENT_ARCHITECTURE.md) · [Security & anti-exploit](docs/03_TECHNICAL/SECURITY_AND_ANTI_EXPLOIT.md) · [Performance](docs/03_TECHNICAL/PERFORMANCE.md) · [Testing strategy](docs/03_TECHNICAL/TESTING_STRATEGY.md)

**04 UX & art**: [🖼 Concept gallery (Codex images)](docs/04_UX_AND_ART/CONCEPT_GALLERY.md) · [UI/UX](docs/04_UX_AND_ART/UI_UX_DESIGN.md) · [Visual identity](docs/04_UX_AND_ART/VISUAL_IDENTITY.md) · [Creature art](docs/04_UX_AND_ART/CREATURE_ART_GUIDELINES.md) · [Animation](docs/04_UX_AND_ART/ANIMATION_GUIDELINES.md) · [Asset pipeline](docs/04_UX_AND_ART/ASSET_PIPELINE.md)

**05 Business**: [Monetization](docs/05_BUSINESS/MONETIZATION.md) · [Revenue model](docs/05_BUSINESS/REVENUE_MODEL.md) · [Retention](docs/05_BUSINESS/RETENTION_STRATEGY.md) · [Analytics](docs/05_BUSINESS/ANALYTICS.md) · [Live ops](docs/05_BUSINESS/LIVE_OPERATIONS.md)

**06 Production**: [Master roadmap](docs/06_PRODUCTION/MASTER_ROADMAP.md) · [Milestones](docs/06_PRODUCTION/MILESTONES.md) · [Task backlog](docs/06_PRODUCTION/TASK_BACKLOG.md) · [Dev workflow](docs/06_PRODUCTION/DEVELOPMENT_WORKFLOW.md) · [Test plan](docs/06_PRODUCTION/TEST_PLAN.md) · [Launch checklist](docs/06_PRODUCTION/LAUNCH_CHECKLIST.md)

**07 References**: [Sources](docs/07_REFERENCES/SOURCES.md) · [Competitor refs](docs/07_REFERENCES/COMPETITOR_REFERENCES.md) · [Technical refs](docs/07_REFERENCES/TECHNICAL_REFERENCES.md) · [Design refs](docs/07_REFERENCES/DESIGN_REFERENCES.md)

**08 Handoff**: [Handoff for ChatGPT](docs/08_HANDOFF/HANDOFF_FOR_CHATGPT.md) · [Open questions](docs/08_HANDOFF/OPEN_QUESTIONS.md) · [Next actions](docs/08_HANDOFF/NEXT_ACTIONS.md)

**Diagrams**: [Gameplay flow](diagrams/GAMEPLAY_FLOW.md) · [System architecture](diagrams/SYSTEM_ARCHITECTURE.md) · [Creature lifecycle](diagrams/CREATURE_LIFECYCLE.md) · [Migration flow](diagrams/MIGRATION_FLOW.md) · [Economy flow](diagrams/ECONOMY_FLOW.md) · [Dev dependencies](diagrams/DEVELOPMENT_DEPENDENCIES.md) · [Top-down map (SVG)](diagrams/MAP_TOPDOWN.svg)

**Tools**: current V4 sims: [trait validation](tools/sim/v4_2/trait_validation.py) ([output](tools/sim/v4_2/trait_validation_output.txt)) · [economy check](tools/sim/v4_2/economy_v4_2_1.py) ([output](tools/sim/v4_2/economy_v4_2_1_output.txt)). History: [Size simulation](tools/sim/size_sim.py) ([output](tools/sim/size_sim_output.txt)) · [Economy simulation v1](tools/sim/economy_sim.py) · [Revenue model](tools/sim/revenue_model.py)

## Repo conventions
- Docs are the source of truth. If code and docs disagree, raise it; don't silently "fix" either.
- Labels: **APPROVED** (owner decided) · **PROPOSED** (needs approval) · **ASSUMPTION** (unverified) · **VERIFY** (check source before relying on it).
- Every change to an approved decision goes through the [decision log](docs/00_FOUNDATION/DECISION_LOG.md).
