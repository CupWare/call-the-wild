# Migration flow

```mermaid
sequenceDiagram
  participant S as MigrationService (server)
  participant C as CreatureService
  participant A as All clients
  participant P as Player
  S->>S: t-60 roll habitat (shuffle bag), leader tier (pop-scaled), follower count
  S->>C: generate followers + leader (size/coat/trait)
  S-->>A: Watchtower preview (leader silhouette)
  S-->>A: t-30 HerdSpawned {herdId, seed, startTime, members}
  A->>A: render herd from HerdPath(seed, t)
  P->>S: CallStart(memberId)
  S->>S: validate distance (HerdPath at server time), not claimed, 1 per herd
  S->>S: time the 3 s hold
  S-->>A: HerdUpdate member claimed by P
  S->>S: add creature to P's profile
  Note over S,A: t≈90 Leader reaches Crossing Stone
  P->>S: CircleHold(true)
  S->>S: sample circle membership 4 Hz; entrants = held ≥ 5 s
  S->>S: weighted draw by Bond
  S-->>A: Banner(winner, creature)
  S->>S: winner Bond=1, losers Bond+0.25 (cap 3)
```
Rules: [MIGRATION_EVENTS](../docs/02_GAME_DESIGN/MIGRATION_EVENTS.md).
