# Testing strategy

Status: **PROPOSED**.

| Level | Tool | What | When |
|---|---|---|---|
| Design simulation | Python (`tools/sim`) | Size distribution, economy pacing, revenue math | When odds/costs change |
| Unit | Lune + small assert helper | `Shared/Lib`: SizeMath (class frequencies over 1M rolls within 5σ, percentile monotonic), Income, Rarity, HerdPath (positions continuous, loop closes) | Every commit (CI) |
| Static | Selene, StyLua, immutability grep test | Lint, format, no writes to immutable fields | Every commit (CI) |
| Integration (Studio) | Play-solo + multi-client local server (Test → Clients and Servers, 4 players) | Claims, Circle draw, placement, trade flows | Each feature PR |
| Data safety | Scripted chaos: kill server mid-trade (`game:Shutdown()` between journal and save), rejoin, verify no dupe/loss | Trade + purchase protocols | Before alpha and after any change to them |
| Exploit | Exploit checklist run by a tester using Studio command bar to fire remotes with bad payloads | RemoteGate rejects; no state change | Before alpha, before launch |
| Performance | MicroProfiler, Developer Console memory, real phones | Budgets in [PERFORMANCE](PERFORMANCE.md) | Alpha, beta |
| Playtest | 6-8 real players, scripted survey | Fun, clarity, fairness | End of Phase 3, 4, 5 |

**Rule:** a task is only "tested" if the named test was actually run and the result recorded in the PR or task notes.
