# Monetization v2

**Status: PROPOSED.** [MONETIZATION](../05_BUSINESS/MONETIZATION.md) and [REVENUE_MODEL](../05_BUSINESS/REVENUE_MODEL.md) are unchanged until the owner approves.

**Labels:**
- **VERIFIED**: from an official Roblox source in [SOURCES](../07_REFERENCES/SOURCES.md).
- **ASSUMPTION**: our estimate. No item here promises earnings.

## 1. Principles (v2)
1. **Sell looks, showing off, convenience and shared moments.** Never sell earning power, creature supply, odds or progression speed. This tightens v1, which sold capacity and offline income.
2. Keep **D-014** (no Robux effect on Leader odds) and **D-016** (no coin packs).
3. **No paid random items at launch.** Paid random items include luck and probability modifiers and indirect purchases, and need odds as percentages summing to 100% shown before purchase. Users flagged `ArePaidRandomItemsRestricted` must not be able to use them at all [S39] (VERIFIED, page updated 2026-10-15).
4. Every purchase is something a player would be glad to show to a friend.

## 2. v1 items re-evaluated
| v1 item | Problem | v2 decision |
|---|---|---|
| Bigger Sanctuary (+6 spots, 30 → 36) | Sells income capacity (~+15% late game); exceeds the 30-spot data model cap (R-12) | **Replace** with **Showcase Wing**: 4 extra *display-only* pedestals, which earn **no income**, are large, have nameplates and sit at the gate. Keeps the flex and drops the power. |
| Big Barn (storage 150 → 500) | Fine: no income effect, helps traders and hoarders | **Keep** |
| Long Rest (offline 30%/8 h → 50%/16 h) | Raises the offline *rate*: sells income | **Change** to offline **cap 8 h → 14 h at the same 30% rate**. Helps players who sleep or go to school; it doesn't raise the rate. Mild fairness impact. |
| Ranger Club (subscription) | Included Long Rest and a daily Growth Tonic | **Keep, reshaped:** monthly cosmetic drop, club nameplate, club card frame, Long Rest effect, +5 wishlist slots. No Growth Tonic, no coins. |
| Decor & plot themes | Good | **Keep**; expand into the cosmetic categories below |
| Stampede Horn (extra Grand for the server, paid random outcome) | Paid random item [S39]; whether other players' creatures count as "paid-origin" is unverified; trading gating unclear | **Remove from launch.** Replace with **Festival Horn** (no random outcome, see §3C). Reconsider only after written guidance from Roblox. |
| Growth Tonic (instant Adult) | Sells progression speed; undercuts the return loop | **Drop** |
| Trail Pass (season) | Good if cosmetic; its v1 "fixed-size pass creature" is fine because it's not random | **Keep, cosmetic-only**: free + premium tracks; the premium creature is a fixed 1.00× "Pass" origin with a unique cosmetic coat, not tradable for the first 30 days |
| Private servers | Fine (Leader odds population-scaled) | **Keep**, plus cosmetic customisation (§3C) |
| Rewarded video (2× income 15 min) | Sells income for attention; eligibility rules apply | **Change** to cosmetic rewards: a daily free card frame or decor piece. Re-check ad eligibility before use. |
| Premium Payouts | Passive | Keep |

## 3. Categories
For each item:
- **Player motivation.**
- **Price** (Robux, test range; ASSUMPTION).
- **Frequency**: expected purchase frequency.
- **Effort**: dev effort, dev + art days (ASSUMPTION).
- **Retention**: effect on retention.
- **Fairness**: impact on fairness.
- **Revenue potential** (ASSUMPTION, relative).

### A. Cosmetic purchases
| Item | Motivation | Price | Frequency | Effort | Retention | Fairness | Revenue |
|---|---|---|---|---|---|---|---|
| Sanctuary themes (full plot reskin) | Make my home mine; visitors see it | 199-499 | 1-3 per year per payer | 3 + 5 each | + | None | High (the largest visible flex) |
| Decor bundles | Decorate | 49-199 | Monthly with new sets | 0.5 + 2 per set | + | None | Medium |
| Showcase effects (pedestal glow, petals, footprints) | Make my best creature stand out | 79-199 | A few per payer | 1 + 1 each | + | None | Medium-high |
| Inspection card frames & nameplates | Flex in trades and on the Records Board | 49-149 | Several | 0.5 + 0.5 each | + | None | Medium |
| Creature tricks (extra idle animations for **displayed** creatures, per rig) | Cute moments to show off | 99-199 per rig pack | Low-medium | 1 + 2 per pack (shared rigs → cheap) | + | None | Medium |
| Avatar trails & Pocket Pal perches | Flex while walking | 49-149 | Low-medium | 0.5 + 0.5 | Neutral | None | Medium |
| Seasonal cosmetic collections | Time-limited sets | 99-399 | Per season | Bundled with season work | ++ (dated scarcity) | None | High at scale |
| Field Journal skins | Collectors | 49-99 | Low | 0.5 + 1 | + | None | Low |

