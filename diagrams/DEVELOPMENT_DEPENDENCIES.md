# Development dependencies

Critical path for Phases 2-4 (task IDs from [TASK_BACKLOG](../docs/06_PRODUCTION/TASK_BACKLOG.md)). Boxes in the same column can run in parallel.

```mermaid
flowchart LR
  T10[CTW-0010 Approve design] --> T20[CTW-0020 Rojo repo setup]
  T20 --> T21[CTW-0021 Net + RemoteGate]
  T20 --> T22[CTW-0022 DataService/ProfileStore]
  T20 --> T24[CTW-0024 SizeMath + tests]
  T20 --> T25[CTW-0025 Config modules]
  T22 --> T23[CTW-0023 Schema migrations]
  T24 --> T26[CTW-0026 CreatureService.generate]
  T25 --> T26
  T22 --> T26
  T26 --> T27[CTW-0027 Immutability test]
  T26 --> T30[CTW-0030 HerdPath]
  T30 --> T31[CTW-0031 Herd spawn/render]
  T31 --> T32[CTW-0032 Follower claim]
  T32 --> T33[CTW-0033 Calling Circle + Bond]
  T26 --> T34[CTW-0034 Plots + placement]
  T34 --> T35[CTW-0035 Income tick + offline]
  T35 --> T36[CTW-0036 Spots/habitat upgrades]
  T26 --> T37[CTW-0037 Inspection card]
  T32 & T33 & T35 & T37 --> T39[CTW-0039 Prototype playtest]
  T39 --> T50[CTW-0050 Trade sessions]
  T50 --> T51[CTW-0051 Trade journal commit]
  T51 --> T52[CTW-0052 Trade chaos test]
  T39 --> T44[CTW-0044 Remaining 9 species]
  T39 --> T45[CTW-0045 Map art pass]
  T52 & T44 & T45 --> T59[CTW-0059 MVP sign-off]
```
Art track (CTW-0016, 0040-0045) runs in parallel with code from Phase 2 onward.
