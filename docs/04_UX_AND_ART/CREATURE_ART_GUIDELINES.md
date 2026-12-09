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

## Readability rules
- Must read at 0.5× and 3× size: avoid thin details that vanish when small or look empty when huge.
- Signature feature visible from the top-down 45° camera.
- Faces: big eyes, simple mouths; friendly, not creepy.
- Coats must read at 60 studs: Dusk = dark palette, Gilded = metallic, Aurora = animated gradient.

## Technical
- Fit one of the shared rigs ([ANIMATION_GUIDELINES](ANIMATION_GUIDELINES.md)); proportions changed via bone scale, not new rigs.
- ≤ 2,500 tris; one 512² atlas; coat regions on a dedicated UV island / mask channel so coats are material swaps.
- Elder cosmetic as a separate attachable mesh (≤ 300 tris).
