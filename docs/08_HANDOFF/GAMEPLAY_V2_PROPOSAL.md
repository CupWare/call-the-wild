# Gameplay v2 proposal: "Herds and Tracks"

**Status: PROPOSED** (direction C in [GAME_DIRECTION_COMPARISON](GAME_DIRECTION_COMPARISON.md)). Nothing here replaces an existing doc until the owner approves it ([OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md)). Finding IDs (R-xx) refer to [INDEPENDENT_REVIEW_V2](INDEPENDENT_REVIEW_V2.md).

## 1. Improved core loop
**v1:** Spot → Call → Own → Display → Earn → Upgrade → Trade → Spot rarer.

**v2:** **Gather → Choose → Call → Own → Show → Earn → Track → Gather.**

```mermaid
flowchart LR
  H[Herd sighted<br/>everyone gathers] --> C{Choose}
  C -->|best Follower| F[Call it · 3 s]
  C -->|escort Leader| T[Earn Trust]
  F --> O[Own a one-of-a-kind creature]
  T --> D[Leader draw<br/>Bond × Trust]
  D -->|win| O
  D -->|lose| B[+Bond] --> H
  O --> S[Show: sanctuary, showcase,<br/>Pocket Pal, records]
  S --> E[Earn coins · grow Elders]
  E --> U[Upgrade · decorate]
  O --> X[Trade / wishlist]
  E --> K[Between herds: Track in a biome<br/>conditions: time, weather, place]
  K --> O
  K --> H
```

Each step and its purpose. Every mechanic has to earn its place:
| Step | Purpose | New in v2? |
|---|---|---|
| Gather | Shared moment; social proof; the reason servers feel alive | Kept (D-003) |
| **Choose** | Real decision: grab the best Follower before others, or escort the Leader for Trust | **New** (fixes R-04) |
| Call | Simple, fair, mobile-friendly action (hold 3 s) | Kept, with a contest window (R-02) |
| Own | Permanent identity: size, coat, trait, provenance | Kept |
| Show | Status: showcase, records, **Pocket Pal**, exact "1 in N" | Extended (R-18) |
| Earn | Passive progress; reason to come back | Kept, v2 economy ([ECONOMY_REVIEW_V2](ECONOMY_REVIEW_V2.md)) |
| **Track** | Self-directed play between herds; learnable conditions give months of discovery | **New** (fixes R-17) |

Loop qualities checked: understood immediately (hold Call, follow tracks), exciting (reveals, draws), repeatable (herd clock), social (gather, trade, Leader), easy to develop (reuses the generator, wedges and UI), expandable (species, conditions, clue types).

