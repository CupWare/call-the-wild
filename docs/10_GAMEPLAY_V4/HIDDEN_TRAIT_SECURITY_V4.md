# Visible and hidden traits: generation and security (V4, PROPOSED)

**Owner requirements:**
1. Some traits may be visible. The rare gameplay traits must be undetectable from outside, so exploiters can't find them on wild creatures.
2. Two creatures of the same species, size and coat look identical if they differ only in hidden traits.

## 1. Trait set
**Superseded in V4.1** by [TRAIT_RARITY_SYSTEM_V4_1](TRAIT_RARITY_SYSTEM_V4_1.md):
- two categories (visual, hidden), six tiers;
- 20 hidden and 6 visual traits.

The V4 list (Night Glow visible; Thrifty, Herdmate, Keen, Swift, Resilient, Fortunate hidden at 11.58%) is kept only as history. V3 mint records keep their own names and `gen_version`.

## 2. Generation and reveal (V4.1)
1. **Spawn.** The server rolls species, z, coat, **visual trait** and temperament. Only visible fields replicate. **No hidden trait exists yet.**
2. **Capture.** In one atomic step the server writes ownership and the mint record, including `hiddenTable` (standard, event or Guardian). The card shows "Hidden trait: sealed", with no tier.
3. **First valid inspection.** The server checks:
   - ownership;
   - the creature isn't in a trade or mid-inspection;
   - rate (1 per second);
   - no reveal record exists yet.

   It then rolls tier and trait from the stamped table, and writes the reveal record. (Capture only stamped the table name and version; this is the first and only moment the trait is generated.) It **commits the save before replying** (save-then-show).
4. **Later inspections** return the stored record and never roll.
5. **A sealed trade** moves the creature with no reveal record; the new owner's first inspection generates it.

## 3. Dormant-in-the-wild rule
Under V4.1 this holds by construction: **a wild creature has no hidden trait to leak.**
- Wild stats, AI and capture odds can't depend on something that doesn't exist.
- Visual traits do act in the wild. They're visible, so nothing leaks.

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
| Read a wild creature's hidden trait | Dump replicated instances, attributes or memory | Nothing to read: the trait isn't generated until the owner inspects (§2) |
| Same | Sniff remote traffic | Allowlisted serializer; the trait isn't in any message about wild creatures |
| Same | Call `Inspect` on a wild creature's id | The server checks ownership; a creature with no owner is rejected and rate-limited |
| Infer the trait from behaviour | Measure damage, cooldowns, capture rate | Dormant rule (§3); wild stats identical |
| Infer it from the visual trait | Correlation | Rolled at different times from independent tables; a statistical test in CI (χ² over 1M generated creatures) |
| Reroll by re-inspecting | Spam `Inspect` | Value is stored, never rolled; the first reveal is logged |
| Sell a "sealed" creature already inspected | Lie in trade | `revealed` is server state, shown truthfully |
| Capture then cancel, to scan many creatures | Capture/release loop | Each capture consumes a relic; release is logged; the trait is still unknown until inspected |
| Reroll by losing the save | Inspect, dislike the result, crash or hop servers before autosave | Save-then-show: the result is committed before the client sees it; a failed save means no reveal |
| Pick a good moment to inspect | Wait for an event, a time of day or a server | The table is stamped at capture; the server Random is not seeded from time or client data |
| Inspect during a trade | Race `Inspect` against `TradeConfirm` | A creature in a trade can't be inspected, and one mid-inspection can't be traded (per-creature lock) |
| Read data through a compromised alt in the same party | Party share | Party gets capture priority only, never trait data |

**Exploit testing:** before launch, a pen-test pass with a client-side script dumper on a staging place ([ROBLOX_TECHNICAL_ARCHITECTURE_V4 §5](ROBLOX_TECHNICAL_ARCHITECTURE_V4.md#5-security)).
