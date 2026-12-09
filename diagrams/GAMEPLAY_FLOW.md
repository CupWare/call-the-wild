# Gameplay flow

```mermaid
flowchart TD
  J[Join server] --> W{Returning?}
  W -- yes --> WB[Welcome back:<br/>offline coins, new Elders]
  W -- no --> T[Tutorial: scripted herd in 20 s]
  WB --> H
  T --> H[HUD: herd timer · Grand counter]
  H --> HS[Herd sighted -30 s]
  HS --> F[Run to trail · inspect · hold CALL on 1 Follower]
  F --> L[Leader → Calling Circle]
  L --> D{Draw}
  D -- win --> WIN[Banner · parade to plot]
  D -- lose --> B[Bond +0.25]
  WIN --> P[Place creatures · upgrade]
  B --> P
  P --> X{Between migrations}
  X --> TR[Trade at Trading Post]
  X --> V[Visit/Admire sanctuaries]
  X --> FJ[Field Journal · daily tasks]
  X --> REC[Records Board]
  TR --> H
  V --> H
  FJ --> H
  REC --> H
```
See [CORE_GAMEPLAY_LOOP](../docs/02_GAME_DESIGN/CORE_GAMEPLAY_LOOP.md).
