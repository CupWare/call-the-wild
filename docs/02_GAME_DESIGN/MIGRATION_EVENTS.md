# Migration events: the signature hook

Status: **PROPOSED** (D-012 to D-015). Approved requirement: D-003. Flow diagram: [MIGRATION_FLOW](../../diagrams/MIGRATION_FLOW.md).

## The 10-second explanation (what the tutorial says)
> "A herd is coming! **Hold CALL** next to any animal to claim it. The big glowing one at the back is the **Leader**: go to the Crossing Stone and Call together. One lucky ranger wins it."

## 1. Timeline of one migration (≈ 2.5 min of action, every 5 min)
| t (s) | What happens | Player sees |
|---|---|---|
| −60 | Next herd rolled on the server | Watchtower (hub) shows the Leader's species silhouette and tier color |
| −30 | **Herd sighted** | Banner + horn sound; compass arrow to the entry gate; Followers' species icons |
| 0 | Herd enters at its habitat's Trail Gate | 6-10 Followers walk the Ring Trail at their real sizes and coats |
| 0-105 | Followers walk one loop of the Ring Trail (~1,250 studs at 12 studs/s) | Players run along, inspect (tap = quick card), Call |
| ~60 | Leader leaves the trail and walks into the hub | Leader marker, "Calling Circle opens soon" |
| 90-110 | **Calling Circle**: Leader stands at the Crossing Stone | Circle on the ground, your live chance %, Bond meter |
| 110 | Draw | Winner spotlight + server banner; losers see "+Bond" |
| 105-120 | Unclaimed Followers exit through their gate | Fade out |
| 300 | Next migration | |

## 2. Followers: everyone gets something
- Count = clamp(players + 2, 6, 10), so there are always more Followers than players.
- Tier per Follower: Common 62% · Uncommon 30% · Rare 8%. Each Follower's size, coat and trait are rolled when the herd is created, so **you can see them before claiming**.
- **Claim:** stand within 20 studs, hold Call for 3.0 s. A ring fills over the creature, visible to everyone, showing who is calling it.
- **One Follower per player per migration.** Forces a choice ("the Huge Lilypaw or the Dusk Reedwhistle?") and spreads the herd fairly.
- Contested Follower: first to finish wins; others keep the 3 s budget for another target (no penalty).
- Fairness: hold time is the same for everyone (Keen Caller trait: −0.5 s, max one). **No paid shortcut.**

## 3. The Leader: shared drama
- Tier: normal migration Rare 78% · Epic 20% · Legendary 2%. **Grand Migration** (every 8th, with a visible counter) Epic 88% · Legendary 12%.
- **Population scaling:** with P < 6 players in the server, Epic and Legendary weights are multiplied by P/6 (the rest goes to Rare). This keeps each player's expected rate the same whether solo in a private server or in a full public server, so private servers aren't a farming exploit.
- **Calling Circle:** 30-stud circle around the Crossing Stone, open 20 s. To enter, hold Call inside it for at least 5 s in total.
- **Draw:** weighted random among entrants, weight = your Bond (1.0-3.0×). Live UI: "Your chance: 23%".
- **Bond (pity):** +0.25 per Leader loss, cap 3.0×, reset to 1.0 on a win. Saved in your profile. With 6 entrants a fresh player wins ~17%; a max-Bond player ~38%. Transparent and capped.
- **Robux never changes Leader odds** (D-014).
- Winner: Leader walks to their sanctuary (a parade moment), server banner, auto-screenshot card.

## 4. Variety (anti-repetition)
| Lever | MVP? | Effect |
|---|---|---|
| Habitat rotation | yes | Herd habitat follows a shuffled bag (Meadow/Wetland/Pine Ridge), so you never get the same habitat 3× in a row |
| Day/night (20-min cycle) | yes | Night herds can include night-only species (post-MVP content) and Night Glow traits are visible |
| Grand Migration every 8th | yes | Predictable peak, ~every 40 min, extends sessions |
| Weather herds (rain = Wetland-heavy) | later | Event variety |
| Seasonal species | later | Live ops |
| Stampede Horn (paid, server-wide extra Grand) | Phase 6 | Social purchase; full odds disclosure ([MONETIZATION](../05_BUSINESS/MONETIZATION.md)) |
| Global "Titanic sighted" news | yes | Cross-server hype via MessagingService; announces claims, never locations |

## 5. Cooperate or compete?
Both, by design: **Followers** reward individual hustle (low stakes, everyone wins something). The **Leader** is a shared lottery where cooperation doesn't hurt you (more entrants reduce your odds, but Bond rewards persistence, and the Circle is a social gathering spot). We rejected:
- *Pure race for the Leader* (best ping and device wins, so mobile kids always lose).
- *Damage/attention contribution meters* (feel like combat, reward grinding and macros).
- *Team claims with shared ownership* (ownership must be individual for trading).

## 6. Anti-exploit
- Server owns the herd: herd state = (seed, path, startTime, member list). Clients render positions from the same deterministic path; the server validates every Call by recomputing the creature's position at server time and checking the player's character distance (with ~4 studs latency tolerance).
- Call is a hold: client sends `CallStart(memberId)` / `CallStop`; the server times the hold itself. Client timing is never trusted.
- Calling Circle entry is checked server-side every 0.25 s.
- AFK filter: you must have moved in the last 120 s to enter a draw (limits alt-account farming).
- Rate limit: max 4 Call requests/s per player.

## 7. Tuning knobs (in `Shared/Config/Migration.luau`)
`intervalSeconds=300, warningSeconds=30, followerMin=6, followerMax=10, followerHold=3.0, followerRange=20, leaderCircleRadius=30, circleOpenSeconds=20, minHoldToEnter=5, bondStep=0.25, bondCap=3.0, grandEvery=8, herdSpeed=12, populationScaleAt=6`.

## 8. Telemetry to judge it (see [ANALYTICS](../05_BUSINESS/ANALYTICS.md))
Join rate per migration, Follower claim time, % players claiming nothing, Circle entrants, Bond at win, session length vs migrations seen.
