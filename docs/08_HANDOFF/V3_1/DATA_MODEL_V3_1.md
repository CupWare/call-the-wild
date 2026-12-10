# Data model V3.1 (proposed additions) and numbers audit

**Status: PROPOSED.** The data model in [DATA_MODEL](../../03_TECHNICAL/DATA_MODEL.md) is **not replaced**. This file lists the fields Scope B would add, and reconciles numbers that disagree across the repo. Nothing changes in `DATA_MODEL.md` until the owner approves F-01 and the related decisions.

## 1. Proposed additions (Luau types, short keys as in the approved model)
```lua
-- Creature: new fields (all existing IMMUTABLE fields unchanged)
export type Creature = {
  -- ... approved fields sp, sz, pc, sc, dv, co, tr, bt, og, fo, po, gs, nn, lk ...
  z: number,          -- raw normal draw, 4 decimals  IMMUTABLE (lets future sigma or class audits recompute exactly)
  kn: number,         -- Kinship points               mutable, cosmetic only, travels with the creature in trades
  ms: { string }?,    -- notable moments ids (e.g. "legend_elderstone") mutable, append-only, max 8
}
-- og (origin) enum, extended: "follower" | "leader" | "grand" | "straggler" | "track" | "stray" | "welcome" | "admin"
--   "stampede" stays readable for old saves; nothing new writes it.

-- Profile: new fields
export type Profile = {
  -- ... approved fields ...
  team: { string },            -- up to 3 creature uids; team[1] = visible lead. Team members stay in sanctuary.placed (rule R1)
  tracking: { charges: number, nextAt: number, freeDay: number,
              trail: { den: string, step: number, started: number, roll: Creature }? },  -- den roll stored at trail start
  nodes: { [string]: number }, -- skill-node id -> last UTC day used (once per player per node per day)
  zones: number,               -- extra sanctuary zones bought (0..5), each +4 spots
  mastery: { [string]: number }?, -- species id -> Journal Mastery rank (only if F-08 option a is approved)
}
```

**Species data** (static config, not saved per player):

| Field | Meaning |
|---|---|
| `rig` | Quad-S / Quad-L / Bird |
| `verb` | Sniff / Dig / Shove / Glow |
| `signature` | Ability id |
| `knack` | Cosmetic behaviour id |

**Skill-node config** (static): id, biome, kind (skill / gate / legend / den / trailhead / trial), verb, size rule (`maxClass` or `minClass`), x, y.
- Generated from [map_v3_1.py](../../../tools/map/map_v3_1.py) so the map and config share one source.

**Rules the server enforces:**
- `z`, `sz`, `pc`, `sc` and the rest of the immutable fields are written only by `CreatureService.generate` (the existing grep test).
- The Tracking den roll is created server-side at trail start and saved, so rejoining can't reroll it.
- A size gate checks `sc` of a team member, or an Assist from a party member, on the server.

**Definitions:**
| Term | Meaning |
|---|---|
| **Active companion** | `team[1]` |
| **Pack** | `team[2..3]` |
| **Kinship** | Cosmetic counter per creature |
| **Field skill** | The species `verb` |
| **Species ability** | `signature` |
| **Zone** | +4 display spots |
| **Skill-node progression** | Per-node daily use plus Journal stamps. No levels |

## 2. Numbers audit: values that disagree across the repo
| Item | Approved / current docs | V2-V3 proposals | V3.1 proposal | Status |
|---|---|---|---|---|
| Display spots | 6..30, +6 pass ([DATA_MODEL](../../03_TECHNICAL/DATA_MODEL.md)) | V3: 24 + 4 × 5 zones = 44 | 44 (+6 pass = 50 if the pass stays) | **Conflict** until F-05 is decided |
| Spot cost | 2,000 × 1.75^(n−7) ([SANCTUARY_SYSTEM](../../02_GAME_DESIGN/SANCTUARY_SYSTEM.md)) | V3: 750 × (n−6)³ | Same as V3 | Proposal |
| Displayed creatures per server (8 plots) | 240 (30 × 8), [MAP_AND_WORLD_DESIGN §8](../../02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md); 288 with pass | — | **352** (44 × 8), **400** with pass | **Performance budget must be re-checked** (CTW perf test) |
| Storage | 150 free + Big Barn pass +350; **full storage blocks claiming** with a prompt | — | Unchanged | The economy sim auto-releases the lowest earner on overflow. Supply is the same, but the UX differs. The doc recommends an opt-in auto-release filter |
| Coat income | Standard 1 / Dusk 2 / Gilded 5 / Aurora 15 ([PERKS_AND_MUTATIONS](../../02_GAME_DESIGN/PERKS_AND_MUTATIONS.md)) | V2: 1 / 1.3 / 1.6 / 2 | V2 values used in sims | **Conflict** until F-09 is decided |
| Followers per herd | 10 + 1 Leader | Same | Same; Leader replaces the winner's Follower reward | Clarified |
| Visibility vs eligibility window | — | 208 s / 178 s mixed | 5 separate windows ([size audit §3](SIZE_AND_SUPPLY_AUDIT.md#3-migration-windows-one-herd-t--herd-release)) | Fixed |
| Origin enum | follower, leader, grand, stampede, admin | — | + straggler, track, stray, welcome | Proposal |
| Size σ | 0.20 (v2 proposal) | Same | Same | Proposal |
| 0.41× class | "Pocket" in V3 companion doc | — | **Microscopic** | Fixed (V3 doc annotated) |
| Species tiers in the V3 companion doc | Bumbleboar U, Reedwhistle C, Pinecub C ([CREATURE_SYSTEM](../../02_GAME_DESIGN/CREATURE_SYSTEM.md)) | V3 had them wrong | Correct | Fixed |
| Gated skill nodes | — | Prototype 4 of 8 (50%) | Final 9 of 45 (20%); prototype 50% as a stress test | Clarified |
| Creatures per DAU per day | — | V3: 17.7 | **15.3** | Fixed |
| Vault | — | V3: 12 h then 24 h | 24 h | Proposal |
| Offline | 30% for 8 h; Long Rest pass 50% for 16 h ([ECONOMY](../../02_GAME_DESIGN/ECONOMY.md), [SANCTUARY_SYSTEM](../../02_GAME_DESIGN/SANCTUARY_SYSTEM.md)) | V3: 30% for 12 h for everyone, remove Long Rest (OD3-09) | Same as V3; sims use 12 h | **Conflict** until F-06 is decided |
