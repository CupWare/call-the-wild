# Creature art guidelines

Status: **PROPOSED**.

## Design recipe (originality by construction)
Every species = **one real-animal base** + **one plant/landscape motif** from its habitat + **one signature feature** + habitat palette.
Example: Dandelynx = lynx base + dandelion motif + seed-puff mane that sheds when it walks.

## Originality checklist (required before modeling; record answers in the species' design file)
- [ ] Silhouette test: black-fill silhouette does **not** resemble any known franchise creature (compare against Pokémon, Palworld, Digimon, Grow a Garden, Adopt Me, Pet Simulator, and Creatures of Sonaria references; note the closest match and why it differs).
- [ ] Name search: no exact or near match in those franchises; trademark search queued (IP-03).
- [ ] No franchise tropes: no capture balls, type icons, evolution glows, elemental-type charts.
- [ ] Inspired by real animals/plants, not by another game's creature.
- [ ] Design sketches and dates saved in `assets/concepts/<species>/` (evidence of independent creation).

## Reference sheet format
Every species gets a model reference sheet that the traced-pets modeling kit can read (Leo's kit, `~/.claude/skills/leos-traced-pets`; vault notes "Concept Sheets" and "Low-Poly Creature From a Flat Reference Sheet"). Its tools cut the views out by colour, so the format matters:
- One row per creature, left to right: orthographic **FRONT**, orthographic **SIDE facing left**, orthographic **BACK**, then a **3/4** view and a **face close-up**. Front, side and back stay in the left ~78% of the width.
- Same scale in every view, standing on one thin dark ground line; plain white background.
- Flat colour areas with a dark outline; no gradients, drop shadows, text or swatches.
- The kit reads **two creatures per sheet** (rows 0 and 1, split by a white band). Our gallery keeps one creature per image (ART-02..13); stack two into one sheet when modeling starts. Record each species' height in metres/studs in its design file, not on the sheet.
- We use the kit's sheet format and tracing method, not its pet style rules (fierce look, glow-slit eyes): ours stay gentle with simple friendly eyes.

## Readability rules
- Must read at 0.5× and 3× size: avoid thin details that vanish when small or look empty when huge. Low poly helps: big facets read at any size.
- Signature feature visible from the top-down 45° camera.
- Faces: big eyes, simple mouths; friendly, not creepy.
- Coats must read at 60 studs: Dusk = dark palette, Gilded = metallic, Aurora = animated gradient.

## Technical
- Fit one of the shared rigs ([ANIMATION_GUIDELINES](ANIMATION_GUIDELINES.md)); proportions changed via bone scale, not new rigs.
- Low poly, flat-shaded (D-025): ≤ 1,500 tris; colors from one shared palette texture (UVs snapped to color swatches), so a **coat is just a palette swap**. Gilded/Aurora add a SurfaceAppearance or VFX on top.
- Elder cosmetic as a separate attachable mesh (≤ 300 tris).
