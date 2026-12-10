# Prototype scope review (V3.2.1)

**Status: PROPOSED.** This clarifies [PROTOTYPE_REVISED (V3.2)](../V3_2/PROTOTYPE_REVISED.md), which is kept, and adds a smaller first stage. Nothing is built until the owner approves the stage. Consent, privacy and minors' safety rules are unchanged ([PROTOTYPE_TEST_PLAN §4](../V3_1/PROTOTYPE_TEST_PLAN.md#4-testing-with-minors-consent-privacy-safety)).

## 1. Stage 0.5: Micro Greybox (new; the first experiment)
**Purpose:** find out whether the core interaction is fun **before** spending ~฿284k on Stage 1:
- see a herd with others;
- claim a creature whose size you can see;
- put it in your sanctuary;
- take one out with you to use one ability.

| In scope | Out of scope |
|---|---|
| One small greybox area (herd lane, a few nodes, 2-4 sanctuary plots) | Final models, VFX, full map, biomes |
| **3 placeholder species** on 1 rig (recolours), server-side size from z (σ 0.20) | Coats, traits, growth |
| One shared migration (Followers only, every 3 min) with the 3 s Call claim | Leader, pledge, Grand |
| One sanctuary with 4 spots and a passive income counter | Economy, upgrades, storage |
| **One companion** that follows; **one ability** (Shove a log; size-gated: Large+ only) | The team of 3, Tracking, signatures |
| One mock trade comparison: two creature cards side by side, "which would you keep / trade for?" | Real trading, persistence |

### Estimate (ASSUMPTION rates, same rate card as the budget)
| Role | Person-days | THB card | USD card |
|---|---|---|---|
| Engineer (size roll, herd spawn + claim, sanctuary + income, companion + 1 ability, card compare, event logging, fixes) | 9 | ฿45,000 | $3,150 |
| Designer/producer (test script, recruiting, 2 sessions, report) | 2 | ฿9,000 | $600 |
| Artist (greybox kit, 3 recolours) | 1 | ฿3,500 | $250 |
| QA / session facilitation | 2 | ฿4,000 | $300 |
| **Total** | **14** | **฿61,500** | **$4,300** |
| With 25% contingency | 17.5 | ~฿77,000 | ~$5,400 |

That's about 22% of Stage 1's cost. Two sessions of 6 players (12 total, mixed 9-15 and adults, with consent as above). About 2-3 calendar weeks with one engineer.

### Go / change / stop (usability and stated preference only, not retention)
| Signal | Go | Change |
|---|---|---|
| Herd moment | ≥ 8 of 12 rate it 4+ of 5 and want "one more herd" | Fewer: rework the claim before Stage 1 |
| Size noticed | ≥ 6 of 12 mention size **unprompted**; ≥ 75% correct on "which is bigger" (Normal vs Large) | Increase the visual spread or add size cues before Stage 1 |
| Companion | ≥ 6 of 12 take a creature out without prompting and use the ability | Rethink the companion hook (Scope A fallback) |
| Card compare | Size named as a reason in ≥ 30% of choices with income hidden | Size may be visual only; test more in Stage 1 |

**Known risk:** crude greybox visuals can understate appeal (false negatives). A weak result means "change and retest", not automatically "stop".

## 2. Stage 1 (the existing 70 person-day prototype): ambiguities resolved
| Question | Answer |
|---|---|
| 5 or 6 species? | **5 in total.** V3.1 planned 4; V3.2 added one for trading variety, giving 5. "+1" meant "one more than V3.1" |
| Is the 50% size-gate share a mistake? | **No. It's a deliberate stress test.** Gating half the nodes makes gate frustration show up within one session. Production stays at **20%** gated ([MAP_REVISION](../V3_1/MAP_REVISION.md)) |
| Event timings | Prototype: herd every **3 min**, Grand every **4th** herd (12 min) so every session sees one. Production: every **6 min**, Grand every **5th** (:00 and :30 UTC). Prototype results are never quoted as production pacing |
| Team-vs-single vs pledge experiments | **Separate factors, never confounded.** Team vs single is **between groups** (each participant has one condition for the whole study). The pledge rule (every herd vs Grand only) is **within participants**, varied by session block and counterbalanced in each group. Each effect is reported on its own; the 2 × 2 is balanced, so neither biases the other |

