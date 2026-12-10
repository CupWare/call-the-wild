# Concept gallery and image prompts (CTW-0081)

Every design image for the game, generated with **Codex's image generator**. Each entry shows the image (once it exists) and the exact prompt that makes it.

## How to generate (for Codex)
1. For every entry below, generate one image from **Style prefix + Prompt**. For every entry outside section E (UI), end the prompt with: *No text, letters, titles, labels or writing anywhere in the image.* When a prompt says "see ART-xx", attach that image as the design reference.
2. Save it as PNG at the entry's **Path**, at the entry's **Size**.
3. Don't change prompts silently. If a result breaks a rule below, regenerate. If a prompt needs changing, edit it here and say why in [CHANGELOG](../../CHANGELOG.md).
4. Commit with `CTW-0081: generate concept images`.

Images are **concept references only** (IP-12 in the [IP register](../01_RESEARCH/IP_RISK_REGISTER.md)): final in-game assets are modeled by our artist from them.

## Rules for every image
- Original designs only. Never imitate Pokémon, Palworld, Digimon, Grow a Garden, Adopt Me, Pet Simulator or any other franchise. No capture balls, no type icons, no battle poses, no weapons.
- Style is **low poly, flat-shaded, blocky world** ([D-025](../00_FOUNDATION/DECISION_LOG.md), [visual identity](VISUAL_IDENTITY.md)). Never name another game in a prompt.
- Creatures are calm collectible animals: gentle, curious, cute but not babyish.
- No text in images unless the entry says UI or text. No logos, no watermarks.
- Real animal + plant/landscape motif + one signature feature ([art guidelines](CREATURE_ART_GUIDELINES.md)).

**Style prefix** (put before every prompt):
> Low-poly 3D game concept art for a Roblox game, ages 9+: flat-shaded faceted geometry with clearly visible polygon facets, no smooth shading, no fur strands or painted texture detail, simple flat colors from a limited palette. The world is blocky and chunky: stepped cliffs and terraces, angular boulders, faceted hills, geometric low-poly trees. Warm golden-hour light with light atmospheric fog for depth. Clean, readable silhouettes. Original design.

---

## A. Style frame

### ART-01 Style frame: a sanctuary at golden hour
**Path:** `assets/concepts/ART-01_style_frame.png` · **Size:** 1536×1024
![ART-01](../../assets/concepts/ART-01_style_frame.png)
> Wide view of a player's creature sanctuary: a fenced grassy plot with three habitat zones (sunny meadow with flowers, small pond with reeds and lily pads, cluster of pine trees on rocks). Several small original creatures idle on display pedestals; one is noticeably giant, twice the size of its neighbors. A worn dirt trail curves past the sanctuary gate. Warm cream and butter-yellow meadow, teal wetland, deep pine greens. Calm, inviting, high readability.

