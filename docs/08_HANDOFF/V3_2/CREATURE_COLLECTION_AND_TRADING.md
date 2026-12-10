# Creature collection and trading (V3.2)

**Status: PROPOSED.** Companions still need the D-001 amendment ([F-01](../V3_1/OWNER_FINAL_DECISIONS.md)); D-005 (no combat, survival, crafting or workers) stays in force.
- Code: [trading.py](../../../tools/sim/v3_2/trading.py).
- Output: [trading_output.txt](../../../tools/sim/v3_2/trading_output.txt).
- Supply: [supply.py](../../../tools/sim/v3_2/supply.py), the same supply the economy uses.

## 1. The 12 species: does each one earn its place?
Every species needs a clear identity, a readable silhouette, a useful verb, a signature, a cosmetic behaviour of its own, and a reason to be collected. Silhouettes follow the approved low-poly kit style ([D-025](../../00_FOUNDATION/DECISION_LOG.md)) and the [concept sheets](../../04_UX_AND_ART/CONCEPT_GALLERY.md).

| Species | Tier | Silhouette hook (reads at 40 studs) | Verb | Signature (world, party or sanctuary; never stats) | Unique cosmetic behaviour | Why collect it |
|---|---|---|---|---|---|---|
| Clovertail | Common | Round body, two tall clover-leaf ears | **Dig** | *Lucky Burrow*: Dig nodes sometimes give a four-leaf clover decor | Ears flick into a heart shape when it greets you | The cheapest Dig companion; giant and tiny ones look comic. The best "size showcase" Common |
| Bumbleboar | Uncommon | Barrel body, stubby wings | Sniff+ | *Truffle Snout*: reveals buried Journal lore pages | Wings buzz uselessly when excited | Lore collectors; Meadow Sniff specialist |
| Dandelynx | Rare | Lynx with a puffball mane | Sniff+ | *Seed Drift*: seeds drift toward the next clue of any party member's trail | Sheds glowing seeds when happy; Elders leave a seed trail | Best Tracking companion; the mane looks spectacular at Huge+ |
| Sunstag | Epic | Deer with sunflower-disc antlers | **Glow** | *Sunrise Bloom*: lights every Glow node within 40 studs for the party | Antler flowers open at dawn and close at dusk (server time) | The party-utility star; a status lead |
| Reedwhistle | Common | Long-legged wader, reed crest | **Glow** | *Firefly Crest*: at night draws fireflies; photographing them earns stamps | Whistles back when another bird calls | The cheapest Glow; night photographers |
| Lilypaw | Uncommon | Otter with a flat lily-pad tail | **Dig** | *Lily Bridge*: lily-pad walkway at water nodes (60 s, party) | Floats on its back in sanctuary water | Wetland shortcuts; very "cute" trade bait |
| Mossmoose | Rare | Heavy moose, fern beard | **Shove** | *Moss Mend*: shoved logs become moss bridges for the party | Moss slowly grows on its sanctuary spot | Bridges and the cosiest sanctuary look |
| Tidewing | Epic | Crane with ribbon wing-tips | **Glow** | *Rain Ribbon*: in rain, reveals one extra den on the party map | Water ribbons trail in rain | Weather hunters; elegant flyover |
| Pinecub | Common | Bear cub with a cone-scale back | **Shove** | *Cone Stash*: a cone at home grows into a decorative mini-pine in 24 h | Curls into a ball to nap | The cheapest Shove; a sanctuary that grows |
| Barkbeak | Uncommon | Owl-woodpecker, bark plumage | Sniff+ | *Hollow Knock*: at night reveals tree-hollow caches | Head tilts 90° at sounds | Night caches; Pine Ridge Sniff |
| Ridgehorn | Rare | Goat with spiral stone horns | **Shove** | *Rockstep*: boulders become steps on marked cliffs | Horn-clack echo off cliffs | The cliff shortcut; rugged look |
| Grovehorn | Legendary | Elk whose antlers are a small living tree | **Glow** | *Living Lantern*: once a day lights the Crossing Stone lantern; everyone gets a stamp, and the owner is named | Flowers bloom along its path; birds land in its antlers | The headline: server-wide recognition |

