# Gameplay v3 proposal: "walk with your one-of-a-kind creature"

> **V3.1 corrections (2026-12-10):** the session below uses timestamps that aren't on the 6-minute UTC schedule, and its "Pocket Bumbleboar (0.41×)" is **Microscopic**. The corrected session is in [CORE_GAMEPLAY_V3_1](V3_1/CORE_GAMEPLAY_V3_1.md). Kept unchanged otherwise as the record.

**Status: PROPOSED** (direction D-scoped in [GAME_DIRECTION_COMPARISON_V3](GAME_DIRECTION_COMPARISON_V3.md)). This builds on [GAMEPLAY_V2_PROPOSAL](GAMEPLAY_V2_PROPOSAL.md), which stays as the record. It also corrects three v2 rules: the schedule, the contest window and Leader Trust. It needs D-001 amended (OD3-01). No game code.

## 1. Core loop
**Gather → Choose → Call → Own → Walk with it → Discover → Show → Earn → Gather**

```mermaid
flowchart LR
  H[Herd sighted<br/>shared, every 6 min] --> C{Choose at sighting}
  C -->|Follow| F[Call a Follower · 3 s]
  C -->|Pledge| P[Leader draw by Bond<br/>lose → leftover Follower + Bond]
  F --> O[Own a one-of-a-kind creature<br/>permanent size, coat, trait]
  P --> O
  O --> W[Whistle it out as your companion]
  W --> T[Track & use its Field Skill<br/>size-gated nodes, hidden finds]
  T --> O
  W --> X[Wild Trials · co-op]
  O --> S[Show: sanctuary, records,<br/>companion cosmetics, Kinship]
  S --> E[Earn coins · upgrade sanctuary]
  O --> R[Trade / wishlist]
  E --> H
```

What each step adds for each audience:
| Step | Grow a Garden / Steal-style players | Pokémon / Palworld players |
|---|---|---|
| Gather / Choose / Call | A shared rare-drop moment | "A wild one appeared, and everyone saw it" |
| Own | Rare sizes, coats, mutations to trade | A *specific* individual that is yours |
| Walk with it | Show-off in every server | **The companion fantasy** |
| Discover | — | Exploration, secrets, "only my Pocket Digger can get in" |
| Show / Earn / Upgrade | **The passive economy** | Base pride |
| Trade | **The core social economy** | Collecting the set |

## 2. A 15-minute session (returning player, phone, day 12)
| Time | What happens |
|---|---|
| 0:00 | Joins. Card: "Your sanctuary earned 2.1M coins · Next herd in 2:40 · **Grand Migration at :30** (in 9 min) · Fog in Pine Ridge." |
| 0:20 | At the gate she Whistles out her **Pocket Bumbleboar (0.41×, Dig)**. It trots beside her; other players see it. |
| 0:40 | Walks to Pine Ridge. Her Bumbleboar's Knack snorts: a buried cache within 15 studs. She uses Dig: a cosmetic pinecone lantern. |
| 1:30 | Starts a track (her banked charge). The second clue leads to a **Pocket-only burrow**. Her companion Digs in; a sleeping **Reedwhistle, Dusk coat** is inside. She holds Call for 3 s. Hers. |
| 2:40 | Herd sighted. Preview: 10 Followers (one Huge Pinecub), Leader = Mossmoose (Rare). Her Bond is 1.5. She **Follows** this time (she wants the Pinecub). |
| 3:10 | Herd enters the ring. She and another player both start calling the Pinecub within 1 s: a contest, both "Calling…". At +4 s it resolves at random. She wins. |
| 6:10 | Next herd. Ordinary Leader; she Follows and gets an Uncommon. |
| 8:00 | A **Wild Trial** starts (fog, a lost herd calf): 5 rangers, companions Glow the path, two Shovers clear a fallen log. Done in 90 s; everyone gets a Journal stamp. |
| 9:30 | Releases two duplicate Commons; buys habitat level 12. |
| 11:30 | **Grand Migration** (:30). Leader = Grovehorn (Legendary). Bond 1.5 → she **Pledges**, so she won't pick a Follower this herd. |
| 14:30 | Draw: she loses (Bond → 1.75) and gets a leftover Common Follower. The winner's Grovehorn parades past. She checks the Records Board: her Pocket Bumbleboar is the smallest on the server. Leaves with a wishlist entry, "Colossal Shover", for the Old Gate in Lily Falls. |

