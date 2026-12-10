# Bosses and world events V4 (PROPOSED)

## 1. Three categories
| | Elite wild encounter | World boss | Ancient Guardian |
|---|---|---|---|
| What | One strong individual (usually Huge+ or Tiny−, 3× health) in a marked den | Server-wide event in a biome arena (e.g. the **Meadow Colossus**, an original moss-backed giant boar-beetle) | A unique landmark creature (Lily Falls, Lookout Rock) |
| Players | 1-3 | Everyone on the server (up to 8) | 3-8, a co-op group |
| Frequency | Dens refresh every ~20 min | Every ~45 min per server, announced 2 min ahead | Spawns on a server schedule every ~90 min; no lockout |
| Phases | 1 (3 attack patterns) | 3 readable phases | 3-4 phases + environment mechanics (Shove pillars, Glow a dark cave, Small companions through a vent) |
| Capture | Yes: cap 60% | No (it's a spectacle); drops Apex materials and cosmetics | **Yes**, under the rules in §2; cap 35% |
| Rewards | Azure materials (Elite cores), better odds of rare size/trait spawns in that den | Contribution chest: Apex materials, trophies, cosmetics | Guaranteed contribution chest + Ancient material share + capture chance |

## 2. Shared capture: four rules compared (simulated, [output §5](../../tools/sim/v4/v4_balance_output.txt))
8 players, 2,000 fights per rule. "Eligible" means the player dealt ≥ 5% of the damage and is alive in the window.

| Rule | Captures per fight | Top-damage player's share | Lowest eligible player's share | Share won by 2 spam-clickers (fair = 25%) |
|---|---|---|---|---|
| A. Race: first success wins | 1.00 | 12% | 12% | **50%** |
| **B. Window:** each eligible player gets 1 attempt, random order; the first success wins | 0.93 | 13% | 14% | 26% |
| C. Personal: each eligible player rolls their own copy | 0.85 (rises with group size) | 13% | 13% | 25% |
| D. Contribution lottery: one capture weighted by damage | 0.86 | 16% | 8% | 23% |

**Recommendation: B for Guardians (owner decision V4-07).**
- When the Guardian hits 10% health it enters a **20 s capture window**.
- Each eligible player gets **one** attempt, with their own relic and odds. The server orders the attempts randomly, and the first success binds the one Guardian.
- **Everyone else gets the guaranteed contribution chest**, and failed attempts refund 50% of the relic's materials.
- Why B: race rewards spam (50% to clickers); personal copies inflate supply as groups grow; a damage lottery shuts out healers and small-companion players.

**Elites:** the normal 30 s capture priority applies (the tagger and their party).

## 3. Not a chore
- No daily or weekly lockouts, no mandatory boss quests, no streak rewards for bosses.
- Rewards are the same whenever you join; a weekly first-clear bonus chest is cosmetic only.
- Bosses add **materials and prestige**; they're never the only source of a species.
- Guardians are capturable but rare (~0.9 per fight); their **wild-spawn cousins** exist as Legendary species in the normal biome tables.

## 4. Migration events (D-003, APPROVED, kept)
- Herds still loop the Ring Trail every ~6 minutes.
- Under V4 their Followers are **Docile/Curious wild creatures**. Each player may **calm-capture one per herd** at +50% odds (Field Relics welcome).
- The Leader draw stays as designed.
- Migration stays the most social, peaceful acquisition moment and keeps the signature hook (owner decision V4-05).
