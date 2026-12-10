# Prototype, revised (V3.2)

**Status: PROPOSED.** Building it needs owner approval: F-13 in [V3.1 decisions](../V3_1/OWNER_FINAL_DECISIONS.md), plus Stage 1 of the [approval plan](PRODUCTION_APPROVAL_PLAN.md). It revises [PROTOTYPE_TEST_PLAN](../V3_1/PROTOTYPE_TEST_PLAN.md); the consent, privacy and safety rules for minors there still apply in full.

## 1. What the prototype must prove
The prototype exists to test the **differentiators**, not to be a small game:

| # | Question | Kill or change signal |
|---|---|---|
| Q1 | Do players understand and enjoy a **team of 3** more than one companion? | Fewer than 60% prefer the team, or team UI errors in more than 30% of sessions |
| Q2 | Do size gates feel like fun puzzles or like locked doors? (50% gated on purpose) | More than 40% call gates frustrating; or fewer than 70% open one with help |
| Q3 | Is the herd moment exciting, and is the **pledge** choice understood? | Fewer than 70% can explain pledge vs Call after one Grand |
| Q4 | **Does randomised size create real collectible interest?** (new) | Size has no measurable effect on choices once income is hidden (§3) |
| Q5 | Can players **see** size differences? (new) | Fewer than 75% correct at Large vs Normal (§3.3) |
| Q6 | Does a 2.5× Quad-L creature work in performance and camera terms? (new) | Frame time over budget on a low-end phone, or camera clipping |

## 2. Build (unchanged from V3.1 except where marked)
| Part | Content |
|---|---|
| World | One biome (the Meadow wedge) and the ring segment beside it; greybox |
| Creatures | **5** placeholder species on 2 rigs (Quad-S, Quad-L), sizes from the real formula (σ 0.20, stored z). +1 species so the trading test has variety |
| Coats | Standard, Dusk, Gilded, Aurora (material swaps) **(new: needed for the trading test)** |
| Migration | Every 3 minutes (sped up); Follower Call, pledge and Leader (A/B: pledge every herd vs Grand only, F-07) |
| Companions | Team of 3 vs single companion (between-subjects or counterbalanced) |
| Nodes | 8 skill nodes, 4 size-gated (50%, stress test); scent posts with universal Sniff |
| Tracking | One trail; stateful charges ([TRACKING_STATE_MODEL](TRACKING_STATE_MODEL.md)) |
| Co-op | 1 Assist gate, 1 Wild Trial (Logjam) |
| Sanctuary | 6 spots, habitat matching, income counter |
| **Trading (new)** | A minimal same-server trade window (two-step confirm, no coins), plus the card with exact rarity |
| **Debug (new)** | Spawn any creature (size, coat) for test tasks; never in builds that real players keep |

**Effort:** ~**70 person-days** (V3.1: 60). The extra 10 are the trade window, coats and the experiment tooling.

## 3. The size-value experiment (new)
### 3.1 Paired choice (conjoint)
- **Task:** 20 pairs of creature cards per participant. "Which would you rather keep?"
- **Attributes,** varied by a balanced design so their effects can be separated:
  - species (5);
  - exact size, in 6 levels: 0.45×, 0.75×, 1.0×, 1.3×, 1.7×, 2.3×;
  - coat (4);
  - trait (none / Thrifty);
  - provenance ("Grand Leader" vs plain).
- **Two arms:**
  - **Income shown** on the card;
  - **income hidden**.

  If size still drives choices when income is hidden, the interest is collectible, not just economic.
- **Analysis:** a conditional logit with attribute importance and 95% CIs.
  - At 20 participants × 20 pairs = 400 choices per arm, it can detect only **large** effects (roughly a 15-20 point shift in choice share).
  - That's enough for a go/no-go, not for fine tuning.

### 3.2 Mock trading session
- **Setup:** 4-6 players get 10 real-rolled creatures each and a goal card (e.g. "make the best sanctuary" or "build the best team for these gates"). 10 minutes of free trading.
- **Recorded:** every offer, counter, acceptance and cancellation; the attributes on each side; time to agree.
- **Debrief:** "Why did you want that one?" Free answers, coded afterwards into size / coat / species / gate use / looks / income / provenance.
- **Signal:** the share of accepted trades where size was named as a reason, and whether gate-fit sizes changed hands.

### 3.3 Can players see size?
- Two creatures of the same species side by side, no UI: "Which is bigger?"
- Pairs: Normal vs Large (1.0× vs 1.3×), Large vs Huge (1.3× vs 1.7×), and Small vs Tiny.
- Viewed at herd distance (40 studs) and in the sanctuary.
- **Signal:** at least 75% correct at Normal vs Large. If lower, the visible spread is too small for σ 0.20 and the owner may revisit S1 (single σ) or add size cues (footprint size, voice pitch).

### 3.4 Showcase choice
- **Task:** 8 owned creatures (mixed rarity and income), 4 sanctuary spots. "Set up your sanctuary."
- **Recorded:** placement against an income-optimal layout. This calibrates the economy's placement policies ([economy §3](ECONOMY_SIMULATION_V3_2.md#3-display-choices-change-the-economy)).

## 4. Two kinds of result, kept apart
| | Usability prototype (this doc) | Closed alpha (later, Stage 3) |
|---|---|---|
| Players | 10-20 moderated, plus 4-6 per trading session | 300-500+ per arm, unmoderated |
| Answers | Understanding, enjoyment, attribute preferences, visual discrimination, performance | **D1, D7**, session length, sessions per day, companion use, trades, releases, pledge rate |
| **Can't answer** | **Retention or revenue.** Stated preference ("I'd play this") doesn't predict D1 | Long-term D28+ and monetisation at scale |
| Report as | Task success rates and preference shares with CIs; quotes; problem list | Retention with CIs; never single numbers |

**Sample sizes (for the alpha):**
- D1 ≈ 30% is measured to ±4.5 points at n = 400.
- Detecting 30% vs 40% between two variants needs ~360 per arm; 30% vs 35% needs ~1,380.

## 5. Running it
- Recruiting, consent (parental consent for under-18s), privacy (no PII, Roblox IDs hashed) and safety (two adults or recording, no private voice) as in [PROTOTYPE_TEST_PLAN §4](../V3_1/PROTOTYPE_TEST_PLAN.md#4-testing-with-minors-consent-privacy-safety).
- The trading session uses only prototype creatures, which are wiped. No real value is exchanged, and no Robux or real items are involved.
- **Output:** one report with Q1-Q6 answered against the signals above. The owner decides Gate 1 from it.
