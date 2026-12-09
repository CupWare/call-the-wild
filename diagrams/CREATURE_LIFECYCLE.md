# Creature lifecycle

```mermaid
stateDiagram-v2
  [*] --> Rolled: herd created (server)<br/>size · coat · trait fixed forever
  Rolled --> Wild: walks the Ring Trail
  Wild --> Owned: claimed (Follower hold / Leader draw)
  Wild --> [*]: unclaimed, exits gate
  Owned --> Storage
  Storage --> Displayed: placed on a spot
  Displayed --> Storage: removed
  state Displayed {
    [*] --> Young
    Young --> Adult: grow time
    Adult --> Elder: grow time
  }
  Owned --> InTrade: offered
  InTrade --> Owned: cancelled
  InTrade --> OwnedByOther: committed (journaled)
  OwnedByOther --> Owned: (new owner's lifecycle)
  Storage --> Released: release for coins
  Released --> [*]: Field Journal keeps "owned"
```
Immutable for the whole lifecycle: species, sizeRoll, percentile, sizeClass, distVersion, coat, trait, born, origin, first owner, paidOrigin. See [CREATURE_SYSTEM](../docs/02_GAME_DESIGN/CREATURE_SYSTEM.md).
