# Size and supply audit (V3.1)

**Status:** an audit of the PROPOSED v2/V3 size and migration rules. The size roll itself is non-negotiable #2: server-rolled, permanent, immutable. Nothing here changes that.

**Scripts:**
- [migration_model.py](../../../tools/sim/v3_1/migration_model.py) is the shared event model. The economy uses it too.
- [size_supply_audit.py](../../../tools/sim/v3_1/size_supply_audit.py) writes **its own** output to [size_supply_audit_output.txt](../../../tools/sim/v3_1/size_supply_audit_output.txt) and fails if that file is empty.

Every number below is copied from that file (seeded runs: 2027 for the Monte Carlo, 11 and 5 for the event model). Run `python tools/sim/v3_1/size_supply_audit.py` (~4 min) to reproduce it.

## 1. What was wrong in V3
| # | Problem | Effect | Fix in V3.1 |
|---|---|---|---|
| A | **Leader double counting.** size_review_v3 added the Leader on top of 10 Followers, so every herd paid 11 rewards *to the same pool*, and the Leader went to someone who also took a Follower | Supply overstated | One reward per player per herd. The Leader **replaces** that player's Follower. A herd spawns 11 creatures; whatever isn't claimed returns to the wild |
| B | **Windows mixed up** (208 s visibility used as eligibility; 178 s in another place) | "Saw it" counted as "eligible" | Five separate windows (§3); seeing the preview gives nothing |
| C | **Tracking = 1 creature per charge** | Supply overstated | An explicit trail sequence (§4); yield = use × completion |
| D | **`size_review_v3_output.txt` was committed empty** (shell redirect failed silently) | Unverifiable claims | Scripts write their own file and assert it is non-empty |
| E | "Pocket Bumbleboar 0.41×" | Wrong class | 0.41× is **Microscopic** (percentile 0.0004%); Pocket is 0.475-0.539× |

## 2. Size probabilities (exact, analytic)
`size = clamp(exp(σ·z), 0.25, 4.0)`, z ~ N(0,1), σ = 0.20 for every species (v2 proposal).

**Classes by percentile:**
| Class | Microscopic | Pocket | Tiny | Small | Normal | Large | Huge | Colossal | Titanic |
|---|---|---|---|---|---|---|---|---|---|
| Percentile | <0.01% | 0.01-0.1% | 0.1-1% | 1-15% | 15-85% | 85-99% | 99-99.9% | 99.9-99.99% | >99.99% |

**Size bands at each σ:**
| Class | σ .15 | **σ .20** | σ .25 | One in |
|---|---|---|---|---|
| Microscopic | 0.250-0.572× | **0.250-0.475×** | 0.250-0.395× | 10,000 |
| Pocket | 0.572-0.629× | **0.475-0.539×** | 0.395-0.462× | 1,111 |
| Tiny | 0.629-0.705× | **0.539-0.628×** | 0.462-0.559× | 111 |
| Small | 0.705-0.856× | **0.628-0.813×** | 0.559-0.772× | 7 |
| Normal | 0.856-1.168× | **0.813-1.230×** | 0.772-1.296× | 1.4 |
| Large | 1.168-1.418× | **1.230-1.592×** | 1.296-1.789× | 7 |
| Huge | 1.418-1.590× | **1.592-1.855×** | 1.789-2.165× | 111 |
| Colossal | 1.590-1.747× | **1.855-2.104×** | 2.165-2.534× | 1,111 |
| Titanic | 1.747-4.000× | **2.104-4.000×** | 2.534-4.000× | 10,000 |

