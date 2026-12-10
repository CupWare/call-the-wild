# IP distinctiveness v3

**Status: PROPOSED.** This is **not legal advice and not a clearance.** It records how our proposed systems differ from the best-known creature games, where the risks are, and what needs a qualified lawyer (patent and trademark) before launch. It extends the [IP risk register](../01_RESEARCH/IP_RISK_REGISTER.md) (IP-01…IP-13); proposed new entries are IP-14…IP-19.

## 1. Principle
We use **broad genre conventions**: collecting creatures, rarity, companions that follow you, habitats, trading. These are shared by countless games.

We do **not** reuse protected expression or distinctive implementations:
- creature designs, names or silhouettes;
- capture devices;
- UI layouts;
- maps, music or animations;
- signature systems.

Patents are different from copyright. A *mechanic* can be patented regardless of how original our art is. That is why §3 matters.

## 2. How our systems differ from the reference games
Comparisons are of **publicly visible game features** (OPINION, from general knowledge of the games). They are not a legal analysis.

| System | Pokémon (main series) | Palworld | Call the Wild (v3 proposal) |
|---|---|---|---|
| Creature designs | Iconic stylised monsters | Creature designs widely compared to Pokémon | Original real-animal-plus-plant hybrids (Clovertail, Grovehorn…), chunky **low-poly** style (D-025); kit-format sheets reviewed against IP-02 |
| Acquisition | Weaken in battle, then throw a capture device | Throw a capture sphere; combat optional | **No battle, no device, nothing thrown.** Shared herd: hold *Call* near a Follower (3 s), or **Pledge** to a Leader draw. Tracking finds a resting creature. |
| Individual variation | Natures, hidden stats, shiny variants | Passive skills, rare variants | **Permanent server-rolled size** (exact percentile), coats, traits, **provenance** (who called it, when, which herd) |
| Companions | Party creatures, some follow-me features | Pals follow, fight and work | Exactly one companion; **follows and uses one field verb**; never fights at launch; **never works** |
| Abilities | Battle moves, field moves in some titles | Combat skills, work suitability, mounts | **Four field verbs** (Sniff, Dig, Shove, Glow) gated by **size class**, so a Pocket creature and a Colossal one each have exclusive places |
| Summoning | Sent out from a device | Changed from throwing to holding during the case (S48) | **Whistle at your sanctuary gate:** the creature walks out on foot. No device, no throw. |
| Combat | Turn-based battles (core) | Real-time action combat | **None at launch.** Co-op **Wild Trials** use field verbs against the environment (calm, clear, guide) |
| Base | — | Base building, Pals work stations, crafting | **Sanctuary is a display garden:** creatures earn passively by being shown, no work assignments, no crafting (D-005) |
| Economy | Items, battles | Crafting, resources | Coins from display, trading with a write-ahead journal, size and coat rarity markets |
| Signature event | — | Raids | **Shared migration** every 6 min on a global clock; Grand Migrations at :00/:30 |
| Progression | Levels, evolution | Levels, tech tree | Sanctuary upgrades, habitat zones, **Kinship** (cosmetic only), Field Journal |
| UI | Recognisable menus and battle UI | Own UI | Original UI kit, inspection card with "1 in N", no battle UI |
| World | Regions with routes, towns, gyms | Open world islands | Compact **Ring Trail** hub with biome wedges; blocky low-poly world |

## 3. Patent risk areas (FACT where sourced; needs counsel)
| Area | What is known | Our design | Risk | Action |
|---|---|---|---|---|
| Capture by aiming and throwing an object at a creature | Nintendo/TPC's Tokyo suit against Pocketpair cites a Japanese patent about aiming and throwing at a character (S48); the case is reportedly still pending (S46) | No throwing, aiming or capture device at all | Low-medium (VERIFY) | Counsel review of the claim language vs "hold Call within 20 studs" |
| Summoning a creature from an item to fight | US 12,403,397 (summon a sub-character to battle): all claims rejected in a **non-final** reexamination (S47, S54); the outcome is not final and other countries differ | No summoning from items; no battle | Low (VERIFY) | Counsel review; keep the "walks out from sanctuary" design |
| Riding or gliding on creatures | Press reports a later Palworld patch changed gliding during the case (single outlet, VERIFY) | No riding, mounting or gliding at launch | Avoided | Don't add riding without counsel review |
| Shared spawn with weighted claim; random permanent size attribute | No known patent; not searched | Core mechanics | **Unknown** | Freedom-to-operate search (SOURCES "Gaps") |
| Companion follow + context ability at world nodes | Widespread genre convention; not searched | Core companion loop | Unknown, likely low | Include in the FTO search |

## 4. Trademark and copyright risk areas
- **Title "Call the Wild"** (IP-01): the trademark search is still open (CTW-0007).
- **Creature names** (IP-03): run a trademark search on all MVP names plus a check against existing creature games.
- **Size class words** "Huge" and "Titanic" (IP-06): still open. v2 placeholder alternatives are in [OWNER_DECISIONS_V2 OD-12](OWNER_DECISIONS_V2.md).
- **Marketing language:** do not use "Pokémon", "Pokémon-like" or "Palworld" in the experience title, description, thumbnails, ads or tags.
  - Pokémon fan games were removed from Roblox after rights-holder takedowns (S52).
  - The words are trademarks. Comparative or keyword use needs counsel's view.
  - Pitch the game on its own terms: "one-of-a-kind creatures that walk with you".
- **AI-generated concept art** (IP-12): keep it as reference only; final assets are made by our artists.

## 5. Proposed new IP register entries (add after approval)
| ID | Item | Risk | Mitigation |
|---|---|---|---|
| IP-14 | Companion summoning (Whistle) | Patent claims on summoning/sending out | No item or throw; walk-out from the sanctuary; counsel review |
| IP-15 | Field verbs and size-gated nodes | Unknown patents on context abilities | FTO search |
| IP-16 | Wild Trials (co-op events) | Raid-style event patents (unknown) | FTO search; non-combat design |
| IP-17 | Marketing keywords | Trademark misuse | Never name Pokémon or Palworld in store metadata or ads |
| IP-18 | Creature designs vs Pokémon/Palworld silhouettes | Copyright / trade dress | Silhouette review of each sheet against the top creature games before modelling |
| IP-19 | Future combat (if ever) | Highest patent proximity | Counsel review before design approval |

## 6. Needs qualified legal review before launch
1. Patent freedom-to-operate search: claim/call mechanic, random permanent size attribute, companion summon and follow, field abilities, shared spawn events (US, JP, EU).
2. Trademark search: title and all creature names (USPTO, EUIPO, UKIPO, JPO).
3. Review of marketing copy and thumbnails.
4. Before any combat, riding or capture-device feature: a dedicated patent review.

We do **not** claim any of the above is safe. Budget for legal review is an owner decision (OD3-10).
