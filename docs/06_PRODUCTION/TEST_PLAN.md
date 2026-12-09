# Test plan

Status: **PROPOSED**. Strategy: [TESTING_STRATEGY](../03_TECHNICAL/TESTING_STRATEGY.md).

## Smoke test (every release, ~10 min, 2 clients)
1. Join both clients; profiles load; coins correct.
2. Wait for/force a migration (admin command); both see herd in sync.
3. Claim one Follower each; contest one; only one winner.
4. Enter Circle with both; draw happens; Bond updates on loser.
5. Place creature; income ticks; rejoin, then data persists and offline income applies.
6. Trade one creature + coins; receipt shows; history updated; 5% burn applied.
7. Buy a spot; coins deducted once.

## Feature test matrix (MVP)
| Area | Key cases |
|---|---|
| Size | Stored fields never change; card values = stored values; compare view |
| Migration | 1 player, 8 players, player leaves mid-hold, claim at range edge, AFK entrant excluded, Grand every 8th, population scaling |
| Sanctuary | Max spots, habitat match bonus, storage full blocks claims with prompt |
| Growth | Offline growth, Young/Adult/Elder income, trade keeps stage |
| Trading | All scam scenarios (swap after ready, add junk, coin change), lopsided warning, ineligible user, paid-origin gating, chaos test |
| Purchases | Receipt replay, server shutdown during grant |
| Progression | Rank unlocks, daily reset at UTC midnight, streak step-back |
| UI | Phone 812×375, tablet, PC; reduced motion; large UI scale |

## Bug severity
P0 data loss/dupe/exploit/crash · P1 blocks a core loop · P2 wrong but workaround · P3 cosmetic.
Release rule: zero open P0, ≤ 3 open P1 with owner sign-off.
