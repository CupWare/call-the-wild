# Trait validation V4.2.1: final simulation corrections (PROPOSED; values await owner approval)

> **V4.2.2 supersedes parts of this report:** §5's economy (now with sealed hidden traits, per-creature growth, real habitat match and zones), the "1-in-10-million" size wording in §4 (the size classes are 1 in 10,000) and the Eternal Bond wording. See the [V4.2.2 review](FINAL_TECHNICAL_REVIEW_V4_2_2.md).

V4.2 stays the design foundation. This pass only corrects the simulations and the documents that quote them. No creatures, traits or tiers were added or changed. It's the last design-documentation pass: the next milestone is a working Roblox experience (§8).

**Simulations (both ran in V4.2.1, and their self-checks passed):**
- [trait_validation.py](../../tools/sim/v4_2/trait_validation.py), output in [trait_validation_output.txt](../../tools/sim/v4_2/trait_validation_output.txt), ~25 s.
- [economy_v4_2_1.py](../../tools/sim/v4_2/economy_v4_2_1.py), output in [economy_v4_2_1_output.txt](../../tools/sim/v4_2/economy_v4_2_1_output.txt), ~2 min.

**What these can't prove:** Python checks rules and numbers. It does **not** test Roblox networking, replication, DataStore behaviour or multiplayer security; those need Roblox tests (§8).

## 1. Visual traits: one slot, one weighted draw
**Rule (PROPOSED):**
1. At wild spawn the server makes **one categorical draw** over the species' eligible visual traits plus "none".
2. P(trait | species) is the trait's chance if the species is eligible, otherwise 0. **P(none | species) = 1 − the sum of the eligible chances.**
3. The result goes into the mint record. It's never drawn again: the generator takes one server random number, and the stored result is the only source afterwards.

| Eligible traits | Species | **P(none)** | Verdant | Luminous | Frostbound | Ironhide | Aurum | Astral |
|---|---|---|---|---|---|---|---|---|
| Verdant, Luminous, Aurum, Astral | Clovertail, Bumbleboar, Dandelynx | 94.445% | 3% | 2.5% | — | — | 0.05% | 0.005% |
| + Ironhide | Sunstag | 90.445% | 3% | 2.5% | — | 4% | 0.05% | 0.005% |
| Luminous, Frostbound, Aurum, Astral | Reedwhistle, Lilypaw, Tidewing | 96.445% | — | 2.5% | 1% | — | 0.05% | 0.005% |
| + Ironhide | Mossmoose | 92.445% | — | 2.5% | 1% | 4% | 0.05% | 0.005% |
| Verdant, Frostbound, Aurum, Astral | Pinecub, Barkbeak | 95.945% | 3% | — | 1% | — | 0.05% | 0.005% |
| + Ironhide | Ridgehorn, Grovehorn | 91.945% | 3% | — | 1% | 4% | 0.05% | 0.005% |

**Tests (ran):**
- All 12 species × 400,000 draws: every frequency is within 5 standard errors of its chance (worst 3.0).
- No ineligible trait ever appeared, and no creature got two traits.
- Exact boundary checks passed on every cumulative edge.

**Global chance of any visual trait: 4.69% per spawn and 4.83% per capture, so 95.31% of spawns have none.** These are unchanged from V4.2, because the draw uses the same per-trait chances.

**Corrections:**
- The V4.2 report's "4.5%" was a rounding error (now 4.69%).
- OWNER_DECISIONS V4-04 still quoted the V4.1 "~7.6%" (now 4.69%).

## 2. Kindred: per-target marks
**What was wrong:** the V4.2 sim kept one global mark, so marking one enemy marked them all.

**Now:** each enemy has its own mark timer, and a Glow or Sniff support marks **the special's primary target only**. The mark gives +10% damage taken for 4 s; it refreshes but never stacks.

