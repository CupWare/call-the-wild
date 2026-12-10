# Consolidated owner approvals (V3.2.1, updated V3.2.2)

> **V4.0 update:** the owner approved the V4 direction (D-026, D-027). That resolves A-01 and A-02 and replaces A-03. A-05 is superseded by V4-01, and A-04 is folded into V4-03. The immediate decisions are now V4-01…V4-05 in [OWNER_DECISIONS_V4](../../10_GAMEPLAY_V4/OWNER_DECISIONS_V4.md). A-06…A-30 remain open here.

**One sheet for every open owner decision.** It replaces reading the D, OD (v2), OD3 (v3), F (V3.1) and B (V3.2) lists one by one. Those lists stay in place as history; each row here names the IDs it merges.
- **Nothing on this sheet is approved.**
- Approved and in force today: D-001…D-007 and D-025 ([decision log](../../00_FOUNDATION/DECISION_LOG.md)). D-001 (collectibles, not playable characters, fighters or workers) and D-005 (no combat, survival, crafting or workers) stay in force until the owner amends them.

How to answer: write **Approve**, **Change: …** or **Reject** next to each ID. Every approval becomes a decision-log entry (D-026 onward), and the affected docs are updated.

## 1. Core direction (answer these five first; ~20 minutes)
These unblock Stage 0.5 (the Micro Greybox, ~฿61.5k). Everything else can wait for the prototype.

| ID | Question | Approved today | Proposed change | Recommendation | Depends on | If approved | If rejected | Blocks |
|---|---|---|---|---|---|---|---|---|
| **A-01** | Let creatures **accompany** the player as non-controlled companions (follow, use field verbs and signatures), still never playable, fighting or working | D-001: collectibles only | Amend D-001 | **Approve** | — | Companions can be prototyped and built | Scope A without companions; the D-plus direction ends | Stage 0.5 (one companion), Stage 1 |
| **A-02** | Keep **no combat** for launch | D-005 in force | None: confirm | **Confirm** | — | No change | Combat needs a new design and legal review | Nothing |
| **A-03** | Product scope: A (D-scoped), **B (D-plus)** or C (premium with combat) | None | Choose B | **B** | A-01, A-02 | Prototype tests the team of 3, gates and Wild Trials | A: smaller scope; C: needs A-02 reversed | Stage 1 |
| **A-04** | Size model: one σ 0.20, store the raw z, exact directional "Among the largest/smallest X%" | D-008/D-009 PROPOSED (6-dp percentile) | One σ for launch species; z replaces the percentile | **Approve** | — | Exact rarity and size records possible | v1 storage can't rank anything rarer than ~1 in 2M | Stage 0.5 (size roll) |
| **A-05** | Spend: approve **Stage 0.5 Micro Greybox only** (14 person-days, ~฿61.5k / $4.3k; ~฿77k with contingency) | No budget approved | Staged spending | **Approve** | A-01, A-04 | 2-3 weeks to a go/change/stop signal | Go straight to Stage 1 (฿284k) with more risk | Stage 0.5 |

