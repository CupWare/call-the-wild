# Social systems

Status: **PROPOSED**. Constraint: many players have chat limited or off (age checks [S10][S11]), so **every social system works without chat**.

| System | What | Why | MVP? |
|---|---|---|---|
| Shared migrations | Whole server sees the herd and the Leader draw | Core shared moment | yes |
| Server banners | "Maya won a **Colossal Dusk Sunstag**!" | Social proof, envy, aspiration | yes |
| Global news ticker | Titanic/Microscopic claims and Aurora coats across all servers (MessagingService, throttled) | Makes the game feel alive; "it can happen" | yes |
| Inspection card share | Big, screenshot-ready card (name, size class, percentile, coat, trait, original claimer, date) | Organic marketing on social media | yes |
| Sanctuary visits + Admire | Walk in, Admire once per day | Status, light positive interaction | yes |
| Showcase spot | One featured creature at the gate with nameplate | Show off without menus | yes |
| Records Board (hub) | Largest and smallest per species: server top 3, global top 10 | Status, chase goals | yes (global via OrderedDataStore) |
| Trading | See [TRADING](TRADING_SYSTEM.md) | Value + relationships | yes |
| Emotes | Wave, cheer, point, clap (Roblox default + 2 custom) | Non-chat expression | yes |
| Friends join | Roblox default join; friends' plots marked | Play together | yes |
| Field Journal leaderboard | Completion % | Collector status | later |
| Clubs/guilds | Shared goals | High cost, unproven need | no (re-evaluate post-launch) |

## Server banner rules
- Announce wins (Leader, Huge+, Gilded+), never losses.
- Max 1 banner per 5 s, queued; Leader wins take priority.
- Global ticker: only Titanic, Microscopic, Aurora or Legendary + Colossal or better. Throttle to ≤ 1 message per server per 30 s.
