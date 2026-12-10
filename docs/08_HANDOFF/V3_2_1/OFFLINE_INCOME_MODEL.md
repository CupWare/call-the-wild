# Offline income model (V3.2.1)

> **Corrected in V3.2.2** ([FINAL_CONSISTENCY_REPORT](../V3_2_2/FINAL_CONSISTENCY_REPORT.md)): the 30% rate here was not compared with alternatives. V3.2.2 compares 10%, 20% and 30%, reporting active and offline coins separately. The text below is kept as the V3.2.1 record.

**Status: PROPOSED.** It resolves the 8 h vs 12 h conflict (OD3-09 vs B-05) and the vault questions (OD3-08, F-06), as decisions A-14 and A-15.
- Code: `offline_paid()` and `Player.credit` in [economy.py](../../../tools/sim/v3_2_1/economy.py).
- Output: [economy_output.txt](../../../tools/sim/v3_2_1/economy_output.txt), freshly generated.

## 1. What V3.2 actually did
1. **The 8 h allowance applied to every gap between sessions.** A player with three sessions a day collected up to 3 × 8 h.

   Paid offline hours per day, as simulated (median):

   | Style | Sessions per day | Paid offline h/day |
   |---|---|---|
   | Casual | 1 | 8.0 |
   | Regular | 2 | **12.8** |
   | Dedicated | 3 | **15.6** |

   With evenly spaced schedules the maximum is 8 / 16 / 20 h a day, and 22.8 h with six short logins. The rule pays for logging in often, not for being away.
2. **The "offline-only" vault compared the cap with the whole wallet.** Coins earned in active play counted towards the 24 h cap, so they could **block offline credit**. A Dedicated player lost 7.6% of earnings by day 180 this way, even though no active coin was ever discarded.

## 2. Three meanings of "8 hours"
Paid hours are always the last part of the gap, the hours just before login.

| Mode | Rule | Paid h/day (Casual / Regular / Dedicated) | Paired income ratio d30 (Cas / Reg / Ded) | Behaviour it encourages |
|---|---|---|---|---|
| A. Per offline gap (V3.2) | Up to 8 h for every gap | 8.0 / 12.8 / 15.6 | 1.000 | **Log in often to reset the clock.** Rewards check-in spam; offline income grows with sessions instead of absence |
| **B. Per UTC day** | Up to 8 h per UTC day in total, counted on the login's day | **8.0 / 8.0 / 8.0** | 1.000 / 0.901 ± 0.007 / 0.991 ± 0.004 | **Play whenever you like.** One collection a day is the most anyone gets; no reason to spam logins |
| C. Rolling 24 h | Up to 8 h within any 24 h window ending at login | 4.6 / 6.4 / 7.3 | 0.934 ± 0.004 / 0.862 ± 0.006 / 0.984 ± 0.004 | **Keep a fixed schedule.** A player who logs in earlier than yesterday loses part of today's allowance |

By day 180 every mode's income ratio is 1.00 ± 0.002. Late income depends on display upgrades, which are gated by zone days.

**Gaming check for B:**
- Logging in just before and just after midnight pays at most the minutes in between.
- Two long gaps either side of midnight can pay 8 h on each day, but **never more than 8 h per day on average**.

**Recommendation: B, 8 h per UTC day, at 30%.**
- B is the only mode that gives every play style the same 8 h, and it doesn't punish irregular schedules (C pays a once-a-day Casual player only 4.6 h).
- B costs Regular players ~10% income at day 30 compared with V3.2's accidental 12.8 h, and nothing by day 180.
- **Why 8 h, not 12 h (OD3-09):**
  - 8 h covers a night's sleep.
  - 12 h mostly pays players for being away longer, which isn't a behaviour we need to reward. V3.2 measured +5% Regular income at day 30 for 12 h.
  - It's a taste call; the owner may choose 12 h at no structural risk.
- **The Long Rest pass stays removed** (V3.2): it's pay-for-progress.

## 3. Is a coin vault still needed?
| Option | How it works | Simulated (by day 180) | Verdict |
|---|---|---|---|
| Total wallet cap (V3.2 "offline-only") | Offline credit stops while the wallet is above 24 h of income | Dedicated: 7.6% of earnings lost under per-gap mode; active coins block offline credit | **Reject:** silently penalises saving active-play coins |
| Separate offline bank (capped) | Offline earnings collect in their own bank, capped at 24 h of income | Most anyone can earn offline in a day is 0.30 × 8 h = 2.4 h of income, so a 24 h bank only fills after **10 days unclaimed** | Never binds in normal play: redundant |
| **Offline time cap only** | The 8 h per UTC day *is* the cap; no coin cap | Dedicated banks 135 h of income under per-gap mode, but **7.9 h** under mode B with the endgame sink | **Recommended.** The Mastery sink controls inflation (V3.2 §6) |
| **Claimable offline reward** | At login, "While you were away: +N coins [Collect]" | Same as the time cap (players collect at login) | **Recommended as the presentation** of the time cap |

**Recommendation (A-15):**
- **Drop the coin vault entirely.** The offline allowance is a time cap (8 h per UTC day at 30%), shown as a claimable "While you were away" reward.
- Unclaimed offline rewards stay claimable for 7 days.
- **No coin from active play is ever discarded.** Nothing in the simulated package (UTC-day offline, no coin vault) is discarded: 0.0% lost for every style.

## 4. Calculations
- Offline credit for a gap = 0.30 × rate × min(gap, 8 h − hours already paid on this UTC day). The paid hours are the ones just before login.
- Maximum per day: 0.30 × 8 h = 2.4 h of income.
- A Regular player at 1,400 coins/s collects up to **12.1M coins a day offline**, against **5.0M from 2 × 30 min of active play**. Offline is still about 70% of a Regular player's coins.
  - Under V3.2's per-gap rule (12.8 paid hours) it was 3.8 h of income a day, i.e. ~79% of their coins.
  - This is why the semantics matter more than the rate: the sanctuary mostly earns while players are away.
  - If the owner wants active play to matter more, lower the rate (e.g. 20%) rather than the hours.
- Data: one integer per player (seconds paid today plus the day number). It resets at 00:00 UTC.