**Tests (ran):**
- Support strikes deal exactly 40 damage, or 44 on a marked target.
- In a three-enemy fight with area basic attacks, the primary target is marked and the other two are not.
- The mark expires 4 s after its last refresh.
- Every marked hit is exactly 1.10× its normal amount.
- Different targets hold different mark states at the same moment.

**Re-run with paired seeds, 400 fights per row, Common Adult companion** (95% confidence interval; every fight was won):

| Encounter | No trait: duration / damage received | Kindred (Glow + Shove) | Echo (primary only) |
|---|---|---|---|
| Brute | 21.0 s / 240 ± 13 | 20.6 s / 240 ± 13 | 21.0 s / 240 ± 13 |
| Swarm of 3 | 6.6 s / 78 ± 3 | 5.2 s / 38 ± 2 | 6.4 s / 74 ± 2 |
| Boss share (1 of 4 players) | 23.0 s / 152 ± 11 | 21.0 s / 152 ± 11 | 21.0 s / 152 ± 11 |

**Reading:**
- With matched seeds, Echo and Kindred mostly shorten fights. Damage received changes only when the extra damage crosses a kill threshold (the swarm), which is the discreteness V4.2 already noted.
- The V4.2 brute and boss gains (−4% to −12%) were partly seed noise.

## 3. Herdcaller: "One additional calm capture attempt per active hour"
**It's an attempt, not a guaranteed capture.** Rules (PROPOSED):

| Item | Rule |
|---|---|
| Eligibility | The Herdcaller creature is the active lead. The player is inside a herd's calm-capture window, has already used that herd's normal calm attempt, and targets a Follower, never the Leader |
| Active time | A minute counts only if the player moved or acted during it. Counted on the server and stored in the profile; time offline or AFK never counts |
| Grant | One attempt per 60 active minutes |
| Daily maximum | 4 grants per UTC day |
| Banking | At most 1 banked. A banked attempt doesn't expire, but no more accrue while one is banked |
| Relic | Consumes one relic, like any attempt |
| Probability | Normal calm-capture odds: 49% on average with a Field Relic and the herd bonus. A failed attempt is spent |

**Trace tests (ran):**

| Trace | Granted / used |
|---|---|
| 3 h active | 3 / 3 |
| 30 min then 8 h AFK online | 0 / 0 |
| 2 h, never uses | 1 / 0 (bank cap) |
| 10 h active | 4 / 4 (daily cap) |
| 2 h, rejoining every 5 min | 2 / 2 (no gain from reconnecting) |
| Same rejoin trace with a naive per-session counter | **24**: the exploit this rule prevents |

**Effect:** +12% catches for every play style (Casual 0.16, Regular 0.49, Dedicated 1.46 extra catches a day).

## 4. Combat builds: matched baseline, paired seeds, Pareto comparison
**Correction:** V4.2 counted two Shove supports as **+30% damage**. The V4 combat doc gives Shove **+15% stagger**, and no support verb adds damage. So the maximum raw damage stack is **+69%** (soft-capped +37%), not +99%. The V4.2 build table and its "4 builds win 7 jobs" claim are withdrawn.

**Setup:**
- Every build is a **Legendary Elder with two ordinary Adult supports**. The **matched baseline** is that chassis at Normal size with no visual trait and no hidden trait. The plain Common Adult is a separate reference.
- Fight *k* uses the same seed for every build, with 400 fights per build per enemy.
- The "Boss share" is one player's quarter of a 4-player Elder Bumbleboar: 1,500 health, and it turns to you every 4th attack.

**Paired difference from the matched baseline** (duration / damage received; negative is better; 95% confidence intervals in the output):

