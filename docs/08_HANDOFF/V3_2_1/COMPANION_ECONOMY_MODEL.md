# Companion economy model (V3.2.1)

> **Corrected in V3.2.2** ([FINAL_CONSISTENCY_REPORT](../V3_2_2/FINAL_CONSISTENCY_REPORT.md)): this model auto-picked the 3 rarest creatures from the whole collection and forced them onto display. V3.2.2 picks the team from creatures already on display, pins it until the player changes it, and compares four selection strategies. The text below is kept as the V3.2.1 record.

**Status: PROPOSED.** Companions need the D-001 amendment ([A-01](CONSOLIDATED_OWNER_APPROVALS.md)). V3.2 simulated only the old V3 rule (the team leaves its spots and earns nothing). This doc models the intended D-plus rule, **Out Exploring** (V3.1 rule R1).
- Code: `Player.place / advance / check` in [economy.py](../../../tools/sim/v3_2_1/economy.py).
- Output: [economy_output.txt](../../../tools/sim/v3_2_1/economy_output.txt), freshly generated with 100 paired runs per style.

## 1. The rule, as a state model
| State | Where the creature is | Its sanctuary spot | Earns | Grows | Can be traded or donated |
|---|---|---|---|---|---|
| **Home** | Its spot | Occupied | Yes | Yes (while displayed) | Trade: yes. Donate: only plain duplicates, never the species' best |
| **Out Exploring** (on the team) | With the player (lead visible, 2 pack) | **Still occupied**, showing an "Out exploring" marker | **Yes, its normal income** | Yes (recommended, §3) | **No** (send it home first) |
| **Stored / archived** | Storage or archive | None | No | No | Yes |

**Invariants** (each asserted in every simulated run):
1. A team has at most 3 creatures, all owned by the player. A creature is on at most one team, and only one team exists.
2. Every Out Exploring creature is inside the displayed set. Its spot is never reused, and it never loses income.
3. Displayed creatures ≤ spots. The team creates no extra capacity.
4. Income is recomputed from scratch at every check and must equal the running rate, so every displayed creature counts exactly once (no duplicate or missing earning).
5. Attributes (z, coat, trait, mint record) never change on the team.
6. Growth never exceeds the time the creature has been owned (and displayed).

## 2. What it costs
Team choice is an ASSUMPTION: players take their **3 rarest** creatures (by collectible index) exploring. Paired income ratio vs no team (mean ± 95% CI):

| Rule | Casual d30 | Regular d30 | Dedicated d30 | Regular d180 |
|---|---|---|---|---|
| No team (V3.2 baseline) | 1.000 | 1.000 | 1.000 | 1.000 |
| **Out Exploring** (team keeps spots and earns) | 0.968 ± 0.004 | 0.978 ± 0.006 | 0.968 ± 0.005 | 0.986 ± 0.003 |
| V3 rule (team leaves spots, earns nothing) | 0.946 ± 0.013 | 0.943 ± 0.013 | 0.982 ± 0.006 | 0.982 ± 0.005 |

**Reading:**
- Out Exploring costs 2-3%, and only because the rarest creatures aren't always the best earners, so they take spots a pure earner would have used.
- A player who takes their best earners exploring loses nothing.
- The V3 rule costs up to 6% early on, and it punishes players for using their favourites. That's why it was replaced.

## 3. Growth while exploring
| Option | Economics (simulated) | Player experience | Complexity |
|---|---|---|---|
| **A. Keeps growing** | Identical to the other two (ratios equal to 3 decimals). 100% of team members are Elders by day 30 | "Taking it out doesn't hold it back": no reason to leave favourites at home | None: one rule for every displayed creature |
| B. Growth paused while out | Identical. Exploration is ≤ 1-3 h a day against ~21 h at home, so the pause barely moves maturity | Feels like a penalty for playing with your creature | A special case in the growth clock |
| C. Income grows, looks paused | Identical | Confusing: the card says Elder but it looks Young | Two clocks per creature |

**Recommendation: A, keeps growing (owner decision A-10).** The options don't differ economically, and A is the only one that never discourages taking a favourite out. This stays true with growth ×3 or ×6 ([GROWTH_PROGRESSION_REVIEW](GROWTH_PROGRESSION_REVIEW.md)), because the time out remains a small share of the day.

## 4. What the player sees
- The sanctuary spot keeps a soft outline with "Out exploring with you", plus the creature's live income ticking.
- The team panel shows the 3 creatures with their size and verbs. Swapping one in or out takes 2 taps; a swapped-in creature must already be on display.
- A creature on the team can't be traded, donated or archived. The prompt says "Send it home first", and nothing happens silently.
