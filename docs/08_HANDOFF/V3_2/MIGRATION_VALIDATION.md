# Migration validation (V3.2)

**Status: PROPOSED** (the migration rules are D-012/D-013 PROPOSED plus V3 amendments; only D-003, "shared migration is the signature hook", is APPROVED).
- Code: [migration.py](../../../tools/sim/v3_2/migration.py) and [supply.py](../../../tools/sim/v3_2/supply.py).
- Output: [migration_output.txt](../../../tools/sim/v3_2/migration_output.txt) (16 seeds × 250 server-hours, plus 6 sensitivity scenarios of 8 seeds × 150 h each).
- Reproduce: `python tools/sim/v3_2/migration.py` (~20 s on 16 processes).

## 1. What was wrong in V3.1
| # | Issue | Effect | V3.2 |
|---|---|---|---|
| 1 | **Grand low-population adjustment was a no-op.** Epic and Legendary were both multiplied by players/6, then renormalised, so the Epic:Legendary ratio didn't change. | A 1-2 player server got the full 12% Legendary per Grand: about 0.12 Legendaries per pledger per Grand, vs 0.02 on a full server | New rule (§2) |
| 2 | **Everyone pledged on Grand** ("Grand or Bond ≥ 2.0" for every agent) | Leaders went unclaimed in 53% of herds; pledge behaviour was not a choice | Expected-value choice model (§3) |
| 3 | No check that one player gets at most one reward per herd | — | Asserted every herd |
| 4 | Tracking was simulated per session inside the migration model | Charge farming ([TRACKING_STATE_MODEL](TRACKING_STATE_MODEL.md)) | Tracking moved to account-level state |
| 5 | One seed | No measure of seed noise | 16 seeds; seed-to-seed sd reported |

## 2. Leader low-population adjustment
**What it should do:** a player shouldn't earn more Leaders just by being alone. Private (VIP) servers and empty late-night servers are where Leader farming would happen.

The fix scales by **pledgers present at the draw**, `f = min(1, pledgers / 3)`:
- **Grand:** Legendary × f; the removed share goes to Epic.
- **Regular:** Epic and Legendary × f; the removed share goes to Rare.

Expected Legendary per pledger per Grand herd:

| Pledgers at draw | V3.1 rule | **V3.2 rule** |
|---|---|---|
| 1 | 0.12 | **0.04** |
| 2 | 0.06 | **0.04** |
| 3 | 0.04 | 0.04 |
| 4 | 0.03 | 0.03 |
| 6 | 0.02 | 0.02 |

With the fix, no pledger can do better than they would with 3 pledgers present.
- Typical servers (about 3.7 pledgers present at a Grand draw) are barely affected: Grand Legendaries are 10.5% of draws against the 12% table.
- Private servers: same rule, so no farming advantage.
- **Alternative (not recommended):** remove the adjustment and disable Leader rewards on private servers. That's simpler, but it punishes friends playing together.

## 3. Pledge as a player choice
Each player who could pledge compares the expected value of:
- **pledging:** chance to win × Leader table value, plus a leftover Follower if they lose;
- **following:** the Follower table value × 1.3 for being able to pick.

Win chance uses the player's Bond and a running estimate of rivals. The choice is a logit with temperature 0.35, and 15% of players never consider pledging. All of these are ASSUMPTIONS.

**Base result** (6.0 players present on average):

| Herd | Pledge share | Pledgers at draw | Leader unclaimed | Follower | Straggler | Unclaimed (of 11) |
|---|---|---|---|---|---|---|
| Regular | **53%** | 2.88 | 4% | 2.30 | 2.28 | 5.45 |
| Grand | **67%** | 3.68 | 2% | 1.58 | 2.95 | 5.50 |

