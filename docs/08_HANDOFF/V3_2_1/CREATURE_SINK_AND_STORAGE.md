# Creature sink and storage (V3.2.1)

> **Corrected in V3.2.2** ([FINAL_CONSISTENCY_REPORT](../V3_2_2/FINAL_CONSISTENCY_REPORT.md)): this simulation turned the auto-release filter on by default, let the filter path skip the species-best check, and used an unlimited archive. V3.2.2 makes the filter opt-in, puts every protection in one donation guard, and simulates the proposed 5,000 cap, including what happens when it fills. The text below is kept as the V3.2.1 record.

**Status: PROPOSED.**
- Code: `Player.acquire / donate / give` in [economy.py](../../../tools/sim/v3_2_1/economy.py).
- Output: [economy_output.txt](../../../tools/sim/v3_2_1/economy_output.txt), freshly generated with 100 paired runs per style.
- Supply is the V3.2 supply: 5.6 / 15.1 / 43.6 creatures a day for Casual / Regular / Dedicated.

## 1. The problem
Under the V3.2 rules (450 storage = 150 free + 6 upgrades of 50, opt-in filter), by day 180:

| | Casual | Regular | Dedicated |
|---|---|---|---|
| "Storage full: release one?" prompts | 0 | **418** | **2,174** |
| Claims lost (player declined to release) | 0 | 84 | 436 |
| Released in total (filter + manual) | 516 | 2,142 | **6,918** |

**Is this acceptable?** No, not for Regular and Dedicated players:
- 2,174 prompts is about 12 forced decisions a day. That's a chore, and each one risks a regretted release.
- The V3.2 design also claimed that "Journal Mastery consumes creatures", but its simulation only spent coins. **That creature sink had not been validated.** It is now: §2 counts only creatures the simulation actually removed.

## 2. Sanctuary Research (voluntary duplicate donation)
**Rules:**
- **Voluntary.** A Research desk in the sanctuary; nothing is consumed without the player confirming.
- **Protected creatures can't be donated.** The desk only lists creatures that are all of:
  - Common or Uncommon;
  - Small, Normal or Large;
  - Standard coat;
  - no trait;
  - not displayed;
  - not on the team;
  - not the player's best of that species.

  Anything Huge or bigger, Tiny or smaller, coated, traited, Rare or above, or notable (collectible index ≥ 1 in 10,000) shows a lock icon and is never offered. The simulation asserts this on every donation.
- **Opt-in filter link.** If the player has turned on the storage filter **and** uses Research, filter matches go to Research instead of being released (the player chose this once, in settings).
- **Rewards:** species research ranks unlock Journal pages, sanctuary decorations, collection-completion stamps and cosmetic species badges. **No coins and no income**, so donation adds no inflation.
- **Records:** a donated creature's mint record and trade history stay in the Research log ("donated by …"). Provenance is never deleted.
- **Adoption:** 70% of players use it (ASSUMPTION). The medians below include the 30% who don't.

**Donation cost per rank compared** (10 ranks per species for the flat costs, 5 for the escalating one; 6 eligible species, Common and Uncommon). Ranks reached by day 30 / 90 / 180 (median, out of 60 or 30):

| Cost per rank | Casual | Regular | Dedicated | Donated by d180 (Reg / Ded) | Released by d180 (Reg) |
|---|---|---|---|---|---|
| 5 | 20 / 52 / 60 | 49 / 60 / 60 | 60 / 60 / 60 | 300 / 300 | 1,850 |
| 10 | 8 / 31 / 52 | 27 / 58 / 60 | 56 / 60 / 60 | 600 / 600 | 1,550 |
| **20** | 2 / 14 / 31 | **12 / 42 / 59** | 40 / 60 / 60 | 1,190 / 1,200 | 958 |
| 40 | 0 / 5 / 14 | 3 / 19 / 42 | 18 / 50 / 60 | 1,784 / 2,400 | 358 |
| 80 | 0 / 0 / 5 | 0 / 9 / 19 | 9 / 29 / 50 | 1,795 / 4,108 | 342 |
| 5/10/20/40/80 escalating (of 30) | 10 / 18 / 24 | 16 / 27 / 30 | 27 / 30 / 30 | 930 / 930 | 1,220 |

