# Growth progression review (V3.2.1)

**Status: PROPOSED** (D-011 is PROPOSED; decision A-18).
- Output: [economy_output.txt](../../../tools/sim/v3_2_1/economy_output.txt), freshly generated with 100 paired runs per style.
- Growth runs only while a creature is displayed (online or offline) and never before it's acquired. Both are asserted in every run.

## 1. Size and growth: one rule
**The rolled size is the creature's adult potential.**
- `z` (and so its size, class and rarity) is fixed at mint and never rerolled, overwritten or scaled by growth.
- Growth only changes how big the model **currently looks**, up to that potential.

| Stage | Model scale shown | Income | Card |
|---|---|---|---|
| Young | **60%** of its adult size | ×0.5 (current stage income) | "Adult size 1.94× · Young (grows in 9 h on display)" |
| Adult | **100%**: its rolled size | ×1.0 | "1.94× Colossal" |
| Elder | 100% + Elder features (mane, antler tips, coat sheen per species) | ×1.25 | "1.94× Colossal · Elder" |

**Why Elders don't get bigger:**
- So the rolled size stays the one size players compare, trade and set records with.
- So a Young Titanic is still visibly special: 60% of 2.5× is 1.5×, bigger than most adults.

Records boards always use the rolled size.

Stage income multipliers are the config's existing `stage_income` values; nothing new.

## 2. Durations compared
Time on display to reach each stage:

| Tier | Current (v1): Adult / Elder | ×3 | ×6 |
|---|---|---|---|
| Common | 15 min / 4.25 h | 45 min / 12.75 h | 1.5 h / 25.5 h |
| Uncommon | 20 min / 6.3 h | 1 h / 19 h | 2 h / 38 h |
| Rare | 30 min / 10.5 h | 1.5 h / 31.5 h | 3 h / 63 h |
| Epic | 1 h / 19 h | 3 h / 57 h | 6 h / 114 h (4.8 days) |
| Legendary | 2 h / 26 h | 6 h / 78 h (3.3 days) | 12 h / 156 h (6.5 days) |

### Simulated (medians, displayed creatures)
| | Current | ×3 | ×6 |
|---|---|---|---|
| Elders shown, day 7 (Cas / Reg / Ded) | 88% / 91% / 88% | 78% / 78% / 75% | 62% / 57% / 46% |
| Elders shown, day 30 (Cas / Reg / Ded) | 96% / 96% / 96% | 96% / 93% / 93% | 92% / 86% / 86% |
| Elders shown, day 90 | 100% | 97% | 97% |
| Stage-ups per day, days 1-30 (Regular) | 4.2 | 4.0 | 3.8 |
| Income ratio d30, Regular (paired) | 1.000 | 0.987 ± 0.006 | 0.961 ± 0.008 |
| Income ratio d180, Regular | 1.000 | 0.998 ± 0.001 | 0.997 ± 0.001 |

## 3. What this means
| Criterion | Current | ×3 | ×6 |
|---|---|---|---|
| **Time to first growth** (the "it grew!" moment) | 15 min: within the first session | 45 min: usually the first or second session | 1.5 h: often next day for Casual players |
| **Time to maturity** | Same day for every tier | Commons overnight; Legendaries in ~3 days | Legendaries in ~a week |
| **Daily return motivation** | Weak: everything is grown by the next login | **Moderate:** a fresh Rare/Epic/Legendary visibly matures over 1-3 days | Stronger for rare creatures, but early sessions feel static |
| **Passive income** | Baseline | −1.3% at day 30, none by day 180 | −4% at day 30, none by day 180 |
| **Collection progression** | Growth is over in week 1 | Visible through week 2-3 | Visible through week 4 |
| **Visual satisfaction** | Few players ever see a Young rare | Rare finds are seen growing | Most of a Legendary's first week is spent small |

**The structural finding:**
- Even at ×6, 86-92% of displayed creatures are Elders by day 30. Once a sanctuary's display stabilises (the best creatures stay put), everything on it matures, whatever the duration.
- **No duration on its own makes growth a months-long system.** Duration only controls how the first weeks feel and how each new rare find feels.

## 4. Recommendation (A-18)
1. **×3 durations.** The first growth still lands in the first or second session, and a new Legendary takes ~3 days on display to become an Elder (a reason to return). The income cost is negligible.
2. **Long-term growth is cosmetic, not a longer clock.** Add one "Venerable" milestone after **30 days on display**: a species-specific cosmetic (moss, glow, flowers) and a Journal stamp, with **no income effect**.
   - That gives creatures a months-scale visual journey without slowing the early game.
   - It's cheap: one material variant per species. Not yet simulated; it has no economic effect by design.
3. **No paid growth acceleration**, ever (A-21). Growth items, if any, are earned in play and cosmetic.
4. Measure in the alpha: share of sessions with a visible stage-up, and return rate after a rare claim.