## 2. A complete 15-minute session (returning player, phone, day 9)
| Time | What happens | Why it matters |
|---|---|---|
| 0:00 | Joins. Welcome-back card: "Your sanctuary earned 186,000 coins; Mossmoose became an Elder." Banner: "Herd in 2:10 · **Grand Migration at :30** (in 11 min) · Weather: rain until :20". | Return payoff, the next two goals and today's conditions in one screen |
| 0:20 | Buys spot 19 (afforded from offline income). Places the new Elder at the gate showcase. | Progress in 20 s |
| 0:40 | Rain favours Wetland. Taps the Field Journal: "Tidewing feathers have been seen near Lily Falls in the rain." Walks to the Wetland (21 s). | Condition knowledge and a goal |
| 1:10 | Finds a clue (reed snapped, a webbed print). Follows 3 clues; 25 s later a **Lilypaw, 1.31× Large, Dusk coat** is resting by the falls. Holds Call 3 s. Hers. | Personal discovery; 1 of 2 banked charges used |
| 2:10 | Herd sighted. Preview shows 10 Followers: one **Huge Reedwhistle (1.71×)**, a Gilded Pinecub; the Leader is a **Sunstag (Epic)**. | The choice starts |
| 2:40 | Herd enters. She decides to escort the Sunstag (her Bond is 1.75) rather than race for the Huge Reedwhistle. Walks beside the Leader, earning Trust (the meter fills over 30 s). | Decision with a cost |
| 3:20 | Herd grazes at the East stop. She calls the Gilded Pinecub (another player already holds the Reedwhistle; the ring shows his name). | Fair contest, visible to all |
| 5:00 | Calling Circle: 6 rangers. Her chance shows **31%** (Bond 1.75 × Trust 2.0). She loses. Bond → 2.0. The winner's Sunstag parades past her plot. | Near-miss and pity; the social moment |
| 5:30 | Visits the winner's sanctuary, presses Admire, sends a trade request: her spare Dusk Lilypaw for his Huge Bumbleboar. It's on her wishlist; the card says "Wanted by 4 rangers here". | Trading driven by wanting, not only rarity |
| 6:30 | Trade: the compare screen shows recent trade medians for both sides (Lilypaw Large Dusk ~1.1M; Bumbleboar Huge ~0.9M). No warning. Both confirm. | Honest value tools |
| 8:00 | Second herd (no Leader decision this time: she races for a Pocket Clovertail, 0.53×). Puts it on her shoulder as a **Pocket Pal**. | Tiny creatures have a use |
| 9:30 | A track charge refilled. Tracks in Pine Ridge as dusk falls; finds a plain Barkbeak (Normal). Releases it for coins (storage at 142/150). | Variety; storage choices |
| 11:00 | Buys habitat level 9 (+10%). | Goal reached |
| 11:30 | Grand Migration at :30, shared by every server (global clock). 8 rangers; the Leader is a **Grovehorn**. She escorts it, Trust full, Bond 2.0: chance 38%. A stranger wins. Server banner + cross-server news "Grovehorn 1.63× Huge called by Ty". | Peak event, predictable, worth timing a session for |
| 14:00 | Claims a Follower from the Grand herd; a Rare Dandelynx. Checks the Records Board: her Pinecub is #3 Gilded on the server. Leaves with "Tidewing hint: rain at night" for tomorrow. | Leaves with a reason to return |

## 3. Migration v2: exact rules
### 3.1 Schedule
| Item | v1 | **v2** | Why |
|---|---|---|---|
| Regular herd | every 5 min, per-server clock | **every 6 min** (test 5-7) | Leaves room for Tracking between herds; more events don't automatically mean better retention |
| Grand Migration | every 8th herd, per server | **On a global clock: :00 and :30 (UTC-aligned)**, replacing the regular herd at that slot | Predictable "appointment" across all servers; cross-server hype; easy to plan a session around |
| Herds per hour | 12 | 10 (8 regular + 2 Grand) | |
| Warning | 30 s | 30 s, with preview cards for all members | |
| Weather | none | Clear / Rain / Fog, rotates every 10 min, 20-min forecast at the Watchtower | Feeds Tracking conditions |

### 3.2 Herd timeline (regular and Grand)
| t (s) | Event |
|---|---|
| −30 | Sighted: banner, horn, preview cards (10 Followers + Leader with sizes, coats, traits) |
| 0-20 | Herd walks the lane from its habitat gate to the Ring Trail |
| 20-161 | One loop of the Ring Trail at **12 studs/s** (105 s), with **4 grazing stops of 9 s** (at the N, E, S, W spokes). Every plot gate is ≤ 140 studs (~9 s on foot) from a stop. Claims allowed at any time. Leader walks at the back of the herd. |
| 161-178 | Leader peels off to the Crossing Stone; unclaimed Followers start to exit |
| 178-193 | **Calling Circle** open 15 s; entry needs ≥ 5 s inside |
| 193 | Draw, parade, banners |
| 195 | **Straggler delivery** (see 3.3) |
| 360 | Next herd sighted (Grand slots at :00/:30) |