**One-in-N at σ 0.20.** Formula: P(size ≥ x) = Φ(−ln x / σ). Any spreadsheet's `NORM.S.DIST` reproduces it.
| Size | Upper tail | Small-side mirror | Lower tail | Either tail |
|---|---|---|---|---|
| 1.5× | 1 in 47 | 0.667× | 1 in 47 | 1 in 23 |
| 2.0× | **1 in 3,782** | 0.500× | 1 in 3,782 | 1 in 1,891 |
| 2.5× | 1 in 433,130 | 0.400× | 1 in 433,130 | 1 in 216,565 |
| 2.85× | **1 in 12,227,473** (the owner's anchor) | 0.351× | 1 in 12,227,473 | 1 in 6,113,737 |
| 3.0× | 1 in 50,629,671 | 0.333× | 1 in 50,629,671 | 1 in 25,314,836 |

- **Clamp:** at σ 0.20, a roll beyond 4.0× (or below 0.25×) is 1 in 480 billion per side. The clamp is a safety rail, not a gameplay factor.
  - At σ 0.25 it becomes 1 in 68 million: still negligible.
- **Per-species variance:** V3.1 keeps a single σ for all species. σ .15 would make Titanic start at 1.75×, which looks undramatic; σ .25 makes Normal 0.77-1.30×, which crowds plot displays.
- **Decision on the distribution:** we **keep the log-normal**. It is symmetric in log space (a 2× giant is exactly as rare as a 0.5× runt), one parameter sets everything, and its tails give the 1-in-millions anchors without a special case.
  - A Pareto or "bucketed" tail would make headline sizes cheaper to reach but break the symmetry; nothing found was demonstrably better.

## 3. Migration windows (one herd, T = herd release)
| Window | Time | What it allows |
|---|---|---|
| Visibility | T−30 → T+178 | Sighting banner, herd visible, preview. **Gives no eligibility** |
| Pledge | T−30 → T+20 | Pledge to the Leader (pledgers can't claim a Follower) |
| Claim start | T+20 → T+158 | Begin the 3 s Call on a Follower (needs to be within reach: 9 s walk modelled) |
| Claim completion | → T+161 | A Call must finish before the herd leaves the ring |
| Straggler | present ≥60 s inside T+20 → T+161 and still present at T+161 | Gets one leftover (lowest value first) if they claimed nothing |
| Leader draw | T+178 | Bond-weighted among pledgers **still present**; losers get a leftover if any remain |

Players arrive at random times (Poisson, cap 8 per server; mean 6.06 present). Someone who sees the sighting and leaves before T+20 gets nothing.

## 4. Tracking, exact sequence
1. **Charges:** 1 per 12 min of play, 1 can be banked, plus 1 free per day.
2. **Start:** spending a charge at a trailhead starts a trail. The den's creature is **rolled at that moment** (tier, size, coat), so leaving and returning can't reroll it.
3. **Trail:** 3 clues (30-60 studs apart), then the den. A team member with the den's verb gets the **matched** table (C55/U35/R10 instead of C70/U25/R5). Team of 3 matches 75% of dens; a single companion 25%.
4. **Completion:** reaching the den and finishing a 3 s Call **guarantees** the creature. No failure roll.
5. **Abandoning** (leaving, timing out at 10 min) loses the creature *and* the charge.
6. **Repeats:** dens are fixed places (6 per biome, [map](MAP_REVISION.md)); contents differ each trail.
7. **Yield per charge** = share of charges used (0.80, ASSUMPTION) × share of trails completed (0.90, ASSUMPTION) = **0.72 creatures per charge**, not 1.
8. The v3 rule "1 in 5 node uses reveals a creature" is **removed**. Skill nodes give cosmetics, Journal stamps and shortcuts only, once per player per node per day. It was an untracked second supply source.

## 5. Corrected supply (event model, 1,500 server-hours)
**Per herd** (10 per hour, 20% Grand):
| Spawned | Claimed | of which Follower | Straggler | Leader | Unclaimed |
|---|---|---|---|---|---|
| 11 | **5.68** | 3.72 | 1.49 | 0.465 | 5.32 |

Conservation holds for every herd: claimed + unclaimed = 11, and there is at most one Leader.
- The Leader goes to nobody in about half of herds because no one pledged.
- **Open issue (F-07):** players may not pledge enough.
  - The modelled pledge policy is "pledge on Grand or when Bond ≥ 2.0".
  - If too few pledge, Leaders go unclaimed and Epic/Legendary supply falls.
  - The alpha must measure this.

**Per player:**
| Style (share of DAU) | Sessions/day | Herd rewards/session | Tracks/day | **Creatures/day** |
|---|---|---|---|---|
| Casual (50%) | 1 × 20 min | 3.50 | 2.6 | **6.1** |
| Regular (35%) | 2 × 30 min | 5.17 | 5.8 | **16.1** |
| Dedicated (15%) | 3 × 60 min | 10.17 | 13.7 | **44.2** |
| **Per DAU** | | | | **15.3** (herds 9.95 + Tracking 5.39) |

V3 said 17.7 per DAU per day; the corrected figure is 15.3 (−13%). The difference is mostly the Leader double count and Tracking yield.

**Rarity of what players actually own:**

| Tier | Common | Uncommon | Rare | Epic | Legendary |
|---|---|---|---|---|---|
| One in | 2.0 | 2.9 | 7.6 | 39 | 319 |

**Global supply** (ASSUMPTION: these DAU levels are scenarios, not forecasts):
| DAU | Creatures/day | Per Common species/day | Titanic Commons/month | Titanic Legendaries/month | ≥2.0× Legendaries/month | ≥2.85× of one Rare species/year |
|---|---|---|---|---|---|---|
| 1,000 | 15,341 | 2,535 | 7.6 | 0.14 | 0.38 | 0.02 |
| 10,000 | 153,406 | 25,354 | 76 | 1.4 | 3.8 | 0.2 |
| 100,000 | 1,534,059 | 253,540 | 761 | 14 | 38 | 2.0 |
| 1,000,000 | 15,340,586 | 2,535,397 | 7,606 | 144 | 381 | 20 |

What this means:
- A ≥2.85× creature of a given species is a genuine once-in-years event below 100k DAU.
- A Titanic Common is not special once DAU passes ~10k.
- So the *marketing* headline should be "Titanic Legendary" or "≥2.5×", not just "Titanic".

## 6. What one player sees
| Session | Herds visible | P(see ≥1 Huge or bigger) | P(≥1 Colossal or bigger) | P(≥1 ≥2.0×) |
|---|---|---|---|---|
| 15 min | 3.08 | 31% | 3.2% | 0.9% |
| 45 min | 8.08 | 60% | 9.2% | 2.5% |

"Seeing" includes other players' herd creatures and your own dens. A third of 15-minute sessions shows a visibly giant creature, which is the hook the size system needs.

## 7. 10 million-roll Monte Carlo check
All 9 classes match their exact shares within |z| ≤ 1.28 (worst: Small +1.28). Tails ≥1.5× and ≥2.0× agree.

For ≥2.5× and ≥2.85×, 10 million rolls expect only 23 and 0.8 hits, so **Monte Carlo cannot measure them**. The exact formula in §2 is authoritative there. Saying this plainly avoids the V3 error of quoting simulated one-in-millions numbers.

## 8. Size gates and access
See [COMPANION_SYSTEM_V3_1 §3](COMPANION_SYSTEM_V3_1.md#3-size-access-balanced-for-new-players).
- Common gates (15%): a player owns a fitting creature with 80% chance after 10 creatures, 99% after 30.
- Rare gates (1%): 63% after 100.
- Legend sites (0.1%): 63% after 1,000.

The final world gates 20% of skill nodes; the prototype's 50% is a deliberate stress test.
