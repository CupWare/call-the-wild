# Core gameplay V3.1 (Scope B, "D-plus")

**Status: PROPOSED, not approved.** It assumes the owner amends D-001 to allow non-controlled companions ([OWNER_FINAL_DECISIONS](OWNER_FINAL_DECISIONS.md) F-01). D-005 (no combat, survival, crafting or workers) stays.

The **approved** loop in [CORE_GAMEPLAY_LOOP](../../02_GAME_DESIGN/CORE_GAMEPLAY_LOOP.md) remains authoritative until then. V3's [GAMEPLAY_V3_PROPOSAL](../GAMEPLAY_V3_PROPOSAL.md) is kept as history.

## 1. Fantasy in one line
*You're a ranger at a crossroads where original wild creatures migrate. Every one you call home has its own size, coat, history and knack, and your favourite three come exploring with you.*

## 2. The loop
1. **Watch the sky:** a migration every 6 minutes, and a Grand migration at :00 and :30.
2. **Call** a Follower from the herd, or **pledge** to the Leader for a Bond-weighted shot at an Epic or Legendary.
3. **Explore** with your team between herds: Tracking trails, skill nodes, size gates, Wild Trials with friends.
4. **Home:** display creatures in your sanctuary to earn coins, expand it, see friend pairs play, keep or release.
5. **Trade** for the creature your team or Journal is missing: a verb, a size for a gate, a coat.
6. **Show off:** your lead companion, Records, a Legend site opened, a giant in your sanctuary.

## 3. What players do with creatures (no combat, no work)
| Verb | Example |
|---|---|
| **Collect** | Journal sets per species × size class × coat; Records for the biggest and smallest on the server |
| **Display** | Sanctuary spots earn coins; habitats and friend pairs make the space alive |
| **Explore with** | Team of 3: the lead follows, the pack pops in for its verb. Signatures change the world (Lily Bridge, Rockstep, Living Lantern) |
| **Open** | Size gates: Small or smaller, Large or bigger, rarer tiers, Legend sites |
| **Bond** | Kinship (cosmetic): greetings, accessory colours, a page in the creature's history that travels with it in trades |
| **Trade** | Cross-biome verb gaps, gate sizes and coats create real demand |
| **Show** | Lead companion with accessories; coat and size behaviours (a Titanic shakes the ground, a Microscopic rides on the lead) |

Each creature's **identity record** (already in the approved data model, plus V3.1 fields in [DATA_MODEL_V3_1](DATA_MODEL_V3_1.md)):
- species, size roll and class, coat, trait;
- origin (which herd, Leader, Track, Stray) and date;
- first owner, Kinship, notable moments (e.g. "opened the Elder Stone").

## 4. The schedule (UTC)
- **Slots:** a slot starts every 360 s from 00:00 UTC (slot k at k × 6 min). Slots with k mod 5 = 0 (minutes :00 and :30) are **Grand**, replacing the regular herd.
- **One herd, T = slot start:** sighting T−0:30 · pledge closes T+0:20 · herd on the ring T+0:20 · last Call start T+2:38 · claims close T+2:41 · Leader draw T+2:58.
- **Wild Trial** (PROPOSED): on non-Grand slots one biome hosts a trial from T+3:00 to T+5:00, rotating Meadow, Wetland, Pine Ridge. That fills the quiet gap before the next sighting at T+5:30.

## 5. A real 15-minute session: 14:21:00 to 14:36:00 UTC
Herds in this window:
- **14:24** (slot 144, regular)
- **14:30** (slot 145, 145 mod 5 = 0, **Grand**)
- **14:36** (slot 146, regular)