### 3.3 Followers and the guarantee (fixes R-01)
- **Always 10 Followers** = server cap (8) + 2, fixed at creation and independent of population.
- **One Follower per player per herd.**
- **Claim:** within 20 studs (server distance check with a 6-stud tolerance), hold Call 3.0 s, timed on the server.
- **Contest window (fixes R-02):** if another player starts calling the same Follower within **1.0 s** of the first `CallStart` the server received, all of them enter a contest. Whoever completes the 3 s hold enters the random resolution at completion (equal chance). After 1.0 s the Follower is **locked** to the caller(s) and others can't start; the ring shows "Being called by Maya". If the caller stops or walks out of range, the lock releases immediately.
- **Straggler guarantee:** at herd exit, every **eligible** player with no Follower from this herd gets one of the unclaimed Followers, delivered to their sanctuary. The lowest tier goes first, then random among equals.
  - Eligible = present for ≥ 60 s of the herd and moved in the last 120 s.
  - There are always ≥ 2 unclaimed, because 10 ≥ 8 + 2.
  - Stragglers don't count as a choice, so there's still a reason to go and pick.
- Storage full: the claim is blocked with a prompt; a Straggler is not delivered and the player is told so.

### 3.4 The Leader (fixes R-04)
- **Tier odds:** regular Rare 78 / Epic 20 / Legendary 2; Grand Epic 88 / Legendary 12. With P < 6 players, Epic and Legendary weights × P/6 (unchanged from v1).
- **Trust:** during the herd loop, being within 25 studs of the Leader earns 1 Trust per 5 s, measured on the server, **cap 6** (30 s of escorting). It resets after each draw.
- **Draw weight** = Bond (1.0-3.0) × (1 + Trust/6), so 1.0 to 6.0. Shown live as "Your chance: 31%".
- **Bond:** +0.25 per loss, cap 3.0, reset on a win (unchanged).
- **The decision:** escorting means not racing for the best Follower first (the Leader walks at the back). This is a timing and attention choice, not a skill, ping or device test.
- **No Robux effect** on Trust, Bond or odds (D-014).

### 3.5 Server population handling
| Players | Followers | Leader | Notes |
|---|---|---|---|
| 1 (private) | 10 (claim 1) | E/L weights × 1/6 | Same expected Leader rate per player as a full server; no farming edge |
| 2-5 | 10 | × P/6 | |
| 6-8 | 10 | full weights | |
| Players join mid-herd | can claim if they arrive before t = 140 | can enter the Circle | Straggler only if present ≥ 60 s |

### 3.6 Anti-exploit
- The herd is deterministic (seed, path, start time). The server validates every Call against the creature's position at server time.
- Holds and Trust are timed only on the server. Clients send `CallStart(memberId)` and `CallStop`, rate-limited to 4/s.
- The Circle is checked every 0.25 s on the server. AFK filter: moved ≥ 10 studs in the last 120 s.
- Trust counts only when the character is on the ground and not seated or anchored.
- Alt accounts: one Follower per account per herd; trading eligibility (rank 5, 1 h played, account age 7 days, quiz) limits funnelling to a main account.
- Contest resolution uses the server RNG; results are logged with the herd seed for audit.

### 3.7 Edge cases
| Case | Rule |
|---|---|
| Player leaves mid-hold | Hold cancels; lock releases |
| Two holds complete on the same tick (contest) | Random resolution among contestants |
| Leader winner leaves before the parade | Creature granted and saved; parade skipped |
| Server shuts down mid-herd | Completed claims are saved in `BindToClose`; open holds cancel; no partial grants |
| Storage full | Claim blocked (prompt); no Straggler; message explains |
| Grand slot during a server restart | The Grand runs at the next clock slot only; no catch-up stacking |
| Daylight-saving / time zones | Clock is UTC-based; the UI shows local time |

### 3.8 Test criteria (greybox, CTW-0013)
1. Simulated players at 50 ms vs 300 ms RTT, contesting the same Follower 1,000 times: win-rate difference ≤ 5 percentage points.
2. Eligible players who get nothing in a herd: **0%** (Straggler) across 500 simulated herds at 1-8 players with random join times.
3. Median time from herd entry to a first claim ≤ 45 s on a 2021-class phone.
4. Circle participation ≥ 70% of present players; share of players who escort the Leader between 20% and 80% (a real choice, not a dominant strategy).
5. Playtest survey: "the Leader draw felt fair" ≥ 4/5.

