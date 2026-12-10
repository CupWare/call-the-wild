# Visible and hidden traits: generation and security (V4, PROPOSED)

**Owner requirements:**
1. Some traits may be visible. The rare gameplay traits must be undetectable from outside, so exploiters can't find them on wild creatures.
2. Two creatures of the same species, size and coat look identical if they differ only in hidden traits.

## 1. Trait set (reconciled with the V3 traits)
A creature rolls **two independent slots**: a visible trait (or none), and a hidden trait (or none). Independence means a visible trait reveals nothing about the hidden slot.

| Trait | Slot | Chance | Effect (owned creatures only) | Was |
|---|---|---|---|---|
| **Night Glow** | Visible | 1 in 40 (2.5%) | Glows at night; +60% income at night | V3 trait, unchanged |
| **Thrifty** | Hidden | 1 in 30 (3.33%) | +30% own sanctuary income | V3, unchanged |
| **Herdmate** | Hidden | 1 in 50 (2%) | +4% income to same-zone creatures (cap +20%) | V3 (was 1 in 40) |
| **Keen** | Hidden | 1 in 60 (1.67%) | Spots Ambush creatures and hidden nodes at 2× range; +15% precision | Merges V3 "Keen Caller" (its Call-hold bonus stays for migration) |
| **Swift** | Hidden | 1 in 60 | −15% special-ability cooldown | New |
| **Resilient** | Hidden | 1 in 60 | −15% damage taken | New |
| **Fortunate** | Hidden | 1 in 80 (1.25%) | +20% gathering materials and relic drops for the owner | New |

- Hidden slot total: **11.58%**. Visible slot: 2.5%. Both together: 0.29%.
- The V3.2.2 rarity module must move to two slots (new `gen_version`). Existing mint records keep their own version, and their numbers never change.
- Future visible traits are allowed (owner's choice) as long as each one is a **separate, independent slot**.

## 2. Generation and reveal
1. **Spawn.** The server rolls species, z, coat, visible trait, hidden trait and temperament once. The hidden trait goes into a server-only table keyed by creature id, in a ModuleScript under ServerScriptService that is never replicated.
2. **Wild.** The replicated model carries only what players can see anyway: species, scale (from z), coat, visible trait, and the current animation state.
3. **Capture.** In one atomic server step, the server creates the ownership record and the mint record, with the hidden trait stored plus `revealed = false`. The client gets a sealed card: species, size, coat, visible trait, and "Hidden trait: ?".
4. **Inspect.** The client sends `Inspect(creatureId)`. The server checks ownership, rate (1 per second), and that the creature exists and isn't in a trade. It sets `revealed = true` (once), then returns the **stored** trait. Nothing is ever rolled here: repeated inspections return the same value.
5. **Afterwards.** Once revealed, the trait shows on the owner's card and in trade offers.

## 3. Dormant-in-the-wild rule
**Hidden traits have no effect until the creature is owned.**
- A wild Resilient creature takes normal damage.
- A wild Swift creature uses normal timings.
- Capture probability never includes the hidden trait.
- Wild AI doesn't read it.

Otherwise damage numbers, attack rhythm or capture failure rates would leak it. The server tests assert that wild combat and capture functions are never passed the hidden trait.

## 4. What must never carry an undisclosed hidden trait
| Channel | Rule |
|---|---|
| Instance attributes, tags, names, ValueObjects on wild models | None hold trait data. Model names are random ids |
| Replicated folders (Workspace, ReplicatedStorage) | No per-creature data beyond the visible fields |
| RemoteEvent/RemoteFunction payloads | The serializer has a field allowlist. `hiddenTrait` is sent only from `Inspect` and to the owner after reveal |
| Inventory sync to the owner | Sends `hiddenTrait = nil` while `revealed = false` |
| Trade offers | Sealed creatures show "Sealed"; a revealed trait is shown honestly |
| Debug output, error messages, analytics events sent to clients | No trait fields. Server analytics only |
| Client caches, saved UI state | Can't cache what was never sent |
| Visual effects, sounds, animation speed | None tied to a hidden trait, in the wild or after capture (the owner sees it as a badge on the card only) |

## 5. Threat model: inspecting before capture
| Attacker goal | Attack | Defence |
|---|---|---|
| Read a wild creature's hidden trait | Dump replicated instances, attributes or memory | Data never replicated (§2, §4) |
| Same | Sniff remote traffic | Allowlisted serializer; the trait isn't in any message about wild creatures |
| Same | Call `Inspect` on a wild creature's id | The server checks ownership; a creature with no owner is rejected and rate-limited |
| Infer the trait from behaviour | Measure damage, cooldowns, capture rate | Dormant rule (§3); wild stats identical |
| Infer it from the visible trait | Correlation | Independent rolls; a statistical test in CI (χ² over 1M generated creatures) |
| Reroll by re-inspecting | Spam `Inspect` | Value is stored, never rolled; the first reveal is logged |
| Sell a "sealed" creature already inspected | Lie in trade | `revealed` is server state, shown truthfully |
| Capture then cancel, to scan many creatures | Capture/release loop | Each capture consumes a relic; release is logged; the trait is still unknown until inspected |
| Read data through a compromised alt in the same party | Party share | Party gets capture priority only, never trait data |

**Exploit testing:** before launch, a pen-test pass with a client-side script dumper on a staging place ([ROBLOX_TECHNICAL_ARCHITECTURE_V4 §5](ROBLOX_TECHNICAL_ARCHITECTURE_V4.md#5-security)).