**Reading:**
- **5 or 10** finish within weeks for most players. It's a quick goal, not depth.
- **40 or 80** absorb the most Commons, but Casual players barely progress (0-5 ranks by day 90). The goal feels unreachable.
- **20** spreads a Regular player's progress across the whole 180 days (12 → 42 → 59). Casual players are halfway by day 180; Dedicated players finish by about day 90.
- **The escalating 5…80 schedule** front-loads progress, then stalls. Its 30-rank ceiling is reached by day 90.
- **Recommendation: flat 20 per rank, 10 ranks per species.** Live-ops adds ranks (or seasonal research) for Dedicated players after about day 90.
- Income effect: within +1.3% of baseline for every option (donation pays no coins). **Common supply:** a Regular player donates ~6.6 creatures a day, most of the plain Common and Uncommon surplus.
- **Trading:** donation removes only zero-value duplicates. It gives plain Commons a small use value (research), which may create a few "research donation" trades. That's neutral to positive.
- **Retention:** this can't be simulated. The proxy is a research goal reachable every 1-2 weeks for Regular players. Measure it in the alpha.

## 3. Storage options compared (by day 180; medians)
| Option | Prompts (Reg / Ded) | Collection d30 / d90 / d180 (Reg) | Collection d180 (Ded) | Notable creatures lost | Regular d180 income |
|---|---|---|---|---|---|
| A. Current: 450 cap, filter, upgrades | 418 / 2,174 | 454 / 482 / 494 | 494 | 0 | 1.000 |
| B. Larger cap: 150 + 18 × 50 = 1,050 | 368 / 2,068 | 454 / 532 / 544 | 594 | 0 | 1.000 |
| C. Archive (unlimited, separate) | **0 / 0** | 454 / 484 / 912 | 2,668 (2,174 archived) | 0 | 1.028 ± 0.005 |
| D. Donation (flat 20) + current cap | 418 / 2,174 | 216 / 482 / 494 | 494 | 0 | 0.999 |
| **E. Archive + donation (flat 20) + opt-in filter** | **0 / 0** | 216 / 482 / 912 | 2,668 | 0 | 1.028 ± 0.005 |

Collection sizes count the active inventory plus the archive. "Prompts" means the forced release-or-lose decision at a full inventory.

**Reading:**
- **B barely helps.** Bigger storage only delays the wall (Regular players still see 368 prompts), because supply keeps coming.
- **C removes the chore.** When the active inventory is full, the least-kept stored creature moves to the archive. Nothing is released, and nothing valuable is ever at risk. The archive is searchable and retrievable (retrieval takes a free active slot).
- **D alone** gives Commons a use but doesn't remove the wall for creatures that aren't plain.
- **E** combines the archive (no forced decisions), Research (a reason to clear plain duplicates) and the opt-in filter (only for players who choose it).

**Recommendation: E.**
- No silent releases, no forced prompts, and rare animals are always kept.
- The cost is data size. A Dedicated collection reaches ~2,700 creatures by day 180 and ~5,400 a year. At ~150 bytes per creature record (ASSUMPTION), that's ~0.8 MB a year in player data. VERIFY against the current Roblox DataStore value limit and plan archive paging (a separate key) from the start.
- Proposed archive cap: **5,000**, with a friendly prompt above it. It isn't reached in the first year by the median Dedicated player.
- Storage coin upgrades stay as a coin sink for the active inventory.

## 4. Rules that apply to every option
- Nothing valuable is released or donated without an explicit player action or a setting the player turned on.
- The filter's defaults only cover plain Small to Large Commons and Uncommons. The settings screen shows exactly what it will touch.
- Every release and donation is logged, and the creature's provenance stays in the logs.
