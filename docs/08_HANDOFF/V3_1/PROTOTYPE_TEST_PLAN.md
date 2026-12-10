# Prototype and alpha test plan (V3.1)

**Status: PROPOSED.** Two different tests answer two different questions. **Don't mix them up.**

| | **Test 1: Prototype usability test** | **Test 2: Closed alpha** |
|---|---|---|
| Question | Do players *understand* and *enjoy* the companion team, size gates and Tracking? | Do players *come back*, and how do they play over days? |
| Build | Smallest prototype (§1) | Vertical slice: 1 biome, all systems, real economy and saves |
| Players | 10-20 moderated sessions | 300-500+ per arm, unmoderated |
| Duration | 30-45 min per session | 2-4 weeks |
| Measures | Task success, confusion points, observed delight, stated preference | Real D1, D7 (and D14 if time allows), session length, sessions per day, companion use, trades, collection behaviour (keep/release, Journal), pledge rate |
| What it **cannot** show | **Retention.** A survey answer ("I'd play again") does **not** predict D1 | Long-term D28+, monetisation at scale |

## 1. Smallest prototype that tests the direction
Roblox, greybox, one biome (the Meadow wedge from the [map](MAP_REVISION.md)) and the ring segment next to it:
- 4 placeholder species on 2 rigs (Quad-S, Quad-L), sizes rolled with the real formula.
- A migration every 3 minutes (sped up for testing), Follower Call only, no Leader.
- **Team of 3** (1 lead + 2 pack) **vs single companion**: two builds, A/B per participant order.
- 8 skill nodes, **4 of them size-gated (50%), on purpose, as a stress test**; the final game uses 20%.
- 1 Tracking trail with 3 clues and a den.
- 1 co-op gate (Assist) and 1 short Wild Trial.
- Sanctuary: 6 spots, display, income counter. **No** trading, monetisation or saves.

**Effort:** ~60 person-days ([budgets §4](PRODUCTION_BUDGETS.md#4-phasing-balanced)).

**Go/no-go (owner decides):**
- ≥70% complete a gated node with help.
- ≥60% prefer the team build.
- No repeated confusion about which creature does what.
- Players mention creatures by name or size unprompted.

## 2. Usability test protocol
1. **Recruit** 10-20 players, the target audience (Roblox players 10+ who play collection, pet or tycoon games).
   - The sample is too small for statistics. It finds problems; it doesn't measure rates.
   - With 15 people, a problem that affects 20% of players shows up at least once with 96% probability.
2. **Tasks:** "Get a creature from the herd", "open the gate with the S symbol", "follow the trail", "show your best creature to the tester".
3. **Observe:** think-aloud, screen recording (with consent), time on task, errors.
4. **Debrief:** five questions, preference between builds, favourite creature and why.

## 3. Closed alpha protocol
- **Recruitment:** opt-in from a Roblox group or Discord. State clearly that it's a test build and that progress may be wiped.
- **Sample-size limits** (95% confidence intervals):
  - D1 ≈ 30% measured within **±9 pp** at n = 100, **±4.5 pp** at n = 400, ±2.8 pp at n = 1,000.
  - D7 ≈ 10%: ±2.9 pp at n = 400.
  - **To detect a difference between two variants** (80% power, α 0.05):
    - D1 30% vs 40%: **~360 players per arm**.
    - D1 30% vs 35%: ~1,380 per arm.
    - D7 10% vs 13%: ~1,770 per arm.
  - Smaller alphas can show only large effects. Report confidence intervals, not single numbers.
- **Bias:** alpha players are self-selected fans, so their retention overstates the public's. Treat the numbers as an upper bound, and compare against benchmarks only with that caveat.
- **Telemetry** (server-side, no PII):
  - session start and end;
  - claims by source;
  - team composition and verb use;
  - gate attempts and opens (with or without Assist);
  - trades started and completed;
  - releases;
  - Journal entries;
  - pledge rate;
  - coins earned, spent and lost to the vault.

## 4. Testing with minors: consent, privacy, safety
Roblox players are often under 18. Required for **both** tests:
- **Consent:**
  - Under-18 participants need **verifiable parental or guardian consent** plus the child's own assent, in plain language.
  - Moderated sessions with under-13s go through a parent present or a recruiting partner that handles consent.
  - Follow Roblox's Terms and Community Standards, and local law (e.g. COPPA in the US, GDPR-K in the EU, PDPA in Thailand: **VERIFY with counsel**).
- **Privacy:**
  - Collect no names, emails, ages, voices or faces in telemetry; use Roblox user IDs only, hashed in exports.
  - Recordings only with explicit consent, stored securely, deleted after analysis (state the date).
  - No off-platform contact with minors.
- **Safety:**
  - At least two adult staff are present (or the session is recorded) in any moderated session with a minor.
  - Use Roblox's own chat filtering; no private voice.
  - Have a clear way to stop at any time and a contact for parents.
- **Incentives:** none that require payment details; if any are given, they are small, in-game only and approved by counsel.
