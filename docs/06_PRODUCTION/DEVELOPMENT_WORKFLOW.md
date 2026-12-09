# Development workflow

Status: **PROPOSED** (depends on Q-05: Rojo vs Studio-only).

## Branches and commits
- `main` is always playable (once code exists). Work on `feature/CTW-####-short-name`.
- Commit messages: `CTW-#### summary`. One task per PR where possible.
- PR checklist: acceptance criteria met · tests run (named) · docs updated · CHANGELOG line · no secrets.

## Places
| Place | Purpose |
|---|---|
| `CTW-Dev` | Daily development, Team Create for art |
| `CTW-Test` | Integration and playtests; published privately |
| `CTW-Live` | Public game; only receives tagged releases |
DataStores are per experience, so Dev/Test never touch live player data.

## Release process
1. Tag `vX.Y.Z` on main.
2. Publish to `CTW-Test`, run the smoke test from [TEST_PLAN](TEST_PLAN.md).
3. Publish to `CTW-Live`; update CHANGELOG and CURRENT_STATE.
4. Monitor dashboards for 24 h.

## Working with AI assistants
- Claude and ChatGPT read the same docs. Major changes → update [HANDOFF_FOR_CHATGPT](../08_HANDOFF/HANDOFF_FOR_CHATGPT.md).
- Feedback from one AI is evaluated, not auto-applied: proposal → owner approval → decision log.
- AI-written code follows the same PR checklist; "tested" means the named test was run.
