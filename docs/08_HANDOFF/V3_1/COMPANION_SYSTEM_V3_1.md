# Companion system V3.1

**Status: PROPOSED, not approved.** This requires the owner to amend **D-001** (APPROVED and in force: creatures are collectibles, not playable characters, fighters or workers). Even if amended, creatures here are:
- **never controlled by the player** (not playable);
- **never assigned work** (no production);
- **never fighting** (D-005 stays in force).

This revises [CREATURE_COMPANION_SYSTEM_V3](../CREATURE_COMPANION_SYSTEM_V3.md), which is kept as the record.

**Corrections to V3:**
- V3's ability table had three wrong tiers: Bumbleboar is Uncommon, Reedwhistle and Pinecub are Common ([CREATURE_SYSTEM](../../02_GAME_DESIGN/CREATURE_SYSTEM.md)).
- V3 covered only 7 of the 12 species.
- V3's "Pocket Bumbleboar (0.41×)" was wrong: at σ 0.20 Pocket is 0.475-0.541×, so 0.41× is **Microscopic**.

## 1. One companion, a team, or several followers?
| | A. One visible companion | **B. Expedition team of 3** (1 visible lead + 2 pack) | C. Three visible followers |
|---|---|---|---|
| Player appeal | Good: "my creature with me" | **High**: team building, "I brought the right crew", the lead still shows off | Highest at first glance (a parade) |
| UI complexity | Low (1 slot) | Medium (3 slots, swap lead, verb icons) | Medium |
| Mobile performance | Best: 8 followers per server | **Same as A**: pack members appear only for their 3-5 s skill animation, then return to the "pack" (a small badge on the lead) | Risky: 24 pathing, animated followers per server, plus crowding at nodes and the herd |
| Animation | Follow + verbs | Follow + verbs + 1 "pop in / pop out" per rig (3 clips) | Follow + verbs + group pathing and avoidance |
| Collection value | Medium: one favourite | **High**: you want verb coverage, sizes for gates, signature combos | High, but mostly visual |
| Team composition | None | **Yes**: 4 verbs × size tiers × signatures | Yes |
| Trading demand | Medium | **High** ("need a Small Digger and a Large Shover for Pine Ridge") | Medium-high |
| Dev cost | Low | Medium (+8-12 dev-days over A) | High (+20-30 dev-days; performance work) |

**Recommendation: B.**
- It delivers most of C's appeal (a team, synergy, choice) at almost A's runtime cost.
- It is the main lever for the Palworld audience's "my creatures are useful" fantasy, without workers or combat.

**Team rules:**
- You choose your team at the sanctuary gate with the **Whistle**: the creatures walk out to you. No item, no throwing.
- Swapping the visible lead works anywhere and takes 2 s.
- Changing team members is only possible at the sanctuary gate or the Ranger Station, so team choice matters before a trip.

## 2. What creatures do (full list)
| System | Design | Commercial value | Launch? |
|---|---|---|---|
| Follow | The lead walks beside you (6-10 studs), catches up off-screen beyond 60 studs | Core fantasy, show-off | Yes |
| **Field verbs** (4) | Sniff, Dig, Shove, Glow at skill nodes; any team member with the verb can do it | Exploration and discovery | Yes |
| **Signature abilities** (12) | One per species (§5): environmental, social or sanctuary effects, never stats | **Reason to want a specific species** | Yes |
| Size gates | 3 tiers (§3) | Size has a use, not just a number | Yes |
| Hidden discoveries | Dens at trail ends (Tracking), caches at nodes, Legend sites | Learnable world | Yes |
| Unique behaviours | Species idle quirks; **coat behaviours** (Aurora shimmer trail, Gilded glint on Glow); **size behaviours** (Titanic ground shake, Microscopic hop-ride on the lead) | Rare creatures are *visibly* rare | Yes (VFX budget) |
| Co-op abilities | **Assist**: a party member's companion opens a gate for everyone. **Combo nodes**: need two different verbs at once (Glow + Dig) | Social play | Yes |
| Sanctuary interactions | **Friend pairs** (two species nap or play together when displayed side by side); signatures that change the home (Pinecub grows a mini-pine) | Screenshots, a reason to visit | Yes |
| Companion customisation | Accessories per rig (bandanas, lanterns, flower crowns), trails, whistle sounds | Main cosmetic revenue line | Yes |
| Kinship | Per creature, cosmetic only: unlocks greeting emotes, accessory colours and a Journal page; **stays with the creature in trades** | Provenance value, attachment | Yes |
| Combat, riding, work, crafting | — | — | **No** (D-005; IP) |