### Paired-choice (size value) design, corrected
- **Within participants, fixed order.** Block 1 hides income (16 choices); block 2 shows it (16 choices). Hidden comes first so income can't anchor the size judgement.
- **20 participants.** Each block has 20 × 16 = 320 choices.
- **Repeated choices are not independent.** Choices from one person correlate. With an assumed within-person correlation ρ = 0.2 (ASSUMPTION; to be measured), the design effect is 1 + (16 − 1) × 0.2 = **4.0**, so 320 choices are worth about **80 independent ones**.
  - SE of a choice share near 50% is about 5.6 points.
  - Only a shift of **≈ 16 points or more** in "size chosen" can be detected (80% power, two-sided 5%).
  - Analysis: conditional logit with participant-clustered standard errors.
- V3.2 said "400 choices per arm, 15-20 point effects" without the clustering correction. The real power is lower; this is the honest figure. Fine tuning needs the alpha.

### The five things Stage 1 must test
| # | Question | Method | Type of evidence |
|---|---|---|---|
| 1 | Randomised size appeal | Paired choice (income hidden), "which is bigger" visibility test, unprompted mentions | Stated preference + perception |
| 2 | Creature companion appeal | Team-of-3 vs single, between groups; take-out rate; ratings | Behaviour in session + stated |
| 3 | Migration excitement | Rating after each herd; "one more herd" choice at session end; observed reactions | Stated + in-session behaviour |
| 4 | Sanctuary satisfaction | Showcase task (8 creatures, 4 spots); rating; time spent arranging | Behaviour in session + stated |
| 5 | Trading interest | Mock trading session (offers, accepts, reasons) | Behaviour in session |

## 3. Four kinds of evidence, never mixed
| Layer | Stage | Sample | What it can't show |
|---|---|---|---|
| Usability (can they do it?) | 0.5, 1 | 12-20 moderated | Whether they'll come back |
| Stated preference (do they say they like it?) | 0.5, 1 | 12-20 | Retention. Stated liking doesn't predict D1 |
| In-session behaviour (what they do) | 1 | 20 + 4-6 per trading session | Long-term behaviour |
| **D1 / D7 retention** | **3 (closed alpha)** | 300-500+ per arm | D28+, revenue |

**10-20 moderated participants never establish retention.** No prototype report will quote a retention number.

## 4. Development cost implications of V3.2.1 (ASSUMPTION estimates)
| Change | Person-days | THB card | Where |
|---|---|---|---|
| Stage 0.5 Micro Greybox (new stage) | +14 | +฿61,500 | Before Stage 1 |
| Mint record + shared rarity module + card odds row | +3 | ~฿12,200 | Stage 2 (data) |
| Out Exploring state (team keeps spots, indicator, no double assignment) | +2 | ~฿8,100 | Stage 1/2 (was partly in the companion estimate) |
| Sanctuary Research donation (rules, protected-creature UI, confirm dialog, ranks, cosmetic rewards) | +8 | ~฿32,500 | Stage 3 |
| Archive (separate store, search/sort, retrieve) | +5 | ~฿20,300 | Stage 3 |
| Offline allowance (rolling 24 h ledger) and claimable offline reward | +1 | ~฿4,100 | Stage 2 |
| Growth stages visual spec (3 visual sizes per rig, Elder cosmetic) | 0 | 0 | Already in the creature estimate |
| **Total added** | **+33** | **~฿138,700** | Balanced 835 → **~868 person-days** before contingency |

Per-feature THB uses the Balanced average rate (~฿4,060 per person-day), except Stage 0.5, which is itemised above.

**Removed or simplified** by V3.2.1:
- the coin vault, replaced by the offline time cap;
- the storage-full release prompts, replaced by the archive.

Both save some UI and support work, which isn't counted above. Net effect: about +4% on the Balanced total.

## 5. Sequence
1. Stage 0 decisions ([CONSOLIDATED_OWNER_APPROVALS](CONSOLIDATED_OWNER_APPROVALS.md)).
2. Stage 0.5 Micro Greybox (14 person-days), then gate.
3. Stage 1 prototype (70 person-days; scope adjusted by the 0.5 results), then gate.
4. Stage 2 vertical slice.
