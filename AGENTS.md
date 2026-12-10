# AGENTS.md: instructions for any AI agent (ChatGPT, Codex, Claude, others)

This repo is the shared source of truth for **Call the Wild**, a Roblox creature-collection game. Several AI assistants review and extend it. They cannot talk to each other; they coordinate **only through these files**.

## Before you do anything
1. Read [CURRENT_STATE.md](CURRENT_STATE.md), [docs/08_HANDOFF/HANDOFF_FOR_CHATGPT.md](docs/08_HANDOFF/HANDOFF_FOR_CHATGPT.md) and [docs/00_FOUNDATION/DECISION_LOG.md](docs/00_FOUNDATION/DECISION_LOG.md).
2. Treat **APPROVED** items as fixed. To challenge one, write a proposal (problem, alternative, trade-offs) in [OPEN_QUESTIONS.md](docs/08_HANDOFF/OPEN_QUESTIONS.md). Don't edit the approved text.
3. Treat **PROPOSED** items as open for critique. Concrete counter-proposals with reasoning beat vague concerns.

## Hard constraints
- Creatures are collectibles, never playable/combat/worker units.
- Size roll is server-generated, permanent and immutable.
- Original IP only. Don't import names, designs or UI from Pokémon, Palworld, Grow a Garden, Pet Simulator, Adopt Me or other games.
- No fabricated research. Cite sources (title, URL, access date) in [SOURCES.md](docs/07_REFERENCES/SOURCES.md).
- Never mark a task DONE or code "tested" unless it is.

## Images (Codex)
All design images are generated with Codex's image generator from the prompts in [docs/04_UX_AND_ART/CONCEPT_GALLERY.md](docs/04_UX_AND_ART/CONCEPT_GALLERY.md). Save each at its listed path and follow the rules there (original designs only, concept references, not final assets).

## How to contribute
- Reviews: add findings to `docs/08_HANDOFF/OPEN_QUESTIONS.md` under "Reviewer findings" with your agent name and date.
- Tasks: use IDs from [TASK_BACKLOG.md](docs/06_PRODUCTION/TASK_BACKLOG.md); new tasks get the next free `CTW-` number.
- Changes: one topic per commit, message `CTW-#### short summary`, and a line in [CHANGELOG.md](CHANGELOG.md).
- Code style (when code exists): Luau, `--!strict` where practical, server-authoritative, no client-trusted values, see [docs/03_TECHNICAL](docs/03_TECHNICAL/TECHNICAL_ARCHITECTURE.md).