## 3. Migration schedule, clarified (fixes the v2 timeline)
v2 said "interval 360 s, sighting t = −30, next sighting t = 360". That makes the next *movement* start at 390, so sighting-to-sighting was 390 s in practice. v3 defines one clock:

- **Slot times** are UTC multiples of 360 s: :00, :06, :12 … :54. That is **exactly 10 slots per hour**, the same on every server, including private servers.
- **Grand slots** are the slots whose UTC time is a multiple of 1,800 s (:00 and :30). A Grand **replaces** the regular herd in that slot. It never adds one. That gives **8 regular + 2 Grand = 10 herds per hour.**
- Per slot T:

| Time | Event |
|---|---|
| T − 30 | Sighting: preview cards (10 Followers + Leader); **Pledge window opens** |
| T | Herd starts moving from the gate |
| T + 20 | Enters the Ring Trail; **Pledge window closes** |
| T + 20 → T + 161 | Loop at 12 studs/s with 4 grazing stops × 9 s; Follower calls allowed |
| T + 140 | Last moment a late joiner can become eligible |
| T + 161 → T + 178 | Leader leaves for the Crossing Stone; unclaimed Followers leave |
| T + 178 | **Leader draw** among pledgers |
| T + 193 | Straggler deliveries |
| T + 330 | Next sighting (= next slot − 30). **Sighting-to-sighting = movement-to-movement = 360 s.** |

- The free gap between herds is T + 193 → T + 330 = **137 s**, which is the time for Tracking and Wild Trials.
- A server that starts mid-cycle waits for the next slot (at most 6 min); the Welcome Stray covers new players. Missed slots are never "caught up".

## 4. Claim contest, exact rules (fixes the v2 gap)
For a Follower F:
1. The first `CallStart(F)` the server receives at time t₀ opens the contest window.
2. Any other eligible player whose `CallStart(F)` arrives at **t ≤ t₀ + 1.0 s** joins. After t₀ + 1.0 s nobody can start on F; the ring shows "Being called by …".
3. Each contestant must hold for 3.0 s from **their own** start. The last possible completion is t₀ + 1.0 + 3.0 = **t₀ + 4.0 s**.
4. **Resolution happens at t₀ + 4.0 s** (or earlier, as soon as every contestant has either completed or dropped). The winner is drawn at random among those who completed. So nobody who joined in time can lose for having started later.
5. A contestant who releases, moves beyond 20 (+6) studs or leaves is dropped. If all drop, F unlocks at once.
6. Losers' calls end with "Maya called it!" and they can immediately call another Follower. A grazing stop or Straggler delivery means no one leaves empty-handed.

Test: 1,000 simulated contests at 50 ms vs 300 ms RTT; win rates must differ by at most 5 percentage points.

## 5. Leader: Trust replaced by Pledge
**Is v2 Trust a real choice? No.**
- In v2 the Leader walks at the back of the same herd. Earning full Trust takes 30 s of the 141 s loop, and the 4 grazing stops hold every Follower still.
- So a player can escort the Leader for 30 s and then still call a Follower, and the Straggler guarantee pays out a Follower anyway.
- Trust was a free bonus for anyone paying attention, not a decision.

**v3 Pledge:**
- During the Pledge window (T − 30 → T + 20, with the preview cards visible) a player can **Pledge to the Leader**, using a button or by standing at the Crossing Stone.
- **Pledgers cannot call Followers in that herd.**
- At T + 178 the Leader is drawn among pledgers, weighted by **Bond** (1.0-3.0, +0.25 per loss, reset on a win).
- Pledgers who lose receive **the lowest-value leftover Followers** (Straggler rule) plus Bond.
- If nobody pledges, the Leader leaves. That is a visible "it got away" moment and teaches the mechanic.
- E/L tier weights × P/6 below 6 players (unchanged), so private servers can't farm.

**Evidence the choice is meaningful** ([economy_review_v3.py](../../tools/sim/economy_review_v3.py)):
- With 35% of other players pledging, the player pledged on 22% of herds (Grand or Bond ≥ 2).
- Average income value: Pledging 4.0 coins/s per creature (Leader wins plus poor leftovers) vs Following 2.3/s.
- Pledging pays on average *in the situations a sensible player picks it*, and it costs the Follower pick every time.
- It is self-balancing: the more players pledge, the lower each pledger's chance.
- Whether it *feels* like a choice is a playtest question (target: 20-60% of players pledge on Grand herds).

## 6. Exploration with a companion
- **Tracking** (v2), retuned by the v3 supply simulation:
  - 1 charge per 12 min, **max 1 banked**, plus a free first track each day.
  - Common 70 / Uncommon 25 / Rare 5; never Epic or Legendary.
  - Conditions change species and coat odds, **never size**.
