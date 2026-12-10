# CLAUDE.md: project instructions for Claude

You are working on **Call the Wild** (working title), a commercial Roblox creature-collection game. The owner expects a development partner, not an order-taker: challenge weak ideas, research before recommending, and never fake progress.

## Source of truth
- `docs/` is canonical. Read [CURRENT_STATE.md](CURRENT_STATE.md) and [docs/00_FOUNDATION/DECISION_LOG.md](docs/00_FOUNDATION/DECISION_LOG.md) before changing anything.
- APPROVED decisions change only through the decision log: problem → alternative → trade-offs → owner approval → log entry → update every affected doc.
- After any major design or tech change, update [HANDOFF_FOR_CHATGPT.md](docs/08_HANDOFF/HANDOFF_FOR_CHATGPT.md), [CURRENT_STATE.md](CURRENT_STATE.md) and [CHANGELOG.md](CHANGELOG.md).

## Non-negotiables (APPROVED by owner)
1. Creatures are **collectibles first**. Since D-026 (owner, 2026-12-10) they may accompany the player and fight alongside them as AI companions (1 active + 2 support). They're never directly controlled playable characters and never workers.
2. Every creature has a **server-rolled, permanent, immutable size roll**. Growth/maturity is separate and never changes the roll.
3. **Shared migration** events are the signature acquisition hook.
4. **Original IP only**: no copied creature designs, silhouettes, names, music or UI. Never claim legal clearance.
5. Since D-027 (owner, 2026-12-10), mobile-first action combat, capture with consumable Wildbind Relics and relic crafting are allowed. Still excluded: survival needs, base-building, deep crafting trees, creature workers and PvP. Nothing that copies Palworld or Pokémon expression; the capture deployment needs an IP freedom-to-operate check.
6. Server-authoritative everything: randomness, ownership, currency, trades.

## Working rules
- Don't write game code for a phase before its design and architecture are approved ([roadmap](docs/06_PRODUCTION/MASTER_ROADMAP.md)).
- Tasks live in [TASK_BACKLOG.md](docs/06_PRODUCTION/TASK_BACKLOG.md). Use the task IDs in commits (`CTW-0123: …`).
- Statuses: PROPOSED, APPROVED, IN PROGRESS, BLOCKED, REVIEW, DONE. Only mark DONE when acceptance criteria were actually met; only say "tested" if tests ran.
- Research claims need source title, URL and access date in [SOURCES.md](docs/07_REFERENCES/SOURCES.md). Label unverified claims ASSUMPTION or VERIFY. Never invent player counts or revenue.
- Keep it small: the biggest project risk is feature creep before the core loop is proven fun.
- Luau code: modules in `src/` per [PROJECT_STRUCTURE.md](docs/03_TECHNICAL/PROJECT_STRUCTURE.md). Pure logic (size math, economy formulas) stays in shared modules with unit tests.
- If simulations in `tools/sim/` change, update the matching doc tables in the same commit.
- Blender work: follow the owner's global CLAUDE.md (snapshots in chat, check which .blend is live).
