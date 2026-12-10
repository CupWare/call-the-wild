# Production budgets (V3.1)

**Status: PROPOSED planning estimates. Every rate and day count is an ASSUMPTION.**
- These are not quotes. Get real quotes from contractors before committing.
- Day counts are person-days to a **launch-ready** game (MVP content: 12 species, 3 biomes, the systems in each column), including bug fixing. Pre-production already done in `docs/` is not counted.

## 1. Rate assumptions
| Role | USD/day (ASSUMPTION, mid-level freelance on Roblox) | THB/day (ASSUMPTION, Thailand-based contractor) |
|---|---|---|
| Engineering (Luau, systems, networking) | 350 | 5,000 |
| Creature and environment art (low-poly) | 250 | 3,500 |
| Animation | 250 | 3,500 |
| VFX | 280 | 4,000 |
| UI/UX | 250 | 3,500 |
| QA | 150 | 2,000 |
| Production and design | 300 | 4,500 |

- The THB column is a **separate** rate card for a local team, **not** a currency conversion. At ~33-34 THB/USD (VERIFY on the day), the USD card is roughly 2.3× the THB card.
- Exclusions:
  - Roblox ads and sponsorships;
  - Robux for testing;
  - legal counsel (budget separately, §5);
  - music licensing;
  - the owner's own time;
  - taxes and fees.

## 2. Three options
| | **Lean** (Scope A, D-scoped) | **Balanced** (Scope B, D-plus): **recommended** | **Premium** (Scope B+ with headroom for a later Scope C) |
|---|---|---|---|
| Features in | 1 companion, 4 verbs, 8 nodes per biome, 1-2 Wild Trials, Tracking, migrations, sanctuary, trading, Journal | Lean + **team of 3**, 12 **signatures**, 15 nodes + 6 dens per biome, 3 gate tiers, 3 Wild Trials + weekly Ancient Visit, friend pairs, accessories, extended biomes | Balanced + 18 species, 4th biome (Dunes) at launch, richer VFX, cinematic Grand migrations, 2 Ancient Visits, full localisation, combat-ready ability data (not used) |
| Features out | Team, signatures, Ancient Visits, extended map | Combat, Dunes at launch, extra species | Combat itself (needs D-005 change) |
| Engineering days | 165 | 310 | 620 |
| Art days | 95 | 185 | 310 |
| Animation days | 30 | 75 | 165 |
| VFX days | 15 | 55 | 125 |
| UI/UX days | 30 | 60 | 100 |
| QA days | 30 | 70 | 140 |
| Production/design days | 40 | 80 | 150 |
| **Total person-days** | **405** | **835** | **1,610** |
| Team (people) | 1 engineer, 1 artist/animator, part-time UI, QA, producer | 2 engineers, 1 artist, 1 animator/VFX, 1 UI, QA, producer | 3-4 engineers, 2 artists, 1 animator, 1 VFX, 1 UI, 2 QA, producer + designer |
| Duration (calendar) | ~6-7 months | ~7-8 months | ~9-10 months |
| **Development cost, USD card** | **$117,200** | **$238,400** | **$461,750** |
| **Development cost, THB card** | **฿1,667,500** | **฿3,390,000** | **฿6,567,500** |
| Live-ops per month (person-days) | 30 | 73 | 148 |
| **Live-ops per month, USD card** | **$8,430** | **$20,500** | **$41,500** |
| **Live-ops per month, THB card** | **฿120,000** | **฿292,000** | **฿591,000** |
| Live-ops content | 1 species or coat event per month | 2 species per month, seasonal migration, Wild Trial rotation | + biome every quarter, 2 events per month |
| Main risks | Fails the Pokémon/Palworld audience goal; weak D28 | Animation and VFX volume, signature balance, team UI on phones | Scope creep, performance, schedule; launch later into a moving market |

Totals are computed in a script from the rows above (sum of days × rate). The comparison doc's cost index (A 1.0, B 2.0) is the ratio of these totals. Premium does **not** include combat, so full Scope C costs at least 3.9× Lean plus the combat work (AI, balance, combat animation, counsel review), which is not estimated here.

## 3. Where money is worth spending (OPINION)
| Spend on | Why |
|---|---|
| **Creature animation and personality** (idles, signatures, size behaviours) | It's what makes a collectible feel alive and worth showing; it drives screenshots and trading |
| **Grand migration and Ancient Visit VFX** | The viral, shareable moment; makes the schedule an event |
| **Server-authoritative trading and data safety** | One dupe or rollback can kill a trading economy |
| **Mobile performance** | Most Roblox play is on phones (VERIFY current share before launch) |
| **Onboarding (first 5 minutes)** | D1 is decided there |

| Don't spend on (yet) | Why |
|---|---|
| Combat systems | D-005, IP proximity, and the cost multiplier (Scope C) |
| More than 12 species at launch | Depth (sizes, coats, signatures) beats breadth until retention is proven |
| Full voice or music licensing | Low return on Roblox |
| A 4th biome at launch | Better as the first big update (a reason to return) |

## 4. Phasing (Balanced)
1. **Prototype (4-6 weeks, ~60 person-days, ~$17k USD card):** the smallest test in [PROTOTYPE_TEST_PLAN](PROTOTYPE_TEST_PLAN.md). **Go/no-go gate.**
2. **Vertical slice (8 weeks):** 1 biome, all systems.
3. **Content and polish (3-4 months).**
4. **Closed alpha (4 weeks).** **Gate:** D1/D7 targets.
5. **Launch.**

Spend only in phase order. No phase starts before the previous gate passes and the owner approves (roadmap rule).

## 5. Not included and still needed
- **Legal:** an IP and trademark search on the title and species names, plus counsel review of companion presentation, mechanics and monetisation (see [OWNER_FINAL_DECISIONS](OWNER_FINAL_DECISIONS.md) F-12). Budget a separate line; get a quote.
- **Marketing:** Roblox sponsored experiences or ads, creator partnerships.