| Build | Brute | Swarm of 3 | Skirmisher | Boss share | On the Pareto front for |
|---|---|---|---|---|---|
| Titanic, no hidden trait | −2.4 s / −57 | −5.5 s / −93 | −0.2 s / −15 | −2.8 s / −62 | Swarm |
| Titanic + Echo | −7.2 s / −96 | −5.5 s / −93 | −1.7 s / −41 | −6.4 s / −62 | Brute, Swarm, Boss |
| Microscopic, no hidden trait | −3.4 s / −76 | −2.5 s / −69 | −2.5 s / −70 | −5.0 s / −73 | — |
| Microscopic + Kindred | −6.0 s / −108 | −2.5 s / −69 | −4.0 s / −83 | −5.2 s / −73 | Brute, Skirmisher, Boss |
| Tiny + Swift | −2.8 s / −70 | −2.2 s / −44 | −2.2 s / −67 | −4.4 s / −68 | — |
| Huge + Ironhide + Iron Will | −2.4 s / −75 | −4.5 s / −89 | −0.2 s / −30 | −1.6 s / −29 | — |
| Normal + Eternal Bond | −1.2 s / 0 | 0 / 0 | −0.1 s / −4 | −0.4 s / 0 | — |

**Reading:**
- **The Pareto front** (no other build is both faster and safer on average) is Titanic + Echo and Microscopic + Kindred against brutes and the boss, the Titanic builds against swarms, and Microscopic + Kindred against skirmishers.
- The two size extremes trade blows rather than one dominating, but **both extremes beat every middle build**. Both are 1-in-10,000 size classes (corrected in V4.2.2; exact sizes such as 0.35x are 1 in 12-13 million but fight the same under formula C).
- **Eternal Bond (Legendary) is nearly worthless here.** +9% damage rarely crosses a kill threshold. If playtests agree, make it a mechanic rather than a percentage. That's a catalogue tweak for the owner, not made here.
- **Survival is 100% for every build in every solo fight.** These encounters don't threaten a player in the model, so real danger must be tuned in the prototype.
- **Damage output** (per second, in the output) moves with duration and adds no separate signal.

## 5. Economy: do extreme income assets destabilise progression?
**Model:** simplified from the V3.2 economy, with the same price curves and the same "buy the cheapest affordable upgrade" rule.
- Income: tier base × size × coat × Elder × habitat match × soft-capped trait income, with the sanctuary total × (1 + 0.1 × habitat level).
- Offline income: 8 h at 20%.
- Catches per day and online hours: Casual 1.3 / 0.33 h, Regular 4 / 1 h, Dedicated 12 / 3 h.
- 200 paired runs.
- Assets are injected on day 7.

**Income per creature** (coins/s, Elder, habitat match, before habitat level):

| Creature | Income/s | × plain |
|---|---|---|
| Normal Common | 1.56 | ×1.0 |
| Large Common | 1.72 | ×1.1 |
| Titanic Common | 3.91 | ×2.5 |
| Gilded coat (1 in 400) | 3.91 | ×2.5 |
| Aurora coat (1 in 4,000) | 7.81 | ×5.0 |
| + Luminous / + Aurum (visual) | 1.68 / 1.76 | ×1.1 |
| + Thrifty (hidden) / + Aurum + Thrifty | 1.81 / 1.93 | ×1.2 |
| Normal Legendary (Grovehorn) | 46.9 | ×30 |
| Titanic Aurora Common | 19.5 | ×12.5 |
| Maxed Legendary (Titanic, Aurora, Aurum, Thrifty) | 722.6 | **×462** |

**Progression** (median, Regular player; Casual and Dedicated in the output):

| Scenario | First upgrade | 12 spots | Habitat level 10 | Income/s day 30 → day 180 | Top creature's share of income, day 180 |
|---|---|---|---|---|---|
| Natural collection | day 1 | day 3 | day 29 | 330 → 971 | 11% |
| + Titanic Aurora Common | day 1 | day 3 | day 27 | 371 → 1,004 | 10% |
| + 1 maxed Legendary | day 1 | day 3 | **day 10** | 2,490 → 3,113 | **70%** |
| + 3 maxed Legendaries | day 1 | day 3 | day 8 | 6,981 → 7,397 | 88% (all three) |