## 4. Tracking (new; the between-herd activity)
| Rule | Value | Purpose |
|---|---|---|
| Where | The existing biome wedges (Meadow N, Wetland E, Pine Ridge S), 8 clue nodes each | Gives the planned biomes a gameplay purpose without a bigger map |
| Charges | 1 per 6 min, max 2 banked; the first track each day is free and doesn't use a charge | Bounds supply; no energy-refill sales |
| A track | 3-4 clues 30-50 studs apart → a resting creature, visible only to you | Short (30-60 s), personal, readable on a phone |
| Claim | Hold Call 3 s (same verb as herds) | One verb in the whole game |
| What you find | Common 70 / Uncommon 25 / Rare 5 at launch; **no Epic/Legendary from tracks** | Top-tier scarcity stays in the shared herd |
| Conditions | Time (day/dusk/night), weather (clear/rain/fog), place (biome + micro-site) shift **species and coat** weights within the table | Learnable knowledge for months; content updates add conditions |
| Never | Size distribution changes (D-002); paid tracking speed; tracks in private servers that differ from public | Integrity and fairness |
| Field Journal hints | "Barkbeak tracks are seen at night" unlock when you claim related species | Guides younger players; gives completion goals |
| Later (not launch) | **Big Tracks**: rare co-op clues needing 2+ rangers, each gets an encounter | Add only if telemetry shows Tracking is used |

