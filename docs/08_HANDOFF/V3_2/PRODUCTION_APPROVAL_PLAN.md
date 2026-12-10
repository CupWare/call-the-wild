# Production approval plan (V3.2)

**Status: PROPOSED.** Nothing here is a quotation, and nothing is approved.
- **The owner has not approved any budget.**
- Cost does matter: the plan below is built so each stage spends only what is needed to learn whether the next stage is worth paying for.
- A large budget doesn't make a game good. These figures say what the work costs, not that it will succeed.

Revises [PRODUCTION_BUDGETS (V3.1)](../V3_1/PRODUCTION_BUDGETS.md), which is kept as the record.

## 1. Clarifications the owner asked for
| Question | Answer |
|---|---|
| Are the V3.1 totals real prices? | No. Lean ฿1,667,500 / Balanced ฿3,390,000 / Premium ฿6,567,500 are **person-days × assumed day rates**. The THB rates are a separate ASSUMPTION rate card for a Thailand-based team (engineer ฿5,000/day, artist ฿3,500, animator ฿3,500, VFX ฿4,000, UI ฿3,500, QA ฿2,000, producer ฿4,500), not a currency conversion. Get quotes before committing |
| Is the prototype inside the total? | **Yes.** V3.1 didn't say so clearly. The Balanced 835 person-days **include** the prototype as Stage 1. V3.2 raises the prototype to **70 person-days** (+10 for the trading test), taken from the same total |
| Full-time or part-time? | The estimates assume **full-time** contractors. Part-time (20 h/week) roughly doubles the calendar time, plus 10-20% coordination overhead |
| Are the durations realistic? | **Optimistic.** Engineering is the critical path: 310 engineer-days ÷ 2 engineers = 155 working days ≈ **7.4 months with no slack**. With normal slippage, **~9 months** for Balanced. V3.1 said 7-8 |
| Contingency? | V3.1 had none. The feature breakdown (§2) leaves only 20 person-days for release polish and bug fixing, which is too little. **Add 25% contingency**: Balanced ≈ **1,045 person-days ≈ ฿4.24M (THB card) / $298k (USD card)** |
| Does live-ops include every role? | **No.** V3.1 had no community/moderation and no data analysis. Added below (§4) |
| Other costs not included | Legal (trademark search, patent FTO review, counsel on minors' testing and monetisation: get quotes); marketing (sponsored experiences, creators); the owner's time; tax |

## 2. Where the Balanced money goes (feature breakdown; ASSUMPTION estimates)
| Feature | Person-days | USD card | THB card | Player value (OPINION, 1-5) | Notes |
|---|---|---|---|---|---|
| 12 creatures: models, coats, size, growth | 139 | $36,790 | ฿519,000 | **5** | The product *is* the creatures |
| Migration, Leader, pledge, herd netcode | 103 | $30,750 | ฿438,000 | **5** | The signature moment (D-003) |
| Sanctuary, economy, storage, Journal | 93 | $26,650 | ฿378,500 | 4 | Long-term progression |
| Companion team, verbs, nodes, gates, Tracking | 93 | $27,660 | ฿394,500 | 4 | The D-plus differentiator; **unproven until the prototype** |
| World: 3 biomes, hub, extended map | 89 | $22,750 | ฿320,500 | 3 | Needed, but players value creatures more than terrain |
| Co-op encounters (4 trials + Ancient Visit) | 81 | $22,900 | ฿325,500 | 3 | Social spikes; the Ancient Visit is the most expensive single item |
| Trading (safety, journal, UI) | 62 | $18,050 | ฿256,500 | **5** | One dupe can end a trading game; never cut |
| 12 signatures + cosmetic behaviours | 59 | $17,050 | ฿243,000 | 4 | Makes each species want-able |
| Core tech: data, server authority, analytics | 58 | $18,450 | ฿263,500 | (required) | Invisible but non-negotiable |
| Onboarding, UI shell, mobile controls | 38 | $11,100 | ฿158,500 | **5** | D1 is decided in the first 5 minutes |
| Release, compliance, monetisation, polish | 20 | $6,250 | ฿92,500 | (required) | **Too thin**: the reason for the 25% contingency |
| **Total** | **835** | **$238,400** | **฿3,390,000** | | Before contingency |

**Most expensive:** creatures (139), migration (103), sanctuary/economy (93), and companions (93).

**Highest player value per baht (OPINION):**
- **creatures, migration, trading and onboarding** (always fund);
- then **signatures**;
- **co-op encounters** and the **extended world** are the first places to trim if a gate result is weak.

**Cheapest to cut without hurting the core:**
- the Ancient Visit (−~35 person-days);
- Stampede Shepherding (already post-launch);
- one biome at launch (−~25 art days).

## 3. Staged spending with approval gates
Each stage ends with an owner decision. **No stage starts before the previous gate passes.**

| Stage | Content | Person-days | Cost, THB card (USD card) | Gate: owner decides on… |
|---|---|---|---|---|
| **0. Decisions** | Answer F-01…F-13 (V3.1) and the V3.2 decisions | 0 | ฿0 | Direction, D-001 amendment, the canonical balance table |
| **1. Prototype** | [PROTOTYPE_REVISED](PROTOTYPE_REVISED.md): team vs single, gates, pledge, **size-value experiment**, performance | 70 | ฿284k ($20k) | Q1-Q6 signals. **Stop or change direction here** if team play or size interest fails |
| **2. Vertical slice** | One biome with every system at final quality: 4 species, migration, sanctuary, trading, companions, 1 Wild Trial, data safety | 180 | ฿731k ($51k) | Internal playtests; perf test (352+ displayed creatures, Titanic Quad-L); economy telemetry vs simulation; art bar |
| **3. Closed alpha** | 3 biomes, 12 species, Tracking, Journal, onboarding | 250 | ฿1.01M ($71k) | **D1/D7 with confidence intervals** (n ≥ 360 per arm for A/B), trading behaviour, pledge rate, storage pressure. Legal checks done |
| **4. Launch build** | Signatures, encounters, polish, compliance, monetisation | 335 | ฿1.36M ($96k) | Launch readiness: safety, policy, monetisation compliance, live-ops staffed |
| Contingency (25%) | Held back; released only by owner approval | ~210 | ~฿850k (~$60k) | Per incident |
| **Total** | | **835 (+210)** | **฿3.39M (+฿0.85M)** | |

Stage costs use the Balanced average rate (฿4,060 / $286 per person-day).

**Exit rules (OPINION):**
- If Stage 1 fails Q1 or Q4, fall back to Scope A (one companion; Lean scope) before spending Stage 2.
- If the Stage 3 alpha shows D1 under ~20% even at its upper CI, stop and rework before Stage 4. (D1 ~20% is a planning threshold, not a benchmark claim; VERIFY against current Roblox data.)

## 4. Live-ops per month (after launch)
| Role | V3.1 days/month | V3.2 | USD card | THB card |
|---|---|---|---|---|
| Engineering | 22 | 22 | $7,700 | ฿110,000 |
| Creature and environment art | 20 | 20 | $5,000 | ฿70,000 |
| Animation | 6 | 6 | $1,500 | ฿21,000 |
| VFX | 5 | 5 | $1,400 | ฿20,000 |
| UI | 4 | 4 | $1,000 | ฿14,000 |
| QA | 6 | 6 | $900 | ฿12,000 |
| Production/design | 10 | 10 | $3,000 | ฿45,000 |
| **Community and moderation (new)** | 0 | **12** | $1,800 | ฿24,000 |
| **Data analysis (new)** | 0 | **4** | $1,200 | ฿16,000 |
| **Total** | 73 | **89** | **$23,500** | **฿332,000** |

This covers 2 species a month, a seasonal migration and Wild Trial rotation. It does **not** include:
- marketing spend;
- legal retainers;
- Roblox fees (Roblox takes its platform share of Robux revenue; VERIFY current DevEx terms).

## 5. Lean and Premium, restated
| | Lean | Balanced | Premium |
|---|---|---|---|
| Person-days (incl. prototype) | 405 | 835 | 1,610 |
| +25% contingency | 506 | 1,044 | 2,013 |
| THB card with contingency | ฿2.08M | ฿4.24M | ฿8.21M |
| USD card with contingency | $147k | $298k | $577k |
| Realistic calendar (full-time) | ~7-8 months | ~9 months | ~11-12 months |
| Live-ops per month (with community and data) | ~฿160k | ~฿332k | ~฿630k |

**Recommendation (unchanged, PROPOSED):** Balanced, released stage by stage.
- Approve **Stage 1 only** (~฿284k on the THB card) after the decisions.
- Everything after that depends on evidence.

## 6. Owner decisions for V3.2
All open. These come on top of F-01…F-13 ([V3.1](../V3_1/OWNER_FINAL_DECISIONS.md)); where they overlap, the V3.2 item replaces the F item.

| ID | Decision | Recommendation | Evidence |
|---|---|---|---|
| **B-01** | Adopt the [balance table](BALANCE_CONFIGURATION_V3_2.md) as the canonical balance data (row by row is fine) | Approve all rows except those under B-03, B-04 and B-10 | [Balance §1](BALANCE_CONFIGURATION_V3_2.md#1-how-each-value-was-chosen) |
| **B-02** | Size: one σ 0.20, store z, show exact "1 in N", size income max 2.5× (S1-S4) | Approve | [SIZE_RARITY_FINAL](SIZE_RARITY_FINAL.md) |
| **B-03** | Legendary frequency: keep 1 in 252 creatures, or halve the Legendary share of Grand Leaders | Keep for the alpha; measure Legendary trade prices | [Trading §5](CREATURE_COLLECTION_AND_TRADING.md#5-supply-facts-that-shape-demand-100000-dau-scenario-not-a-forecast) |
| **B-04** | Pledge consolation for losing pledgers (replaces F-07) | A/B in the prototype: (a) keep vs (c) Grand only | [MIGRATION_VALIDATION §3](MIGRATION_VALIDATION.md#3-pledge-as-a-player-choice) |
| **B-05** | Remove the Long Rest pass; offline stays 30% for 8 h | Approve | [Economy §6](ECONOMY_SIMULATION_V3_2.md#6-offline-vault-and-the-endgame-sink) |
| **B-06** | Sniff becomes a universal basic action; Sniff species get Sniff+ | Approve | [Trading §1](CREATURE_COLLECTION_AND_TRADING.md#the-missing-common-sniff-resolved) |
| **B-07** | Storage: hard block stays, plus an opt-in filter and coin upgrades; nothing valuable is released without the player's setting | Approve | [Economy §4](ECONOMY_SIMULATION_V3_2.md#4-storage-a-b-c-compared) |
| **B-08** | Journal Mastery also consumes registered creatures (the Common sink) | Approve in principle; simulate before numbers are fixed | [Trading §6](CREATURE_COLLECTION_AND_TRADING.md#6-will-commons-flood-the-market) |
| **B-09** | Budget: approve Stage 1 (prototype, ~70 person-days) only | Approve Stage 1 after B-01…B-08 and F-01…F-03 | [§3](#3-staged-spending-with-approval-gates) |
| **B-10** | 44 display spots (352 creatures per server) | Hold until the Stage 2 performance test | [Economy §2](ECONOMY_SIMULATION_V3_2.md#2-progression-pacing-recommended-values) |