**Casual vs Dedicated income per second:**

| Scenario | Day 30 | Day 180 | Coins earned over 180 days |
|---|---|---|---|
| Natural collection | ×4.6 | ×2.4 | ~×5.7 |
| One maxed Legendary | ×1.4 | ×1.3 | ~×3.1 |

**Findings:**
1. **The upgrade ladder is short even without extreme assets.** On the V3.2 prices a Regular player has 12 spots by day 3 and habitat level 10 by day 29, and every style maxes spots (24) and nearly maxes habitat by day 180. V3.2.2 found the same and relied on the Journal Mastery sink. **This is a pricing issue, not a trait issue.**
2. **One maxed Legendary dominates its owner's income** (70%), cuts time to habitat level 10 from day 54 to day 12 for a Casual player, and almost erases the Casual/Dedicated gap. **Natural odds make it essentially impossible:**
   - roughly 3 × 10⁻¹⁶ per capture (Grovehorn 0.1% × Titanic 10⁻⁴ × Aurora 2.5 × 10⁻⁴ × Aurum 5 × 10⁻⁴ × Thrifty 2.4%);
   - so **only trading could concentrate such assets.** Even a Titanic Aurora Common (about 1 in 60 million captures) moves progression only a little.
3. **Normal creatures:**
   - Once the display is full, a *typical* new catch adds about 0% income in every scenario, natural collection included. Displays fill with the best creatures, so new catches earn through collection, trading and combat, not income.
   - With one maxed Legendary, the rest of the display still earns 30% of income, and 12% with three.
4. **Advanced capture equipment:**
   - Bench tiers have no coin price anywhere yet. With placeholder prices of 2,000 and 25,000 coins, every style affords both by day 2, so coin prices can't gate relic tiers.
   - The design already gates them by materials (sap, Elite cores), which should stay the gate.

**Recommendations** (not applied; owner decision V4-18):
- **(a) Keep the multipliers.** The extreme assets are natural-odds impossibilities and great trading stories.
- **(b) Lengthen the ladder.** Price spots and habitat levels in *hours of the player's own income* (as V3.2.2 already does for zones), or keep Journal Mastery as the coin sink.
- **(c) If trading concentrates assets in testing:** an optional per-creature income soft cap (for example 50× a plain creature) that touches only trade-made outliers.
- **(d) Re-run the full V3.2.2 economy with capture-based supply** before the vertical slice (already planned).

## 6. Documents synchronised
| Document | Change |
|---|---|
| TRAIT_RARITY_VALIDATION_V4_2 | 4.5% → 4.69%; Herdcaller wording; damage stack +99% → +69%; build table marked superseded by §4 |
| TRAIT_RARITY_SYSTEM_V4_1 | Herdcaller wording; single-slot rule; Kindred per-target marks |
| OWNER_DECISIONS_V4 | V4-04 7.6% → 4.69%; V4-18 economy ladder added |
| README, CURRENT_STATE, NEXT_ACTIONS, HANDOFF, DECISION_LOG | V4.2.1 status; the next milestone is the first playable; budget still PROPOSED |

## 7. Remaining owner decisions
**Unchanged:** V4-01…V4-05 (budget, deployment and IP, size formula, trait system, migration), then V4-06…V4-17.

**New:** **V4-18, economy ladder pricing** (§5 recommendations). It isn't needed for the first playable.

The budget remains **PROPOSED**.

## 8. Next milestone: the first playable Roblox experience
Design documentation stops here. The exact build tasks are in [TASK_BACKLOG → V4 first playable](../06_PRODUCTION/TASK_BACKLOG.md#v4-first-playable-combat-and-capture-micro-prototype) (CTW-0082…CTW-0100).

They follow [PROTOTYPE_SCOPE_V4](PROTOTYPE_SCOPE_V4.md) and are gated by V4-01 (budget, or the owner's OK for a Claude-built prototype) and V4-02 (deployment method).
