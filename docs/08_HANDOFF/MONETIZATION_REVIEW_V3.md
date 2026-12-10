# Monetization review v3

**Status: PROPOSED.** This builds on [MONETIZATION_V2](MONETIZATION_V2.md), which stays as the record. No revenue predictions: v2's low/medium/high scenarios remain illustrations built from labelled assumptions, and nothing here changes their inputs.

## 1. The contradiction: Long Rest
v2 principle: *never sell earning power.* v2 Long Rest raised the offline cap from 8 h to 14 h. With passive income, more offline hours **is** more earning power: about +6 h × 30% of the hourly rate per day for anyone who is away more than 8 h. So v2 contradicted itself.

| Option | Pros | Cons |
|---|---|---|
| Remove it | Clean principle; nothing to explain to parents | Loses a proven convenience sale (ASSUMPTION: such passes sell well) |
| Keep as an *explicitly paid convenience advantage* | Revenue; honest if labelled | It's still pay-for-income; it widens the payer/non-payer gap every day; it conflicts with our trading-fairness pitch |
| Replace with a cosmetic or social feature | Fair | Can't replace a "more coins" motive like-for-like |
| **Give everyone 12 h offline for free, and sell nothing on offline** | Solves the real player problem (school and sleep last more than 8 h); simplest rule; already in the v3 sim | Small revenue loss |

**Recommendation:** remove Long Rest and make offline **30% for 12 h for everyone.**
- Sell a **cosmetic "Night Camp"** instead: the sanctuary shows a sleepover scene while you're offline, and visitors see your creatures asleep around a campfire. It has zero income effect.
- **Related rule:** the 24 h Sanctuary Vault must **never** be sold either. A bigger vault is earning power.

## 2. Subscription (Ranger Club) and Showcase Wing
| Item | v2 | Problem | v3 |
|---|---|---|---|
| Ranger Club | Monthly cosmetic, nameplate, card frame, Long Rest effect, +5 wishlist slots | Contained Long Rest (income) | **Keep, cosmetic and social only:** monthly companion accessory + sanctuary piece, club nameplate and card frame, +5 wishlist slots, a club whistle sound, early access to *cosmetic* seasonal sets (never creatures). Subscription price is set within Roblox's subscription options [S12]. |
| Showcase Wing | 4 display-only pedestals (no income) | Fine on fairness. Risk: showing off becomes pay-only | **Keep**, but the base game gets **1 free showcase pedestal plus 1 earned from the Field Journal**, so non-payers can show their best creature too. The Wing adds extra *styled* pedestals. |

## 3. Strategy for a commercially ambitious game that protects the collectible economy
**The core idea (OPINION):**
- A companion that walks beside you in every server is the most visible cosmetic canvas in the game, more than a sanctuary decoration.
- The Pokémon/Palworld fantasy (my creature, styled by me) and the Roblox collect-and-show audience meet there.
- So the main revenue line should be **companion and sanctuary cosmetics**, with social purchases on top.

**Never sold (economy integrity):**
- Creatures, eggs, odds, rerolls of size, coat or trait.
- Coins, Track charges, claim speed, Pledge or Bond.
- Skill strength, Kinship boosts, vault size, display spots that earn, offline hours.
- **Paid cosmetics are not tradeable at launch.** Revisit only after checking `IsPaidItemTradingAllowed` gating [S39].
- No paid random items at launch (v2 rule kept).

**Catalog** (prices in Robux, ranges to test; ASSUMPTION):
| Category | Items | Price | Why it sells (OPINION) | Effort |
|---|---|---|---|---|
| Companion accessories | Bandanas, flower crowns, saddle-bags (look only), lanterns; fit per rig (3 rigs → cheap) | 49-199 | Visible everywhere; personal expression | Low per item |
| Companion trails and whistles | Footprint trails, sparkle paths, whistle sounds | 49-149 | Show-off while walking | Low |
| Companion tricks | Extra idle and celebrate animations per rig | 99-199 | Short-video moments | Medium (per rig) |
| Sanctuary themes and decor | As v2 | 49-499 | Base pride, visitors | Medium |
| Night Camp (offline scene) | Replaces Long Rest | 99-149 | Cosy, shareable | Low |
| Card frames and nameplates | As v2, plus Kinship frames | 49-149 | Trading flex | Low |
| Festival Horn | As v2: server celebration, everyone gets a free stamp, no random outcome | 99-199 | Social status | Low |
| Trail Pass (season) | Free + premium tracks: companion cosmetics, sanctuary sets; premium creature = fixed 1.00× "Pass" origin, cosmetic coat, untradeable 30 days | 399-499 | Goals and FOMO on cosmetics | High (season content) |
| Ranger Club | §2 | subscription | Recurring | Medium |
| Showcase Wing, Big Barn (storage) | As v2 | 99-299 | Convenience, display | Low |
| Private servers | As v2 (same UTC herd clock, P/6 Leader scaling) | Roblox price | Friends | Low |

**Commercial guard rails:**
- Rotating limited cosmetic sets: dated scarcity on looks only.
- No loot boxes.
- Parent-readable store copy.
- Every price shown in Robux before purchase.

## 4. What this costs and gains versus v2 (OPINION)
- **Loses:** Long Rest sales, and Bigger Sanctuary (already removed in v2).
- **Gains:** a cosmetic surface roughly twice as large (companion slots, trails, tricks, Night Camp) that every player sees in every server, and a cleaner trust story for parents and traders.
- **Payer conversion:** we expect lower conversion per item than power items, with higher volume from visibility. That is an ASSUMPTION to test in soft launch.