## 3. Size access, balanced for new players
At σ 0.20 the class shares are:

| Class group | Share |
|---|---|
| Microscopic + Pocket | 0.1% |
| Tiny | 0.9% |
| Small | 14% |
| Normal | 70% |
| Large | 14% |
| Huge | 0.9% |
| Colossal + Titanic | 0.1% |

Gating content on the extremes alone would lock almost everyone out, so V3.1 uses **three gate tiers**:

| Gate tier | Size rule | Share of creatures | Share of skill nodes | What's inside |
|---|---|---|---|---|
| Common gate | **Small or smaller** / **Large or bigger** | 15% / 15% | ~13% (6 of 45) | Shortcuts, cosmetic caches, Journal stamps; dens behind them roll the "matched" table |
| Rare gate | **Tiny or smaller** / **Huge or bigger** | 1% / 1% | ~7% (3 of 45) | Rare-coat-weighted cosmetic caches, records page |
| Legend site | **Pocket or smaller** / **Colossal or bigger** | 0.1% / 0.1% | 2 sites in the world | A server-wide moment: a banner, a Records entry, an exclusive cosmetic. No creature, no progression |

How many creatures a player needs before owning one that fits ([size_supply_audit_output.txt](../../../tools/sim/v3_1/size_supply_audit_output.txt) §3):
| Gate | After 10 creatures | 30 | 100 | 300 | 1,000 |
|---|---|---|---|---|---|
| Small or smaller (15%) | 80% | 99% | 100% | 100% | 100% |
| Tiny or smaller (1%) | 10% | 26% | 63% | 95% | 100% |
| Pocket or smaller (0.1%) | 1% | 3% | 10% | 26% | 63% |

A casual player claims about 6 creatures a day ([economy](ECONOMY_FINAL_AUDIT.md)). So:
- Common gates open within days.
- Rare gates open within weeks.
- Legend sites are a long-term goal or a trade target, which is the point.

**Accessibility rules:**
1. **No progression behind gates.** Every species, coat and zone can be obtained without opening one.
2. **Assist:** anyone in your party whose companion fits can open the gate for the party (up to 4).
3. Gates are always visible and say what they need ("Needs a Small or smaller Digger"). That turns into a wishlist entry and a trade request.

**Prototype vs final ratio:**
- The prototype gates **4 of 8 nodes (50%) on purpose**, as a stress test: if players hate gates at 50%, we learn it fast.
- The final game gates **20%** of skill nodes, plus 2 Legend sites.

## 4. Rig and animation plan (3 shared rigs)
| Rig | Species | Verb clips | Signature clips |
|---|---|---|---|
| Quad-S | Clovertail, Bumbleboar, Dandelynx, Lilypaw, Pinecub | Sniff, Dig, Shove (3) | 5 (mostly VFX over a shared "perform" clip) |
| Quad-L | Sunstag, Mossmoose, Ridgehorn, Grovehorn | Shove, Glow (2) | 4 |
| Bird | Reedwhistle, Tidewing, Barkbeak | Sniff, Glow (2) | 3 |

**Total: 7 verb clips, 3 pop-in/out clips, 12 signature performances, 3 follow/idle sets.** Reusing clips per rig is what keeps Scope B affordable.

## 5. Ability mapping for all 12 MVP species
Design rules:
- Every verb has at least one **Common** species, so new players can use every verb type early.
- Each biome's native species **lack one verb**, which creates cross-biome trading.
- Signatures change the world, the party or the sanctuary, **never numbers like income or odds**.