| UTC | What happens | Systems |
|---|---|---|
| **14:21:00** | Joins. Sanctuary shows the offline earnings (capped by the 12 h offline rule and the 24 h vault). Whistles the team: Clovertail (Dig, lead), Pinecub (Shove), Reedwhistle (Glow) | Sanctuary, **companion** |
| 14:21:15 | Walks to the Meadow trailhead (~12 s). Spends the day's free Tracking charge; the den's creature is rolled now | **Tracking** |
| 14:21:30 to 14:22:50 | 3 clues; at a Dig node on the way, Clovertail's Lucky Burrow turns up a four-leaf clover decor (signature). Den needs Dig, and the team has it, so the matched table applies. 3 s Call: **Dandelynx, Small (0.78×), Standard coat** | Tracking, companion |
| **14:23:30** | Sighting banner for the 14:24 herd (regular). Doesn't pledge: Bond 1.25, policy is Grand or Bond ≥ 2.0 | Migration |
| 14:24:00 | Herd released; walks from Meadow to the Ring Trail (~25 s) | |
| **14:24:20** | Herd on the ring, Calls open | |
| 14:24:45 | 3 s Call on a Follower: **Lilypaw, Normal (1.06×), Dusk coat** | Migration (Follower) |
| 14:25:10 to 14:26:30 | Friend joins the party. Their **Large Mossmoose** opens a Large-or-bigger Shove gate for both (Assist); inside: a Journal stamp and a shortcut | **Co-op** |
| 14:26:58 | Leader draw among pledgers (not this player) | |
| **14:27:00 to 14:29:00** | **Wild Trial**, Bloomhill Scatter: 4 players calm a startled herd by placing Glow lanterns and Shove-ing fallen logs. Shared cosmetic reward | Co-op |
| 14:29:05 | Back home: places Lilypaw next to Clovertail, and they nap together (**friend pair**). Storage is near full: releases a Normal Common, keeps the Small Dandelynx for a Small-or-smaller gate | **Sanctuary**, **collection decision** |
| **14:29:30** | **Grand** sighting for 14:30. Pledges to the Leader (it's a Grand) | Migration (pledge) |
| 14:30:20 | Herd on the ring. Pledged, so can't Call a Follower; watches the Leader | |
| 14:32:41 | Claims close | |
| **14:32:58** | Leader draw: loses (Bond 1.25 → 1.50). Present at the draw, so receives a leftover: **Clovertail, Large (1.31×)** | Migration (pledge loss) |
| 14:33:10 to 14:35:20 | Friend offers a **Small Barkbeak** (Sniff, which the Meadow lacks) for the Large Clovertail. Both review, accept. Kinship pages travel with the creatures | **Trade**, social |
| **14:35:30** | Sighting banner for the 14:36 herd; the preview is visible | |
| 14:36:00 | Leaves. **Not eligible** for the 14:36 herd: never pledged, and claims open only at 14:36:20 | |

**Result:** 4 creatures in 15 minutes:

| Creature | Source |
|---|---|
| Dandelynx | Track |
| Lilypaw | Follower |
| Clovertail | Pledge leftover, traded away |
| Barkbeak | Trade |

That matches the event model's Casual rate of ~3.5 herd rewards per 20 minutes plus Tracking ([size audit §5](SIZE_AND_SUPPLY_AUDIT.md#5-corrected-supply-event-model-1500-server-hours)).

**Timestamp checks:** 14:24 and 14:36 are regular (slots 144 and 146). 14:30 is Grand (slot 145). Each sighting is 30 s before its slot, and each draw is 2:58 after it.

## 6. First session (first 5 minutes)
1. Join on any slot. The Ranger gives a **Welcome Stray** (a guaranteed Common; Sniff variant if F-10 is approved).
2. The next sighting is at most 5:30 away. Until then, a 60 s guided Tracking trail with the Stray (free charge).
3. First herd: the guided Call. Display both creatures and see coins start.
4. Second herd or a Wild Trial if one is running; the Whistle and team slots unlock once 3 creatures are owned.

## 7. What is intentionally absent
Combat, health, damage, creature stats, riding, creature work or production, crafting, hunger and survival, capture items. Each either breaks D-005 or moves the game toward existing IP ([IP_DISTINCTIVENESS_V3](../IP_DISTINCTIVENESS_V3.md)).
