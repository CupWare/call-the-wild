# Milestones

| # | Milestone | Objective | Deliverables | Depends on | Effort | Risks | Completion criteria | Approval |
|---|---|---|---|---|---|---|---|---|
| M0 | Research & validation | Know market, risks, feasibility | Docs in 00/01, simulations, IP register | none | done (+ legal) | Research goes stale; legal cost | Docs exist with sources; legal searches commissioned | Owner |
| M1 | Design approved | Lock what we build | GDD v1.0, decision log updated, greybox feel-test report, 3 concept sheets, wireframes | M0 | 4 dev + 5 art days | Hook not fun in greybox → redesign | Owner approves D-008…D-021 (or alternatives); greybox: ≥ 5 of 6 testers want "one more herd" | Owner |
| M2 | Foundation | Safe data + generation | Rojo repo, CI, DataService, CreatureService, SizeMath tests, RemoteGate | M1 | 13 dev-days | ProfileStore integration issues | CI green; 1M-roll test passes; profile survives rejoin; no client-writable state | Owner (light) |
| M3 | Core prototype | Prove the core loop | Herd, Follower claims, Circle + Bond, placement, income, inspection card, Clovertail | M2 | 18.5 dev + 13 art | Network/claim feel on mobile | Playtest (6-8): median session ≥ 15 min, ≥ 80% understand Call without help, fun ≥ 4/5 | **Owner: go/no-go** |
| M4 | MVP | Full first version | 12 species, map, trading, progression, tutorial, records, collection UI | M3 | 30.5 dev + 44 art | Art throughput; trade bugs | All P0 tasks DONE; trade chaos test passes 20/20; tutorial ≤ 3 min | Owner |
| M5 | Alpha | Fun, balance, safety | Perf pass, exploit pass, analytics, balance v1 | M4 | 14 dev + 2 wk test | Economy off; mobile perf | Alpha D1 ≥ 30% (friendly testers); no P0 bugs; 30 FPS on target phone | Owner |
| M6 | Soft launch | Real-player validation | Passes, shop, Select eligibility, soft launch | M5 | 7.5 dev + 2-4 wk | Low discovery; policy issues | **Go/no-go:** D1 ≥ 25%, D7 ≥ 8%, ≥ 3 migrations/session, payer conversion ≥ 1% (all PROPOSED thresholds) | **Owner** |
| M7 | Global launch | Scale | Marketing kit, launch content, monitoring | M6 + title cleared | 7 dev + 8 art | Server load; exploits at scale | Launch runbook executed; no data-loss incidents in week 1 | Owner |
| M8 | Live ops | Sustain | Weekly species, monthly events, seasons | M7 | ongoing | Content treadmill | Weekly update shipped 4 weeks in a row; D30 stable | Owner |
