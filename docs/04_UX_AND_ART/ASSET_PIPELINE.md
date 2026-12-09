# Asset pipeline

Status: **PROPOSED**. Goal: hundreds of species eventually, at small-team cost.

## Cost model per new species (estimates, validate on first 3 species: CTW-0040)
| Step | New species on an existing rig | Notes |
|---|---|---|
| Concept + originality check | 0.5 day | Recipe from art guidelines |
| Model (sculpt-light, stylized) | 1 day | Reuse base body topology from rig template |
| UV + texture atlas | 0.5 day | Coat mask channel |
| Rig fit (skin to shared rig, bone presets) | 0.25 day | |
| Elder cosmetic | 0.25 day | |
| Export + import + catalog row | 0.25 day | Scripted |
| **Total** | **~2.75 artist-days** | Legendary with custom clip: ~5 days |
Coats, sizes and traits cost **zero** extra per species (material/scale/data driven).

## Pipeline
```mermaid
flowchart LR
  C[Concept + originality checklist] --> M[Blender model on rig template]
  M --> U[UV atlas + coat mask]
  U --> R[Skin to shared rig]
  R --> E[Export FBX/GLB]
  E --> I[Studio import → ServerStorage/Creatures/<Name>]
  I --> D[Catalog row in Species.luau]
  D --> T[Test place: all sizes 0.25-4×, all coats, all stages]
```

## Naming conventions
- Species id: lowercase single word `clovertail`.
- Model: `Creatures/Clovertail` with children `Body` (MeshPart), `Elder` (attachment mesh), `AnimationController`.
- Textures: `T_Clovertail_Atlas`, coat materials `M_Coat_Dusk`, `M_Coat_Gilded`, `M_Coat_Aurora` (shared by all species).
- Source files: `assets/creatures/clovertail/clovertail.blend`, concepts in `assets/concepts/clovertail/`.

## Catalog management
`Shared/Config/Species.luau` is the catalog. A validation script (CTW-0041) checks each row: model exists, rig valid, tier valid, habitat valid, unique id. Disabled species stay in the catalog forever (owned creatures reference them).

## Coat implementation
Coat mask channel in the atlas selects regions; coats swap `MaterialVariant`/`SurfaceAppearance` color on those regions. Aurora = animated texture offset on a shared gradient texture. So one coat material set serves every species.

## Tools
Blender (owner has Blender 5.2; see the owner's global CLAUDE.md for snapshot workflow), Roblox Studio importer. Optional: Roblox's Blender add-on route.