## B. Creatures (one concept sheet each)
Format: traced-pets kit, see [CREATURE_ART_GUIDELINES](CREATURE_ART_GUIDELINES.md#reference-sheet-format). Each sheet is a **model reference sheet**: one row of views, left to right: orthographic FRONT view, orthographic SIDE view facing left, orthographic BACK view, then a three-quarter view and a close-up of the face, all the same creature at the same scale, standing on one thin dark ground line, on a pure white background with even flat lighting and no fog. Front, side and back fill the left three quarters of the width. Clean flat colour areas with a dark outline, low-poly faceted forms (fur, feathers, moss and leaves built from angular facets), no shading gradients, no drop shadows, no text, no colour swatches. Size 1536×1024.

### ART-02 Clovertail (Common, Meadow)
**Path:** `assets/concepts/creatures/ART-02_clovertail.png`
![ART-02](../../assets/concepts/creatures/ART-02_clovertail.png)
> Model reference sheet of "Clovertail": a round, rabbit-like grazing creature with ears shaped like large four-part clover leaves, soft cream and clover-green fur, a fluffy tail, small friendly face. Palette butter yellow, clover green, poppy-red accent.

### ART-03 Bumbleboar (Uncommon, Meadow)
**Path:** `assets/concepts/creatures/ART-03_bumbleboar.png`
![ART-03](../../assets/concepts/creatures/ART-03_bumbleboar.png)
> Model reference sheet of "Bumbleboar": a fuzzy piglet-like creature with soft amber and cocoa stripes across its back, a round snout, and two tiny translucent wings on its shoulders that are too small to fly. Meadow palette.

### ART-04 Dandelynx (Rare, Meadow)
**Path:** `assets/concepts/creatures/ART-04_dandelynx.png`
![ART-04](../../assets/concepts/creatures/ART-04_dandelynx.png)
> Model reference sheet of "Dandelynx": an elegant lynx-like cat whose mane is a white dandelion seed-puff; a few seeds drift off it. Tufted ears, golden-tan coat, calm proud expression. Meadow palette.

### ART-05 Sunstag (Epic, Meadow)
**Path:** `assets/concepts/creatures/ART-05_sunstag.png`
![ART-05](../../assets/concepts/creatures/ART-05_sunstag.png)
> Model reference sheet of "Sunstag": a graceful deer whose antlers branch into blooming sunflower discs, warm honey-gold coat with soft cream spots. Majestic but gentle. Meadow palette.

### ART-06 Reedwhistle (Common, Wetland)
**Path:** `assets/concepts/creatures/ART-06_reedwhistle.png`
![ART-06](../../assets/concepts/creatures/ART-06_reedwhistle.png)
> Model reference sheet of "Reedwhistle": a small long-legged wading bird with a crest made of thin reed stalks, teal and soft grey feathers, curious tilted head. Wetland palette: teal, reed green, lily pink.

### ART-07 Lilypaw (Uncommon, Wetland)
**Path:** `assets/concepts/creatures/ART-07_lilypaw.png`
![ART-07](../../assets/concepts/creatures/ART-07_lilypaw.png)
> Model reference sheet of "Lilypaw": a playful otter-like creature whose flat tail is a round lily pad with a small pink flower at its tip; sleek brown-teal fur. Wetland palette.

### ART-08 Mossmoose (Rare, Wetland)
**Path:** `assets/concepts/creatures/ART-08_mossmoose.png`
![ART-08](../../assets/concepts/creatures/ART-08_mossmoose.png)
> Model reference sheet of "Mossmoose": a large, gentle moose-like creature with broad antlers carpeted in soft green moss and a dripping fern beard; dark brown coat. Wetland palette.

### ART-09 Tidewing (Epic, Wetland)
**Path:** `assets/concepts/creatures/ART-09_tidewing.png`
![ART-09](../../assets/concepts/creatures/ART-09_tidewing.png)
> Model reference sheet of "Tidewing": a tall, elegant crane-like bird whose wing tips trail ribbons of flowing clear water; white and pale-teal plumage. Wetland palette.

### ART-10 Pinecub (Common, Pine Ridge)
**Path:** `assets/concepts/creatures/ART-10_pinecub.png`
![ART-10](../../assets/concepts/creatures/ART-10_pinecub.png)
> Model reference sheet of "Pinecub": a chubby bear cub with overlapping pinecone scales along its back, warm brown fur, round ears, sleepy smile. Pine Ridge palette: deep pine green, granite grey, moss.

### ART-11 Barkbeak (Uncommon, Pine Ridge)
**Path:** `assets/concepts/creatures/ART-11_barkbeak.png`
![ART-11](../../assets/concepts/creatures/ART-11_barkbeak.png)
> Model reference sheet of "Barkbeak": a round owl-woodpecker hybrid bird with feathers patterned like tree bark, a sturdy straight beak, big amber eyes. Pine Ridge palette.

### ART-12 Ridgehorn (Rare, Pine Ridge)
**Path:** `assets/concepts/creatures/ART-12_ridgehorn.png`
![ART-12](../../assets/concepts/creatures/ART-12_ridgehorn.png)
> Model reference sheet of "Ridgehorn": a sturdy mountain goat with spiral horns made of layered grey stone with small lichen patches, shaggy white-grey coat. Pine Ridge palette.

### ART-13 Grovehorn (Legendary, Pine Ridge)
**Path:** `assets/concepts/creatures/ART-13_grovehorn.png`
![ART-13](../../assets/concepts/creatures/ART-13_grovehorn.png)
> Model reference sheet of "Grovehorn": a great, ancient elk whose antlers are a small living tree with leafy branches and a softly glowing hollow in the trunk where the antlers meet; deep brown coat with moss-green mane. Awe-inspiring but kind. Pine Ridge palette.

## C. Rarity showcases

### ART-14 Size lineup (the signature mechanic)
**Path:** `assets/concepts/ART-14_size_lineup.png` · **Size:** 1536×1024
![ART-14](../../assets/concepts/ART-14_size_lineup.png)
> Four Clovertails (round rabbit-like creature with clover-leaf ears, see ART-02) standing side by side on grass at exactly 0.5×, 1×, 2× and 3× scale, same pose, same lighting, plain soft background. The 3× one towers over the others and looks majestic; the 0.5× one is adorable. Clean comparison image.

### ART-15 Coats
**Path:** `assets/concepts/ART-15_coats.png` · **Size:** 1536×1024
![ART-15](../../assets/concepts/ART-15_coats.png)
> Four identical Mossmoose (moose with moss-covered antlers, see ART-08) side by side in the same pose, each with a different coat: (1) natural brown, (2) "Dusk": deep twilight purples and navy, (3) "Gilded": warm metallic gold fur with a subtle sparkle, (4) "Aurora": shifting green-to-violet gradient with a soft glow. Plain soft background.

### ART-16 Growth stages
**Path:** `assets/concepts/ART-16_growth_stages.png` · **Size:** 1536×1024
![ART-16](../../assets/concepts/ART-16_growth_stages.png)
> Grovehorn (see ART-13) at three life stages side by side: Young (small, fawn-like, tiny sapling antlers), Adult (full size, leafy tree antlers), Elder (same size as adult, antlers in full blossom with pale pink flowers, slightly silvered muzzle). Plain soft background.

## D. World

### ART-17 Illustrated top-down map
**Path:** `assets/concepts/ART-17_map_topdown.png` · **Size:** 1536×1536
![ART-17](../../assets/concepts/ART-17_map_topdown.png)

> V3.1 note (PROPOSED, not approved): a companion and exploration overlay with placed skill nodes, gates, dens and Wild Trial sites is in [MAP_REVISION](../08_HANDOFF/V3_1/MAP_REVISION.md). ART-17 stays the reference for the core map; regenerate only after the owner approves the revision.
> Top-down view of a low-poly game map with blocky, stepped terrain, following this exact layout: a round central plaza hub with a standing stone in the middle; a circular dirt trail ring around the hub; eight square fenced sanctuary plots evenly spaced on an outer ring with gates facing the trail; four straight paths from the hub north, east, south and west to gates at the edge; outer biome wedges: sunny flower meadow (north), teal wetland with a waterfall (east), pine forest with a big rock (south), sandy desert behind a closed gate (west, slightly faded). Clean and readable. Layout reference: `diagrams/MAP_TOPDOWN.svg`.

### ART-18 The Crossroads hub and Calling Circle
**Path:** `assets/concepts/ART-18_hub_calling_circle.png` · **Size:** 1536×1024
![ART-18](../../assets/concepts/ART-18_hub_calling_circle.png)
> A friendly village-style plaza with a carved standing stone in the center and a glowing golden circle on the ground around it. A rare glowing elk-like Leader creature stands at the stone while a small crowd of blocky Roblox-style avatars gathers in the circle, arms raised as if calling it. Around the plaza: a wooden trading post, a ranger station, a tall wooden watchtower, a records board. Golden hour.

### ART-19 Migration moment
**Path:** `assets/concepts/ART-19_migration.png` · **Size:** 1536×1024
![ART-19](../../assets/concepts/ART-19_migration.png)
> A herd of about eight original creatures (mix of the rabbit-like Clovertail, otter-like Lilypaw, small wading bird Reedwhistle) walking along a curving dirt trail through grassland; one Clovertail in the herd is gigantic, three times bigger than the others, and one has a shimmering gold coat. Several blocky Roblox-style avatars run alongside excitedly. Fenced sanctuary gates line the trail. Dynamic but readable.

### ART-20 Meadow biome
**Path:** `assets/concepts/ART-20_biome_meadow.png` · **Size:** 1536×1024
![ART-20](../../assets/concepts/ART-20_biome_meadow.png)
> Sunny meadow on blocky terraced hills with oversized faceted wildflowers and a large stepped flowering hill landmark, a rustic trail gate archway where creature herds enter, butter-yellow and clover-green palette with poppy accents. No characters.

### ART-21 Wetland biome
**Path:** `assets/concepts/ART-21_biome_wetland.png` · **Size:** 1536×1024
![ART-21](../../assets/concepts/ART-21_biome_wetland.png)
> Calm wetland with giant angular reeds, lily pads, wooden boardwalks and a waterfall pouring off stepped blocky cliffs, a rustic trail gate archway, teal and lily-pink palette. No characters.

### ART-22 Pine Ridge biome
**Path:** `assets/concepts/ART-22_biome_pine_ridge.png` · **Size:** 1536×1024
![ART-22](../../assets/concepts/ART-22_biome_pine_ridge.png)
> Cone-shaped low-poly pine forest on stepped granite cliffs with a large angular lookout rock landmark, faceted mossy boulders, a rustic trail gate archway, deep pine and granite palette. No characters.

## E. UI mockups (phone landscape; text allowed)
Common UI prompt add-on: *Mobile game UI mockup, landscape phone screen 812×375 ratio, rounded field-guide card panels on cream paper (#F4F1E8) with dark ink text (#2B2620), stitched borders, stamp-style icons, large touch-friendly buttons. Tier colors: Common grey, Uncommon green, Rare blue, Epic purple, Legendary gold.* Layouts follow the wireframes in [UI_UX_DESIGN](UI_UX_DESIGN.md).

### ART-23 HUD
**Path:** `assets/concepts/ui/ART-23_hud.png` · **Size:** 1536×712
![ART-23](../../assets/concepts/ui/ART-23_hud.png)
> Game HUD over a 3D grassy scene: top-left coin counter "41,200 (+38/s)", top-center timer "HERD IN 1:42 · GRAND IN 3", top-right menu button, bottom-left round buttons for Collection, Sanctuary, Trade, Shop, bottom-right a big round "CALL" button.

### ART-24 Inspection card
**Path:** `assets/concepts/ui/ART-24_inspection_card.png` · **Size:** 1536×712
![ART-24](../../assets/concepts/ui/ART-24_inspection_card.png)
> Creature inspection card: left half a 3D view of a Clovertail (rabbit-like creature with clover-leaf ears, see ART-02) with a gold coat; right half stats: "CLOVERTAIL · COMMON", "SIZE 1.942× COLOSSAL", "Top 0.06% of Clovertails" with a small bell-curve graph and a marker at the far right, "COAT Gilded (1 in 400)", "TRAIT Thrifty (+30% income)", "RARITY 1 in 888,800", "Claimed by Maya · 2 Mar 2027". Buttons along the bottom: Place, Compare, Lock, Share.


### ART-24b Inspection card, corrected data (V3.2.1)
**Path:** `assets/concepts/ui/ART-24b_inspection_card_corrected.png` · **Size:** 1842×854
![ART-24b](../../assets/concepts/ui/ART-24b_inspection_card_corrected.png)
> ART-24 with only the data rows corrected: "Among the largest 0.045% of Clovertails", "Thrifty · 1 in 30 · +30% income", ODDS "1 in 128.4M (Follower roll)", provenance with source and generation. ART-24 is kept unchanged. Spec: [SIZE_RARITY_CORRECTIONS §5](../08_HANDOFF/V3_2_1/SIZE_RARITY_CORRECTIONS.md#5-card-specification-corrected).
### ART-25 Calling Circle overlay
**Path:** `assets/concepts/ui/ART-25_calling_circle.png` · **Size:** 1536×712
![ART-25](../../assets/concepts/ui/ART-25_calling_circle.png)
> Overlay panel at top-center over a 3D plaza scene with a glowing circle: title "LEADER: SUNSTAG (EPIC)" in purple, "Hold CALL inside the circle 0:14", "Your chance: 23%" with a progress bar, "Bond 1.75× (+0.25 if you miss)", "6 rangers calling". Big CALL button bottom-right glowing.

### ART-26 Trade screen
**Path:** `assets/concepts/ui/ART-26_trade.png` · **Size:** 1536×712
![ART-26](../../assets/concepts/ui/ART-26_trade.png)
> Trade screen with two side-by-side panels "YOU GIVE" and "YOU GET", each with creature cards (small 3D creature portraits with tier color bands), coin amount, rarity total, a green READY checkmark. Bottom: a yellow warning strip "Lopsided trade: hold to confirm", buttons Cancel and "Confirm (5)". Use only these creature names, each with its correct tier: Clovertail (Common), Bumbleboar (Uncommon), Dandelynx (Rare), Sunstag (Epic), Reedwhistle (Common), Lilypaw (Uncommon), Mossmoose (Rare), Tidewing (Epic), Pinecub (Common), Barkbeak (Uncommon), Ridgehorn (Rare), Grovehorn (Legendary).

### ART-27 Collection grid
**Path:** `assets/concepts/ui/ART-27_collection.png` · **Size:** 1536×712
![ART-27](../../assets/concepts/ui/ART-27_collection.png)
> Collection screen: grid of creature cards (portrait, name, size class badge such as LARGE or HUGE, coat icon, tier color band), sort dropdown "Rarity", filter chips for Meadow / Wetland / Pine Ridge, storage counter "86 / 150". Use only these creature names, each with its correct tier: Clovertail (Common), Bumbleboar (Uncommon), Dandelynx (Rare), Sunstag (Epic), Reedwhistle (Common), Lilypaw (Uncommon), Mossmoose (Rare), Tidewing (Epic), Pinecub (Common), Barkbeak (Uncommon), Ridgehorn (Rare), Grovehorn (Legendary).

## F. Marketing

### ART-28 Game icon
**Path:** `assets/concepts/marketing/ART-28_icon.png` · **Size:** 1024×1024
![ART-28](../../assets/concepts/marketing/ART-28_icon.png)
> Square game icon: a gigantic Clovertail (rabbit-like creature with clover-leaf ears, see ART-02) looming happily behind a normal-sized one, a blocky Roblox-style avatar looking up in awe, bright saturated colors, strong silhouette, readable at small size. No text.

### ART-29 Thumbnail
**Path:** `assets/concepts/marketing/ART-29_thumbnail.png` · **Size:** 1920×1080
![ART-29](../../assets/concepts/marketing/ART-29_thumbnail.png)
> Game thumbnail: a migration herd on a trail with one enormous golden Grovehorn elk (tree antlers, see ART-13) towering over smaller creatures, excited blocky Roblox-style avatars pointing at it, golden-hour light, high contrast. Leave the top third clear for a title to be added later. No text.

---
**Status:** 29 of 29 images generated 2026-12-10 in the **low-poly style (D-025)** with Codex's built-in image generator via [`tools/gen_concepts.py`](../../tools/gen_concepts.py). To regenerate one: `python tools/gen_concepts.py ART-05`. Overview of all 29: [CONTACT_SHEET.png](../../assets/concepts/CONTACT_SHEET.png) (`python tools/contact_sheet.py`). Showcases that say "see ART-xx" are generated with that creature sheet attached, so designs stay consistent.

**Known issues (owner review, CTW-0081):**
- ART-01 shows a dragon-like creature that is not one of our 12 species.
- ART-23 HUD has an invented "Azure Stag" field-guide card; ART-26/27 tier labels may still differ from the design in places. Read UI mockups for layout only.
- Creature sheets are one creature per image; the traced-pets kit reads two per sheet, so stack them in pairs when modeling starts.