- **Skill nodes:** 8 per biome wedge, placed along tracks and landmarks. Verb nodes are Dig (burrows, caches), Shove (logs, boulders), Glow (hollows) and Sniff (clue pulses). About 20% of nodes have a **size window** ([companion doc §3](CREATURE_COMPANION_SYSTEM_V3.md#3-randomized-size-valuable-never-simply-bigger-is-better)).
- **Hidden encounters:** about 1 in 5 skill-node uses with a matching verb reveals a resting creature. It comes from the same Tracking table, uses a charge, and is personal.
- **Wild Trials** (co-op): 1-2 types at launch, triggered by weather. They need 2+ rangers with different verbs. The reward is cosmetic plus a Journal stamp (no creature supply, to protect the economy).
- The map footprint is unchanged (about 1,090 studs). The wedges finally get a purpose and a reason to bring a *particular* creature.

## 7. Sanctuary economy (v3)
- Income: v2 constants (base 1/2/4/8/15; flat size, coat and trait multipliers).
- Display spots 6 → 24, plus 4 per content zone (5 zones → 44).
- Habitat levels up to 20 (+10% each).
- Companions out of the sanctuary earn nothing.
- **Offline: 30% for 12 h for everyone** (replaces the paid Long Rest; see [MONETIZATION_REVIEW_V3](MONETIZATION_REVIEW_V3.md)).
- **Sanctuary Vault:** passive income pauses while banked coins ≥ 24 h of income. Trades and releases still pay out. This bounds hoarding without relying on cosmetics: without it, the no-cosmetics worst case reaches 313-686 h of income by day 180.
- Zones arrive with content updates and cost about 8 h of a typical player's income at release.
- Simulation results and assumptions: [ECONOMY_SIMULATION_AUDIT_V3](ECONOMY_SIMULATION_AUDIT_V3.md).

## 8. Size: still the star
- Collectible value: exact "1 in N", records, class badges, both extremes wanted.
- Companion utility: access, not power (size gates).
- Presence: giant footsteps and shadow, Pocket Pal shoulder ride, Colossal and Titanic attachments.
- **Never** a combat stat, never changed by Kinship or growth (D-002).

## 9. Development cost and complexity
All ASSUMPTIONS (person-days, one experienced Roblox dev + one 3D artist):
| Scope | Dev-days | Art-days | Notes |
|---|---|---|---|
| A (v1 plan) | ~95 | ~60 | Baseline |
| + v2 Tracking, schedule, Pledge, Straggler | +12-18 | +6 | |
| **+ v3 companions (D-scoped)**: follow AI, 4 skill verbs, skill nodes and size gates, Kinship, companion cosmetics, 1-2 Wild Trials | **+35-50** | **+20** | Verbs are animations on 3 shared rigs |
| Full D / C: tactical combat | +120-200 | +60-100 | Abilities with numbers, AI, balance, hit validation, VFX, per-rig attacks |

**D-scoped total ≈ 140-165 dev-days + ~85 art-days to launch**, versus about 95 + 60 for A.

## 10. First playable prototype (proves the riskiest assumption)
**The question it answers:** *does walking with your own one-of-a-kind creature and using its size-gated skill make players stay and return, on top of the shared herd?*

| In scope (greybox, 2-3 weeks of one dev) | Out of scope |
|---|---|
| One ring segment + one biome wedge (Meadow) | Economy beyond a coin counter; trading; monetization |
| 3 species on the Quad-S rig (Dig, Shove, Sniff), random sizes (σ 0.20) | Art beyond greybox and placeholder creatures |
| Herd every 6 min on the UTC clock; Pledge; contest window; Straggler | Grand on the global clock (use every 5th slot) |
| Whistle a companion; follow; 8 skill nodes (2 Pocket-only, 2 Colossal-only) | Wild Trials (paper-test only) |
| Tracking: 1 charge / 12 min; 6 clue nodes | Data persistence beyond a session (mocked) |
| Telemetry: session length, skill uses, pledge rate, idle time | Mobile performance tuning |

- **Test:** 10-20 players aged 9-16 (with consent), 3 sessions each, half with companions **off** (A/B).
- **Success criteria:**
  - Companion group's median session ≥ 25% longer than the no-companion group.
  - "Would come back tomorrow" ≥ 4/5.
  - ≥ 60% use a size-gated node.
  - Contest fairness test passes.
- **If it fails:** fall back to A + Tracking (v2).
