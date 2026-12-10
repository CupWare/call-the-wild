# IP and policy risk register

> **This is not legal advice and the game is not legally cleared.** Items marked **LAWYER** need review by a qualified IP lawyer before launch. Risk: H/M/L = our rough estimate of likelihood × impact.

| ID | Item | What it is | Relevant existing works / rights | Why ours differs | Risk | Action |
|---|---|---|---|---|---|---|
| IP-01 | **Game title "Call the Wild"** | Working title | *The Call of the Wild* (Jack London novel, 1903, public domain). There is a well-known hunting game series with "Call of the Wild" in its title (theHunter: Call of the Wild; publisher trademark status unverified) | Different genre, but very close name in the *video games* class | **H** | **LAWYER** + trademark search (USPTO/EUIPO/UKIPO) before any marketing. Prepare 3 alternative titles (see [OPEN_QUESTIONS](../08_HANDOFF/OPEN_QUESTIONS.md)) |
| IP-02 | Creature designs and silhouettes | 12 MVP species | Pokémon, Palworld, Grow a Garden pets, Adopt Me pets, other creature IPs | Designed from real animals + plants, original combinations, silhouette test against known creatures ([art guidelines](../04_UX_AND_ART/CREATURE_ART_GUIDELINES.md)) | M | Originality review per creature (checklist in art guidelines); keep design history files as evidence of independent creation |
| IP-03 | Creature names | e.g. Clovertail, Reedwhistle | Trademarked creature names; dictionary words | Compound English words, not "-mon"/franchise patterns | M | Trademark search per name before launch; keep a name registry |
| IP-04 | Capture/claim mechanic | Hold Call near a creature; weighted draw for Leader | Nintendo patent family asserted against Palworld (capture by throwing an item; "summon and battle", which got a non-final USPTO rejection Apr 2026) [S33][S34][S35] | No thrown capture item, no battle, no summoning creatures to fight; claim is a proximity hold + lottery | M | **LAWYER** freedom-to-operate search on capture/claim patents in US/JP/EU |
| IP-05 | Randomized permanent size attribute | Size roll with classes | Grow a Garden pet weight/huge [S20], Fisch weight [S27], general RNG-stat games | Genre convention; our math and class system are our own | L-M | Patent search (no known patent found in this first pass; we did not do a professional search) |
| IP-06 | "Huge" / "Titanic" size class words | Size class names | PS99 uses "Huge" and "Titanic" for pet tiers (from general knowledge, VERIFY) | Ordinary English words, but same words in the same genre could look derivative | M | Consider renaming to more distinctive class names (e.g. "Towering", "Mammoth"). Owner decision Q-07 |
| IP-07 | Rarity coats | Dusk, Gilded, Aurora | "Golden/Rainbow/Shiny" in many games | Distinct names and look | L | None beyond art review |
| IP-08 | Shared migration event | Visible herd crossing server | Server spawn events are common | No known patent found; implementation original | L | Include in FTO search with IP-04 |
| IP-09 | UI, icons, fonts | All UI | Copying another game's UI | Original UI kit; fonts must be Roblox-provided or licensed | L | Asset license log |
| IP-10 | Audio | Music and SFX | Copyrighted music | Use Roblox-licensed audio library or commissioned/licensed tracks only | M | Asset license log with license per file |
| IP-11 | Third-party code | ProfileStore and other open-source libraries | Licenses (e.g. Apache/MIT) | Comply with license notices | L | `THIRD_PARTY_NOTICES.md` when code lands |
| IP-12 | AI-generated concept images | 29 concept images made with Codex's image generator ([gallery](../04_UX_AND_ART/CONCEPT_GALLERY.md)) | Copyright offices (e.g. the US Copyright Office) have said purely AI-generated material may not be protectable (VERIFY current guidance); generators can echo existing designs | Used only as concept references; final in-game assets modeled by our artist; every image still passes the originality checklist | M | **LAWYER** on ownership of AI-assisted assets; never ship raw AI images as final assets or marketing without review |
| IP-13 | Art style reference (D-025) | Low-poly, blocky style inspired by games such as Deepwoken | A general art style is usually not protectable, but copying specific assets, landmarks, UI or a recognizable scene could be (VERIFY) | We take shape language only; our creatures, places and UI are our own | Low | Never trace or import its assets; image prompts don't name other games |

## Policy risks (Roblox platform, not IP)
| ID | Item | Rule | Our approach | Risk |
|---|---|---|---|---|
| PO-01 | Paid random items | Must disclose all outcomes and odds before purchase; restricted users (`ArePaidRandomItemsRestricted`) can't use them; luck boosts must be explained numerically [S07] | No paid random items on core content. The only paid random thing is the Stampede Horn (server-wide migration), with full odds UI and PolicyService gating | M |
| PO-02 | Trading paid items | Users with `IsPaidItemTradingAllowed = false` must not trade outcomes of paid random items or other paid items [S07] | Tag every creature with `paidOrigin`; block tagged creatures in trades for those users | M |
| PO-03 | Under-16 eligibility | Select requires verified creator, 2SV, fee or Premium, engagement evaluation, Moderate-or-lower maturity [S08] | Plan for it in Phase 6 | M |
| PO-04 | Real-money trading | Roblox ToS prohibits off-platform trading for real money (VERIFY exact wording) | No coin packs (D-016), trade logs, rate limits, report tool | M |
| PO-05 | Regional pricing arbitrage | Price differences between regions can be exploited through trades/gifts [S18] | If regional pricing is enabled, paid items stay non-tradable or are checked by price level | L |
| PO-06 | Chat-gated social | Chat requires age checks [S10] | Social systems work without chat | L |