## 2. Gameplay (answer before Stage 1)
| ID | Question | Approved today | Proposed change | Recommendation | Depends on | Merges | Blocks |
|---|---|---|---|---|---|---|---|
| **A-06** | Rarity display: per-attribute exact odds; **mint odds with the source named**, including P(Normal class) for typical sizes; **attribute rarity index** for ranking only; frozen, checksummed **mint record** built from the actual generation event ([V3.2.2 §1-3](../V3_2_2/FINAL_CONSISTENCY_REPORT.md#1-rarity-methodology)) | D-010 PROPOSED (3 rarity axes) | [SIZE_RARITY_CORRECTIONS](SIZE_RARITY_CORRECTIONS.md) + V3.2.2 | **Approve** | A-04 | OD-07, OD-08, B-02, D-009, D-010 | Stage 1 card |
| **A-07** | Migration: 10 fixed Followers + Straggler guarantee; UTC 6-min slots, Grand every 5th; contest window 1.0 s | D-012/D-013 PROPOSED | V3 schedule | **Approve** | — | OD-02, OD-03, OD-04, OD3-05, OD3-06, D-012, D-013 | Stage 1 |
| **A-08** | Leader **Pledge** with the low-population rule (scaled by pledgers, full at 3); the consolation for losing pledgers tested as an A/B | None (Trust withdrawn) | Pledge | **Approve for the prototype**; decide consolation after the A/B | A-07 | OD-05 (withdrawn), OD3-04, F-07, B-04 | Stage 1 |
| **A-09** | Expedition **team of 3** (1 lead + 2 pack), 12 signatures, 3 size-gate tiers, Assist; **Sniff universal**, Sniff species get Sniff+ | None | [V3.2 trading doc §1](../V3_2/CREATURE_COLLECTION_AND_TRADING.md#1-the-12-species-does-each-one-earn-its-place) | **Approve for the prototype** | A-01, A-03 | F-10, OD3-12, B-06, OD-09 (Pocket Pal folded in) | Stage 1 |
| **A-10** | **Out Exploring:** team members keep their sanctuary spots and keep earning; growth while out = [see COMPANION_ECONOMY_MODEL](COMPANION_ECONOMY_MODEL.md) | None | Rule R1 + growth choice | **Approve R1; companions keep growing while out.** The team is chosen from creatures already on display, so it costs no income ([V3.2.2 §4](../V3_2_2/FINAL_CONSISTENCY_REPORT.md#4-companion-team-corrected)) | A-09 | F-06 (part), OD3-13 (Kinship cosmetic only) | Stage 1 |
| **A-11** | Welcome Stray on first join (a plain Common gift; shown as provenance, never with odds) | None | Yes | **Approve** | — | OD-14 | Stage 1 |
| **A-12** | Size class names (Huge/Titanic overlap with another game's tiers) | v1 names | Rename after a trademark check | **Decide with legal (A-24)** | A-24 | OD-12, Q-07 | Launch |

## 3. Economy (answer before Stage 2; the prototype barely uses it)
| ID | Question | Approved today | Proposed change | Recommendation | Merges | Blocks |
|---|---|---|---|---|---|---|
| **A-13** | Adopt the V3.2 balance table as canonical (tier 1/2/5/12/30, coat 1/1.5/2.5/5, size up to 2.5×, Tracking 720 s / 1 banked / 1 free) with the V3.2.1 corrections | No number approved | [BALANCE_CONFIGURATION_V3_2](../V3_2/BALANCE_CONFIGURATION_V3_2.md) | **Approve as the alpha baseline** | B-01, F-09, OD-10, OD3-07 | Stage 2 |
| **A-14** | Offline income: rate, hours and **which 8 h** | SANCTUARY v1: 8 h + paid Long Rest | [OFFLINE_INCOME_MODEL](OFFLINE_INCOME_MODEL.md) | **20% for 8 h per UTC day** (not per gap); no Long Rest pass. V3.2.2 compared 10/20/30% ([§7](../V3_2_2/FINAL_CONSISTENCY_REPORT.md#7-offline-income-10--20--30)) | OD3-09, B-05 | Stage 2 |
| **A-15** | Vault: wallet cap vs time cap only | None | [OFFLINE_INCOME_MODEL](OFFLINE_INCOME_MODEL.md) | **Drop the coin vault**; the time cap is the limit, shown as a claimable "While you were away" reward | OD3-08, F-06 (vault) | Stage 2 |
| **A-16** | Storage and collection: filter, upgrades, archive, donation | v1: hard block | [CREATURE_SINK_AND_STORAGE](CREATURE_SINK_AND_STORAGE.md) | **Option E:** archive (cap 5,000; a storage decision when full) + voluntary Sanctuary Research (flat 20 per rank, 10 ranks per species; one guarded donation path) + opt-in filter, off by default ([V3.2.2 §5-6](../V3_2_2/FINAL_CONSISTENCY_REPORT.md#6-archive-and-filter)) | B-07, B-08 | Stage 2 |
| **A-17** | Endgame coin sink: Journal Mastery (only when other upgrades are maxed); zones as content | None | F-08 (a)+(c) | **Approve** | F-08 | Stage 2 |
| **A-18** | Growth duration | D-011 PROPOSED (v1 durations) | [GROWTH_PROGRESSION_REVIEW](GROWTH_PROGRESSION_REVIEW.md) | **×3 durations** + a cosmetic "Venerable" stage after 30 days on display; rolled size = adult potential | D-011 | Stage 2 |
| **A-19** | Sanctuary 44 spots (352 displayed creatures per server) | v1: 6-30 + pass | 24 + 5 zones × 4 | **Hold until the Stage 2 performance test** | F-05, B-10, D-015 | Stage 2 |
| **A-20** | Legendary frequency (1 in 252 creatures; most Regular players own one by day 30) | None | Keep or halve the Grand Legendary share | **Keep for the alpha; measure trade prices** | B-03 | Alpha |

## 4. Monetisation, trading and policy
| ID | Question | Approved today | Recommendation | Merges | Blocks |
|---|---|---|---|---|---|
| **A-21** | Monetisation rules: no sales of capacity, offline rate, growth speed or Leader odds; no coin packs or paid random items at launch; cosmetics and convenience only | D-014, D-016 PROPOSED; D-024 rejected | **Approve** | OD-11, OD3-09 (Night Camp cosmetic), D-014, D-016, Q-06 | Stage 3 |
| **A-22** | Trading: same server, two-step confirm, write-ahead journal, 5% coin burn, eligibility (Rank 5, 1 h, account 7 days) | D-017 PROPOSED | **Approve** | D-017 | Stage 2 |
| **A-23** | Roblox Select target (Moderate or lower maturity, verified creator, 2SV) | D-021 PROPOSED | **Approve** | D-021 | Launch |

## 5. Business, legal and production
| ID | Question | Approved today | Recommendation | Merges | Blocks |
|---|---|---|---|---|---|
| **A-24** | Legal: trademark search (title, species, class names); patent freedom-to-operate review; counsel on minors' testing and monetisation; IP guard rails (no throwing, capture devices, summoning from items, riding; never use other games' names in metadata) | None | **Commission before Stage 2**; quotes first | F-12, OD3-10, OD3-11, Q-02, Q-04 | Stage 2 |
| **A-25** | Budget tier and staged gates: Balanced (835 person-days + V3.2.1 additions, +25% contingency), released stage by stage | None | **Balanced, staged**; approve each stage separately | F-04, F-13, B-09, OD3-14 | Each stage |
| **A-26** | Team size, hours per week, who does what | None | Answer when Stage 1 is approved | Q-03, CTW-0012 | Stage 1 |
| **A-27** | Map: Ring Trail, biomes extended, 45 skill nodes (20% gated in production) | D-018 PROPOSED | **Approve after Stage 1** | D-018, F-11 | Stage 2 |
| **A-28** | Content: 3 habitats × 4 species = 12 species on 3 rigs; redraw Lilypaw and Pinecub four-legged | D-020 PROPOSED | **Approve** | D-020, OD-13 | Stage 2 art |
| **A-29** | Tools: Rojo + Git, ProfileStore | D-019 PROPOSED | **Approve** | D-019, Q-05 | Stage 2 code |
| **A-30** | Servers: 8 players, 8 sanctuaries | D-015 PROPOSED | **Approve with A-19's performance test** | D-015 | Stage 2 |

## 6. Duplicate and withdrawn questions (kept for history)
| Old ID | Now |
|---|---|
| OD-01, OD3-03, F-03 (direction) | A-03 |
| OD-05 Leader Trust | Withdrawn; replaced by Pledge (A-08) |
| OD-06, OD-07, B-02 (σ, z) | A-04 |
| OD-10, OD3-07, F-09, B-01 (economy numbers) | A-13 |
| OD3-08, F-06 vault | A-15 |
| OD3-09 (12 h offline, remove Long Rest), B-05 (8 h, remove Long Rest) | A-14: the 8 h vs 12 h conflict is resolved there |
| OD3-13, F-06 training/Kinship | A-10 (Kinship cosmetic only; no training) |
| F-08, B-08 (sinks) | A-16 (creatures), A-17 (coins) |
| OD3-14, F-13, B-09 (prototype) | A-05 (Stage 0.5), A-25 (later stages) |
| OD3-01, F-01 | A-01 |
| OD3-02, F-02 | A-02 |
| Q-01 (approve D-008…D-021) | Split across A-04, A-06, A-07, A-18, A-21…A-23, A-27…A-30 |
| Q-08 (greybox testers), Q-09 (community), Q-10 (existing art) | Operational. Answered when Stage 0.5 starts |
