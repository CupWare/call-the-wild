# Perks (traits) and mutations (coats)

Status: **PROPOSED** (D-010).

## Design rule
A creature has at most **three rarity axes**: size class, coat, trait. Every axis is rolled once at birth, independently, and is immutable. No stacking mutations, no upgrade trees, no rerolls in MVP. Reason: owner warned against overlapping rarity systems; Grow a Garden-style multiplier stacking is powerful but hard to read [S21].

## Coats (our "mutations": visual rarity)
| Coat | Odds | Income × | Look | VFX budget |
|---|---|---|---|---|
| Standard | ~97.2% | 1 | Species palette | none |
| Dusk | 1 in 40 | 2 | Deep twilight palette (purples, navy) | none (palette swap only) |
| Gilded | 1 in 400 | 5 | Warm metallic gold material on fur/feather regions | subtle sparkle on idle (1 emitter, low rate) |
| Aurora | 1 in 4,000 | 15 | Shifting green-violet gradient (animated texture offset) | soft glow outline |

Why: one look per tier makes coats readable at distance in a herd, which drives the "run to it" moment. Palette swaps and one material change per coat keep art cost to ~0 per species (shader/material driven, see [asset pipeline](../04_UX_AND_ART/ASSET_PIPELINE.md)).

## Traits (perks: utility rarity)
~10% of creatures get one trait. MVP pool of 4:

| Trait | Odds | Effect | Why it exists |
|---|---|---|---|
| Thrifty | 1 in 30 | +30% own income | Simple, universally wanted |
| Herdmate | 1 in 40 | +4% income to all displayed creatures in the same habitat zone (max +20% from traits) | Rewards arranging the sanctuary |
| Night Glow | 1 in 40 | Glows at night; +60% income during night (~40% of the cycle) | Visual flex + time-of-day interest |
| Keen Caller | 1 in 50 | While displayed: owner's Follower Call hold is 0.5 s shorter (max one applies) | Gives traders a functional reason to want a trait; tiny edge, never affects Leader draws |

Rules:
- Traits never affect contested Leader odds.
- Traits are not purchasable, transferable between creatures or rerollable (MVP).
- Trait icons appear on the inspection card and as a small badge over the creature.

## Combined examples
| Creature | Odds | Income (coins/s, Adult, before sanctuary bonuses) |
|---|---|---|
| Normal Standard Clovertail | 1 in 2 | 1 |
| Huge Dusk Lilypaw | 4 × 111 × 40 ≈ 1 in 17,760 | 3 × 1.5 × 2 = 9 |
| Titanic Gilded Thrifty Grovehorn | 280 × 10,000 × 400 × 30 ≈ 1 in 3.4e10 | 120 × 5 × 5 × 1.3 = 3,900 |

The last line is a "never seen" item that will make headlines if it ever appears, as intended.

## Future expansions (deferred, need approval)
- Second trait slot for Legendary only.
- Seasonal coats (e.g. a winter coat) that only roll during events, which creates dated collectibles.
- Combining duplicates into a higher coat (Adopt Me-style Neon combining [S25]) is **rejected for MVP**: it destroys supply of the base items and adds a system; revisit as a late-game sink.