**Sensitivity:**
| Scenario | Players present | Pledge share Regular / Grand | Leader unclaimed Regular / Grand | Herd rewards per Regular session |
|---|---|---|---|---|
| Base | 6.06 | 53% / 67% | 4% / 2% | 5.06 |
| Quiet servers | 3.05 | 63% / 76% | 15% / 13% | 4.99 |
| Full servers | 7.85 | 49% / 64% | 1% / 0% | 5.06 |
| Cautious players | 6.06 | 42% / 51% | 8% / 4% | 5.10 |
| Eager players | 6.06 | 61% / 80% | 2% / 1% | 5.02 |
| Lazy callers (60% Call) | 6.06 | 53% / 67% | 3% / 1% | 4.99 |

**Reading this:**
- Total herd rewards per player hardly move (4.99-5.10 per 30 min). Supply is robust to behaviour.
- Rational players pledge **a lot**, because a losing pledger still gets a leftover Follower. Pledging costs only the *difference* between a chosen Follower and a leftover Common.
- **Consequence:**
  - Leaders are now claimed in ~96% of herds (V3.1: ~47%).
  - Commons make up most herd rewards (43% are leftover Commons given to stragglers and losing pledgers).
  - The "which Follower do I pick?" moment happens for only ~40% of players per herd.
- **Open design question (owner, F-07):**
  - **(a)** Keep it: shared drama for everyone, and Leaders flow.
  - **(b)** Losing pledgers get nothing (a real gamble; fewer pledgers, more Follower picking).
  - **(c)** Pledging only on Grand herds.

  (b) and (c) aren't simulated yet. Recommendation: **test (a) vs (c) in the prototype**.
- The pledge model reads values from the tier income table. A steeper table (1/3/10/35/120) makes pledging even more attractive.

## 4. Corrected creature supply
**Herd rewards per session** (16 seeds; 37,313 sessions):

| Style | Mean | p10 | p50 | p90 | 95% CI |
|---|---|---|---|---|---|
| Casual 20 min | 3.38 | 3 | 3 | 4 | ±0.009 |
| Regular 30 min | 5.05 | 5 | 5 | 6 | ±0.006 |
| Dedicated 60 min | 10.05 | 10 | 10 | 11 | ±0.008 |

Seed-to-seed standard deviation (Regular): 0.016 per session, so seed noise is negligible.

**Per day:**
| Style (share of DAU, ASSUMPTION) | Herds | Tracking | **Total/day** | V3.1 |
|---|---|---|---|---|
| Casual (50%) | 3.38 | 2.21 | **5.6** | 6.1 |
| Regular (35%) | 10.10 | 5.02 | **15.1** | 16.1 |
| Dedicated (15%) | 30.14 | 13.44 | **43.6** | 44.2 |
| **Per DAU** | | | **14.6** | 15.3 |

**Tier shares of owned creatures:**
| | Common | Uncommon | Rare | Epic | Legendary |
|---|---|---|---|---|---|
| Per DAU per day | 7.48 | 3.88 | 2.67 | 0.53 | 0.058 |
| One in | 1.95 | 3.8 | 5.5 | 27 | **252** |

Epic and Legendary are more common than in V3.1 (Legendary 1 in 319), because Leaders now go unclaimed far less often.

## 5. Checks that run on every herd
| Check | Rule |
|---|---|
| Conservation | Follower + Straggler + Leader + unclaimed = 11 |
| One reward per player per herd | A set of rewarded players per herd; asserted before every award |
| Leader | At most 1 per herd, only to a pledger still present at T+178, never to someone who also took a Follower |
| Claimers | Never more than 10 |
| Grand scheduling | Share of Grand herds = 20.0% (slot % 5 == 0) |
| Low-population cap | Expected Legendary per pledger ≤ 0.04 for every pledger count |
| Population limit | Never more than 8 players present (arrivals at a full server are turned away) |

## 6. Still assumptions
- Arrival rate (6 present on average).
- Session lengths and the style mix.
- p_active 0.85, the pledge choice parameters, and "players pick the best remaining Follower".
- Bond starting distribution. Bond does not carry between a player's sessions in this model (each session is a fresh agent).

All of these need closed-alpha telemetry ([PROTOTYPE_REVISED](PROTOTYPE_REVISED.md)).