Supply effect: up to about 10 track creatures/h on top of about 10 herd creatures/h (v1: 12/h). The economy v2 simulation covers herds only; re-simulating with tracks is task T-02 ([OWNER_DECISIONS_V2](OWNER_DECISIONS_V2.md#3-first-10-tasks-after-approval)).

## 5. First 30 seconds (fixes R-16)
- New player: a **Welcome Stray** (Common, normal size roll) waits 20 studs from spawn. "Hold CALL to befriend it." Owned in under 30 s.
- Then: "Herd in 1:40, follow the tracks while you wait" → tutorial track in the Meadow → place both creatures → first herd.
- Returning player: the welcome-back card puts the next herd timer, the Grand clock and today's weather on one screen.

## 6. Size presentation and uses
Math and sims are in [ECONOMY_REVIEW_V2 §1](ECONOMY_REVIEW_V2.md#1-size-system-review). Proposed presentation:
- **One σ = 0.20 for every launch species** (R-07). One rule: "2× is 1 in 3,782 for every species; 2.85× is 1 in 12.2 million."
- **Exact rarity from the stored roll** (`z`, R-06): "Bigger than 99.993% of Clovertails · 1 in 14,000".
- **In the herd:** Large+ members get a size badge over their head; the biggest in the herd wears a small crown icon; Huge+ have deeper footstep sounds, a larger shadow and a dust puff per step (one particle burst, no ambient VFX).
- **Pocket Pal (R-18):** Pocket and Microscopic creatures can ride on your shoulder. While carried it is not displayed, so it earns nothing: a real choice between income and showing off. The creature is cosmetic display, never playable.
- **Records:** per species, largest and smallest, server and global, with exact sizes.
- **Kids-first wording:** class name and color first ("COLOSSAL"); the number under "More".

## 7. Inspection card and trade comparison (fixes R-09)
**Card, simple view (default for everyone):**
```
[portrait with a ranger silhouette for scale]
CLOVERTAIL ★ Common          [LARGE badge] [GILDED badge]
1.31× · bigger than 91% of Clovertails
Wanted by 4 rangers here
[More ▾]
```
**More:**
```
Size 1.312×  ·  1 in 11 Clovertails are this big or bigger
Coat Gilded  ·  1 in 400
Trait none
Rarity: 1 in 24,000 spawns   (species from all sources × size × coat × trait; illustrative)
Recent trades (7 days): 9 · median 2.3M coins (or "Not enough trades yet")
Called by Maya · Grand Migration · 2 Mar 2027 · 3 owners
```
- **"1 in N spawns"** = P(species, from the generator's real source mix: Followers, Leaders, Grand, Tracks, by catalog version) × P(size at least this far from 1.00× in the same direction; 1 for Normal) × P(coat) × P(trait or none). Size, coat and trait are rolled independently, so the product is exact. It is labelled "spawns" because players choose what they claim, so claimed creatures are not a random sample.
- **Desirability is shown, not invented:** wishlist counts ("Wanted by N rangers here", server-scoped) and trade-log medians are both real data.
- **Trade compare:** side-by-side cards. Totals use trade-log medians per species × size class × coat when there are ≥ 5 trades in 7 days; otherwise rarity bands (Common … Legendary-like). Warn (hold to confirm, never block) when one side's estimate is under one third of the other. **Never sum "1 in N".**

## 8. Art pipeline and giant presentation
Current direction kept: low poly, flat-shaded, chunky (D-025).
- **Rigs:** 3 shared rigs (Quad-S, Quad-L, Bird) + 1 shared clip set per rig (idle, walk, graze, call-response, happy, sleep). Species = body mesh skinned to the rig + attachments (ears, antlers, tails), with proportions set by bone scale. New species cost only the mesh and attachments.
- **Sheets vs rigs:** the Lilypaw and Pinecub sheets stand upright (bipedal pose). Redraw them four-legged so they fit Quad-S, or accept a fourth rig (not recommended for MVP).
- **Triangle budget:** ≤ 1,500 (D-025). Leo's traced-pets kit aims at 3k-8k for hero pets; use its **filler route (500-1,000 tris)** and the kit's sheet format for our creatures.
- **Coats** = palette swaps (one palette texture). Gilded/Aurora add one SurfaceAppearance or shader effect.
- **Giants that look special without heavy VFX:**
  1. Scale-aware motion: walk rate ∝ 1/√size (already in ANIMATION_GUIDELINES), plus a heavier body bob and a delayed head follow for Huge+.
  2. Footstep layer: deeper pitch, a dust puff per step and a bigger contact shadow for Huge+.
  3. **Size-tier attachments:** Colossal and Titanic grow one extra cosmetic detail per species (e.g. flowers in a Clovertail's ears, moss on a Ridgehorn's back). Pocket/Microscopic get an extra fluff tuft. One mesh per species per extreme: cheap, and visible at 60 studs.
  4. Camera: the inspection camera frames the creature with a ranger silhouette for scale; showcase pedestals scale with size class.
  5. Low poly helps: flat facets and palette colours hold up at 3× scale with no texture blur.
- **Mobile:** displayed creatures beyond the streaming radius freeze on an idle pose; LOD1 ≤ 400 tris beyond 150 studs; at most 40 fully animated creatures on screen.

## 9. Map v2 (small changes only)
Keep the Ring Trail core ([MAP_AND_WORLD_DESIGN](../02_GAME_DESIGN/MAP_AND_WORLD_DESIGN.md), D-018); no expansion of the footprint (about 1,090 studs across).
| Change | Purpose |
|---|---|
| 4 **grazing stops** on the Ring Trail at the N/E/S/W spokes | Claim fairness for every plot |
| **8 clue nodes per biome wedge** (r 400-540), around landmarks (Bloomhill, Lily Falls, Lookout Rock) | Tracking; gives each wedge a purpose |
| **Watchtower** shows the weather forecast and the next Leader | Exploration reward + planning |
| **Campfire** beside the Trading Post | Social gathering spot between herds |
| Dunes (W) stays locked; it opens with update 1 alongside its conditions | Anticipation; expansion without rebuilding |

Distances stay as in the map doc: hub → biome gate ~21 s, plot → ring ~3 s, plot gate → nearest grazing stop ≤ ~9 s. The existing [ART-17](../../assets/concepts/ART-17_map_topdown.png) concept and [MAP_TOPDOWN.svg](../../diagrams/MAP_TOPDOWN.svg) remain valid; the SVG only gains the stops and clue nodes after approval.