### The missing Common Sniff: resolved
| Option | Effect | Verdict |
|---|---|---|
| A. The Welcome Stray is a Sniff variant (V3.1 suggestion) | Adds a 13th visual variant and a special-case species | Works, but it's a special case |
| **B. Sniff becomes a universal basic action** (every companion can follow scent clues). Sniff species (Bumbleboar, Dandelynx, Barkbeak) get **Sniff+**: the matched den table, clues visible through walls, and their signature | Gate verbs become **Dig, Shove, Glow, each with a Common** (Clovertail, Pinecub, Reedwhistle). A team of 3 can cover all three gate verbs | **Recommended** |
| C. Swap Clovertail ↔ Bumbleboar verbs | Moves the gap to Dig | Doesn't fix it |
| D. A 13th Common species | Art, rig and animation cost for one gap | Too expensive for the problem |

**With B:**
- The map's Sniff nodes become **scent posts**: anyone can use them, and Sniff+ species find an extra cache.
- Sniff species keep their value through Tracking quality and their signatures, not through gating.
- **Biome trade gaps stay** for the gate verbs:
  - The Meadow has no native Shove.
  - Pine Ridge has no native Dig.
  - The Wetland has all three gate verbs, but no Sniff+ species.

## 2. One companion, a team of 3, or three followers
The V3.1 comparison ([COMPANION_SYSTEM_V3_1 §1](../V3_1/COMPANION_SYSTEM_V3_1.md#1-one-companion-a-team-or-several-followers)) still holds. V3.2 adds two reasons for the **team of 3 (1 visible lead + 2 pack)**:
1. **It matches the verb set exactly.** Three gate verbs and three slots means a full team *can* open everything, but only with the right sizes. Every trip asks "which three, at which sizes?" That is the team-building decision, without stats.
2. **It creates demand for specific individuals,** not just species: "a Small-or-smaller Digger and a Large-or-bigger Shover". That is what makes size trade-relevant ([§4](#4-what-makes-an-individual-valuable)).

**Costs stay close to one companion**, because pack members only appear for their 3-5 s action: 8 visible followers per server, not 24.

The three-visible option stays rejected for mobile performance and crowding. Revisit only if the prototype shows players feel the pack is "invisible".

## 3. Co-operative encounters without combat
Each encounter uses verbs and sizes, takes 1-4 players, and pays cosmetics, Journal stamps, Bond or a small creature chance. **No damage, no health bars, no enemies.**

| Encounter | What players do | Verbs | Excitement source | Cost |
|---|---|---|---|---|
| Wild Trial: Logjam (V3.1) | Clear a river jam in the right order before the water rises | Shove, Dig | A timer; water VFX | S |
| Wild Trial: Bloomhill Scatter (V3.1) | Calm a startled herd with lanterns and blocked paths | Glow, Shove | Herd panic → calm | M |
| **Ancient Visit** (weekly, from V3.1 scope B) | A huge ancient creature wanders through; parties guide it with Glow lanterns and cleared paths. Every player who helped gets a stamp; the Ancient leaves a Legend-site cosmetic | All | Scale and a server-wide event | L (VFX + one giant rig) |
| **Lost Calf** | A young creature is lost; Sniff+ creatures follow faint trails, the party splits up | Sniff, Glow | A search race; finding it gives a shared Bond boost | S |
| **Stampede Shepherding** | During a Grand, a spooked group heads for the wrong gate; parties block and steer it with companions | Shove, Glow | Stakes: success adds 2 extra Followers to that herd | M |
| **Night Bloom Chain** | At night, Glow nodes across a biome must be lit within 90 s by different players | Glow | Coordination; the biome lights up | S |
| **Size Relay** | A gate chain needs Small, then Large, then Tiny companions in turn; players hand over the lead by swapping in place | Any + size | Size variety pays off socially | S |

**Recommended for launch:** Logjam, Bloomhill Scatter, Lost Calf, Night Bloom, and one Ancient Visit. Stampede Shepherding after launch (it touches the Follower supply model, so re-simulate first).

## 4. What makes an individual valuable
**Three separate things:**

| | Meaning | Who sets it | Shown in game |
|---|---|---|---|
| **Statistical rarity** | How unlikely the roll was: the 1 in N from tier × exact size × coat × trait | The server, exactly ([SIZE_RARITY_FINAL](SIZE_RARITY_FINAL.md)) | Yes: the rarity score |
| **Player demand** | How many players want it now: verb, gate fit, looks, Journal gaps, status, events | Players | Indirectly: wishlists, trade requests, price ticker |
| **Economic price** | What it actually trades for | The market | Later: a per-species ticker from the trade log |

**A rare creature isn't automatically valuable.** A 1-in-50,000 Small Uncommon with an unpopular look may trade for less than a 1-in-4 Large Clovertail that opens a popular Shove gate. The game shows rarity honestly; it never shows a "value". That avoids implied prices and gambling-like framing.

**Value axes:**

| Axis | Drives demand because… | Design support |
|---|---|---|
| Exact size | Records, visible giants and runts, gate fit | Exact "1 in N"; Records board per species |
| Coat (Dusk / Gilded / Aurora) | Visible at distance; screenshots | Coat behaviours (Gilded glint, Aurora shimmer trail) |
| Trait | Thrifty and Herdmate change income; Night Glow is a visual flex; Keen Caller is functional | Trait badge; Herdmate rewards sanctuary layout |
| Species | Verb, signature, biome gaps, looks | Biome verb gaps (§1); signatures |
| Growth stage | Elders earn ×1.25 and carry the Elder cosmetic | Growth survives trades |
| **Provenance** | "Original claimer", "Grand Leader 2027-03-02", "helped open the Elder Stone", launch week | Immutable origin fields plus up to 8 notable moments |
| **Trade history** | "1 owner since birth" vs "traded 14 times"; famous previous owners | Trade log: show the number of owners and the first owner |
| **Collection completion** | Journal cells: 12 species × 9 size classes × 4 coats = 432 | Journal rewards per row (species), column (class) and coat set |

## 5. Supply facts that shape demand (100,000 DAU scenario; not a forecast)
Per species per month:

| | Huge+ | Colossal+ | Titanic | ≥ 2.5× | Gilded | Aurora | Huge+ and Gilded+ |
|---|---|---|---|---|---|---|---|
| A Common species (e.g. Clovertail) | 74,835 | 7,484 | 748 | **17** | 18,709 | 1,871 | 206 |
| Grovehorn (Legendary) | 1,745 | 175 | 17 | **0.4** | 436 | 44 | 5 |

At 1,000 DAU divide by 100; at 1,000,000 DAU multiply by 10 (tables in the output file).

**Can a player reach a goal alone?** Chance of owning at least one from their own claims:

| Goal | Casual, day 30 | Casual, day 180 | Regular, day 30 | Regular, day 180 | Dedicated, day 180 |
|---|---|---|---|---|---|
| Any Legendary | 45% | 97% | **83%** | 100% | 100% |
| Huge+ of a given Common species | 25% | 82% | 54% | 99% | 100% |
| Huge+ of a given Rare species | 9% | 44% | 24% | 81% | 99% |
| Gilded of a given Uncommon species | 4% | 21% | 10% | 45% | 81% |
| Aurora (any) | 4% | 22% | 11% | 49% | 86% |
| Titanic of a given Common species | 0% | 2% | 1% | 5% | 13% |
| Huge+ Grovehorn | 1% | 3% | 2% | 10% | 28% |

What this means:
1. **"A Legendary" won't be scarce.** At 1 in 252 creatures, most Regular players own one within a month.
   - That's a strong early hook (D1/D7), but a plain Legendary will trade cheaply.
   - Long-term value lives in **Legendary variants**: size, coat, trait and provenance.
   - **Owner decision [B-03](PRODUCTION_APPROVAL_PLAN.md#6-owner-decisions-for-v32):** keep 1 in 252 (hook), or halve the Legendary share of Grand Leaders (12% → 6%) to keep "I own a Grovehorn" special. The simulation can rerun either.
2. **Trade demand comes from the gap between what a player can get and what they want.**
   - Specific coat + species combinations, Titanics, Huge+ Rares and Legendary variants are mostly unreachable alone. That's where trading happens.
   - Gate-fit sizes (15% Small/Large) are reachable alone, which is intended: no progression needs a trade.
3. **Server scale changes what is special.** At 1M DAU, 7,500 Titanic Clovertails a month are created; only ≥ 2.5× (173 a month) stays headline-worthy. Exact rarity keeps the hierarchy meaningful at every scale.

## 6. Will Commons flood the market?
**Yes.** About half of all claims are Commons: 2.8 / 7.7 / 22.5 per day for Casual / Regular / Dedicated. A Regular player gets 231 a month, against 108 Common Journal cells.

Plain Commons will trade at roughly zero, as in every comparable game. That's acceptable **if** Commons still have uses. Levers, in order of cost:

| Lever | Effect | Cost |
|---|---|---|
| Commons are the **cheapest gate-verb companions** (§1, option B) | New players use them; size-fit Commons get traded | Free (already designed) |
| **Journal Mastery consumes creatures**: each Mastery rank needs N creatures of that species *registered* (released with a Journal stamp) as well as coins (proposed: 5 / 10 / 20 / 40 / 80) | Turns the surplus into progress; an endgame creature sink as well as a coin sink | S: needs a re-run of the economy with this sink (not yet simulated) |
| Opt-in auto-release filter | Removes surplus without touching anything valuable ([economy §4](ECONOMY_SIMULATION_V3_2.md#4-storage-a-b-c-compared)) | S |
| Friend pairs and Elder cosmetics | A plain Common still has a sanctuary role | Already designed |
| Seasonal coats (deferred in PERKS) | Dated Commons become collectibles | M; later |

## 7. Example trades that should happen
| # | Offer → for | Why both sides agree |
|---|---|---|
| 1 | Pine Ridge player's **Large Pinecub (Shove)** → Meadow player's **Small Lilypaw (Dig)** | Each lacks the other biome's gate verb at the size their gates need |
| 2 | **Normal Grovehorn** + coins → **Huge Dusk Sunstag** | The Grovehorn owner wants a showier lead; the other wants their first Legendary for the Journal |
| 3 | **Three Huge Commons** → **one Gilded Dandelynx** | Bulk-for-quality. The seller completes three Journal size cells; the buyer wants a visible lead |
| 4 | **Elder Mossmoose (1 owner, Grand Leader origin)** → **Adult Mossmoose, Large, Thrifty** | Provenance and Elder cosmetic vs income trait: two kinds of player |
| 5 | **Microscopic Reedwhistle (1 in 160k)** → **Aurora Clovertail** | Record-hunter vs coat collector; both "1 in big N", wanted by different people |
| 6 | Night Glow Barkbeak → Keen Caller Lilypaw | Night photographer vs herd racer: trait demand, not rarity |

## 8. Market health rules
- **Lopsided warning** uses the exact log-rarity per side (existing rule, now with exact size).
- **Provenance and owner count** on every card; trade history for the last 50 trades.
- **Price ticker** per species and class from the trade log (post-launch, v1 plan). Never an official "value".
- **Coin burn** of 5% on coins in trades (existing), same-server only (D-017 PROPOSED).
- **Watch at alpha:**
  - Commons' share of trades;
  - the median rarity ratio per trade;
  - Legendary prices after week 2;
  - the share of trades involving a gate-fit size.