### B. Convenience purchases
| Item | Motivation | Price | Frequency | Effort | Retention | Fairness | Revenue |
|---|---|---|---|---|---|---|---|
| Big Barn (storage 500) | Keep more creatures for trading | 99-149 | Once | 0.5 | + | None on income | Medium |
| Long Rest (offline cap 14 h) | Busy schedules | 99-149 | Once | 0.5 | + | Mild | Medium |
| Wishlist+ (more wishlist slots, trade alerts) | Traders | 49-99 | Once | 1 | + | None | Low-medium |
| Showcase Wing (4 display-only pedestals) | Show more creatures | 199-299 | Once | 1 + 1 | + | None (no income) | Medium-high |

Deliberately **not** sold: track charges, tracking radar or compass speed, extra Followers, claim speed, Trust or Bond, coins, growth, size, coat or trait rerolls.

### C. Premium experiences and social purchases
| Item | Motivation | Price | Frequency | Effort | Retention | Fairness | Revenue |
|---|---|---|---|---|---|---|---|
| **Festival Horn** | Be the server's hero: a 3-min celebration (music, banners, confetti, festival ribbons on the next herd); everyone present gets a free cosmetic stamp; buyer named in the banner | 99-199 | Impulse, repeatable | 2 + 1 | ++ (server hype) | **No gameplay effect, no random outcome** | Medium-high (ASSUMPTION: social server purchases sell well on Roblox; unverified for us) |
| Ranger Club (subscription) | Ongoing perks and identity | $4.99/mo or Robux equivalent [S12] | Monthly | 2 + monthly art | ++ | Mild (Long Rest) | Medium, recurring |
| Trail Pass (premium track) | Season goals | 399-499 | Per season | High (season content) | ++ | None | High at scale |
| Private server customisation (music, sky preset, sanctuary-row decorations) | Play with friends | Private server price + free options | Monthly | 1 | + | None (weather is **not** customisable, because it affects Tracking odds) | Low-medium |
| Photo frames / record certificates (cosmetic print of a record find) | Memorialise a big find | 49 | Event-driven | 0.5 | + | None | Low |

## 4. Paid random items: what would be needed if ever reconsidered
VERIFIED requirements from [S39]:
- Disclose every outcome with % odds summing to 100%, before purchase, including indirect purchases.
- Show true odds while boosts are active.
- Block or remove the feature for users flagged `ArePaidRandomItemsRestricted` (via `PolicyService:GetPolicyInfoForPlayerAsync`).
- Respect `IsPaidItemTradingAllowed` for outcomes.

**Open (VERIFY with Roblox before any design work):**
- Are creatures that *other* players claim from a buyer-triggered herd paid random items?
- How must gating apply to them in trades?

Until answered, **no paid random items.**

## 5. Revenue scenarios (not a forecast)
**Chain:** Robux at about $0.0125 each (ASSUMPTION) → creator gets 70% → DevEx $0.0038 per Robux (VERIFIED [S36]) → the developer receives **about 21% of player spend**. These are steady-state monthly figures.

| Scenario | Avg DAU | Payers/day | Robux per payer-day | Robux/month | Player spend | **Developer (DevEx)** | Spend per DAU-month |
|---|---|---|---|---|---|---|---|
| Low | 2,000 | 0.8% | 150 | 72,000 | $900 | **$192** | $0.45 |
| Medium | 25,000 | 1.2% | 180 | 1.62M | $20,250 | **$4,309** | $0.81 |
| High | 250,000 | 1.6% | 220 | 26.4M | $330,000 | **$70,224** | $1.32 |

- **All inputs except the DevEx rate are ASSUMPTIONS.** v2 payer rates are set below v1 (1.0/1.5/2.0%) because v2 removes the power purchases that usually convert best. That is the trade-off for a fair game.
- DAU dominates the outcome: retention and sharing matter more than any price.
- Not included: Premium Payouts, the US 18+ DevEx uplift [S36][S37], regional pricing [S38], refunds, taxes.

## 6. Phasing
| Phase | Monetization |
|---|---|
| MVP / alpha | None (test the fun) |
| Soft launch | Big Barn, Long Rest, Showcase Wing, 1 sanctuary theme, 2 decor bundles, private servers |
| Launch | Ranger Club, Festival Horn, card frames & nameplates, creature tricks (1 rig) |
| Live ops | Trail Pass seasons, seasonal collections, more themes and tricks |