| Species | Tier | Habitat | Rig | Verb | Signature ability | Knack (passive, cosmetic or info) |
|---|---|---|---|---|---|---|
| Clovertail | Common | Meadow | Quad-S | **Dig** | *Lucky Burrow*: after a Dig, sometimes turns up a four-leaf clover decor piece | Leaves a clover trail |
| Bumbleboar | Uncommon | Meadow | Quad-S | **Sniff** | *Truffle Snout*: its Sniff pulse also marks buried Journal lore pages | Snorts near caches within 15 studs |
| Dandelynx | Rare | Meadow | Quad-S | **Sniff** | *Seed Drift*: shakes its mane; seeds drift toward the next clue of any party member's active trail | Seeds float off when it's happy |
| Sunstag | Epic | Meadow | Quad-L | **Glow** | *Sunrise Bloom*: a wide Glow that lights every Glow node in 40 studs for the whole party at once | Antler flowers open at dawn |
| Reedwhistle | Common | Wetland | Bird | **Glow** | *Firefly Crest*: at night its crest draws fireflies; photographing them earns Journal stamps | Whistles back at other birds |
| Lilypaw | Uncommon | Wetland | Quad-S | **Dig** | *Lily Bridge*: at water-edge nodes it floats a lily-pad walkway (shortcut, 60 s, party) | Tail-flick splash |
| Mossmoose | Rare | Wetland | Quad-L | **Shove** | *Moss Mend*: logs it shoves become moss bridges that stay for the party for 60 s | Moss grows where it naps (sanctuary) |
| Tidewing | Epic | Wetland | Bird | **Glow** | *Rain Ribbon*: in rain, reveals one extra den on the party's map (doesn't add charges) | Water ribbons in rain |
| Pinecub | Common | Pine Ridge | Quad-S | **Shove** | *Cone Stash*: buries a cone at your sanctuary; it grows into a decorative mini-pine after 24 h | Carries a pinecone |
| Barkbeak | Uncommon | Pine Ridge | Bird | **Sniff** | *Hollow Knock*: at night, knocking trees reveals tree-hollow caches and owl stamps | Head-tilt at sounds |
| Ridgehorn | Rare | Pine Ridge | Quad-L | **Shove** | *Rockstep*: shoves boulders into steps on marked cliffs (shortcut path) | Hoof-clack echo |
| Grovehorn | Legendary | Pine Ridge | Quad-L | **Glow** | *Living Lantern*: once a day lights the Crossing Stone lantern; everyone in the server gets a stamp, and the owner is named | Flowers bloom along its path |

**Verb coverage by biome** (natives only):
| Biome | Has | Missing (trade for it) |
|---|---|---|
| Meadow | Dig, Sniff, Glow | Shove |
| Wetland | Glow, Dig, Shove | Sniff |
| Pine Ridge | Shove, Sniff, Glow | Dig |

**Verb counts:** Sniff 3 · Dig 2 · Shove 3 · Glow 4. Each verb has a Common: Dig = Clovertail, Shove = Pinecub, Glow = Reedwhistle; Sniff's cheapest is Bumbleboar (Uncommon).
- *Open issue:* Sniff has no Common.
- Option 1: accept it. Sniff mainly helps Tracking, which works without it, at a lower matched rate.
- Option 2: make the Welcome Stray a Sniff species variant. This is an owner decision (F-10).

## 6. Companion income rule (economy integrity)
V3 said a creature out as a companion is not displayed and earns nothing. The V3.1 model ([economy §4](ECONOMY_FINAL_AUDIT.md#4-companion-opportunity-cost)) shows the cost, comparing a team that earns nothing against one that keeps earning:

| Team choice | Income lost, day 7 | Income lost, day 180 |
|---|---|---|
| Your 3 best earners (usually your rarest and showiest) | **−22% to −28%** | −5% to −11% |
| Lowest displayed, from storage, or chosen for verbs | 0-7% | ~0% |

That rule **punishes taking your best creatures out**, which is exactly the show-off moment the feature exists for. Players would learn to bring junk.

**V3.1 rule, "Out exploring":** team members keep their sanctuary spot and keep earning; the spot shows an "out exploring" sign with footprints.
- Income is identical with or without a team, so nothing can be exploited and nothing discourages the feature.
- A visitor who sees the empty spot knows to look for that creature on its owner.
