# Size randomization: the signature mechanic

Status: **PROPOSED** (D-008, D-009). Approved requirement: D-002.
Simulation: [tools/sim/size_sim.py](../../tools/sim/size_sim.py), output in [size_sim_output.txt](../../tools/sim/size_sim_output.txt).

## 1. Goals (from owner requirements)
Random, permanent, server-controlled, tamper-proof, visible, comparable, economically meaningful, balanced, extremes possible but genuinely rare, per-species distributions allowed.

## 2. Options considered
| Model | How | Verdict |
|---|---|---|
| Uniform (e.g. 0.5-3.0×) | Every size equally likely | **Rejected.** A 2.85× would be 1 in 17, so "rare" sizes flood the market. |
| Weighted tiers only (roll a tier, then uniform inside) | Discrete table | Works, but sizes bunch at tier edges and there's no single "how rare is *this exact* size" number. |
| Normal distribution | size = 1 + σz | Symmetric in *absolute* size, so 0.5× and 1.5× are equally rare. Feels wrong (halving is a bigger deal than +50%) and can go ≤ 0. |
| **Log-normal (recommended)** | size = e^(σz), z ~ N(0,1) | Median 1.00×. Symmetric in *ratio*: 2× is exactly as rare as 0.5×. Never ≤ 0. One parameter per species. Exact percentile for any size. |
| Log-normal mixture (body + fat tail) | Two σ's | More "wow" variety at the same rarity, but harder to explain and verify. Keep as a fallback if playtests find extremes too samey. |

## 3. The recommended model
```
z            = server RNG standard normal (Random.new() seeded per server, Box-Muller)
sizeRoll     = clamp(exp(σ_species · z), 0.25, 4.0)     -- stored, 3 decimals
percentile   = Φ(z)                                      -- stored, 6 decimals
sizeClass    = lookup(percentile)                        -- derived, also stored for fast queries
distVersion  = 1                                         -- stored; bump if σ or bands ever change
```
- **σ per species** = the "variance" field in the species catalog: Low 0.15, **Standard 0.20 (default)**, High 0.25. Variance changes how *dramatic* the spread looks, not how *rare* each class is.
- **Size classes use percentile, not raw size**, so a "Colossal" is equally rare for every species, and all value and income rules read one table.

### Size classes (percentile bands, symmetric)
| Class | Percentile band | Odds | Size range σ=0.15 | **σ=0.20** | σ=0.25 | Income × |
|---|---|---|---|---|---|---|
| Microscopic | < 0.01% | 1 in 10,000 | 0.25-0.57× | 0.25-0.48× | 0.25-0.39× | 5 |
| Pocket | 0.01-0.1% | 1 in 1,111 | 0.57-0.63× | 0.48-0.54× | 0.39-0.46× | 2.5 |
| Tiny | 0.1-1% | 1 in 111 | 0.63-0.71× | 0.54-0.63× | 0.46-0.56× | 1.5 |
| Small | 1-15% | 1 in 7 | 0.71-0.86× | 0.63-0.81× | 0.56-0.77× | 1.1 |
| Normal | 15-85% | 7 in 10 | 0.86-1.17× | 0.81-1.23× | 0.77-1.30× | 1.0 |
| Large | 85-99% | 1 in 7 | 1.17-1.42× | 1.23-1.59× | 1.30-1.79× | 1.1 |
| Huge | 99-99.9% | 1 in 111 | 1.42-1.59× | 1.59-1.86× | 1.79-2.17× | 1.5 |
| Colossal | 99.9-99.99% | 1 in 1,111 | 1.59-1.75× | 1.86-2.10× | 2.17-2.53× | 2.5 |
| Titanic | > 99.99% | 1 in 10,000 | 1.75-4.0× | 2.10-4.0× | 2.53-4.0× | 5 |

(Small-side and Pocket-side bounds from the simulation run; full tables in the output file.)

### How rare are specific sizes? (σ = 0.20)
| Size | Odds |
|---|---|
| ≥ 2.0× or ≤ 0.5× | 1 in 3,782 |
| ≥ 2.5× | 1 in 433,130 |
| ≥ 2.85× (owner's example) | 1 in ~12.2 million |
| ≥ 3.0× | 1 in ~50.6 million |

So the owner's 2.85× example is a **server-news, record-board, once-in-months** event, as intended. For a **High-variance** species (σ=0.25), 2.85× is 1 in ~71,000: a good lever for a "wild-size" species to market an update.

### Verification
10,000,000 simulated rolls at σ=0.20: every class frequency within 5 standard errors of its target (self-check asserts pass). Observed range 0.35-2.90×, median 1.000×.

## 4. Supply check (economy)
At an assumed **1,000,000 rolls/day** (≈ 25k DAU × 40 claims, all species): ~100 Titanic + ~100 Microscopic per day **across all species and tiers**. A Titanic of a *specific Legendary* species ≈ 1 in 10,000 × 1 in 280 ≈ 1 in 2.8M rolls ≈ one every ~3 days game-wide at that volume. Rare enough to be headline news, frequent enough that people believe it can happen.

## 5. Permanence and integrity
- Rolled **only** in `CreatureService.generate()` on the server. The client never sends a size.
- Stored on the creature record at birth; no code path writes `sizeRoll`, `percentile`, `sizeClass` or `distVersion` after creation (enforced by a unit test that scans for writes, and by the data layer exposing creatures read-only except for allowed mutable fields: stage clock, spot, nickname, lock).
- `distVersion` lets us change σ or bands **for future rolls only**. Old creatures keep their stored class forever; the inspection card shows "Size class (v1)" only if versions ever differ.
- RNG: one `Random.new()` per server, seeded by Roblox (default seed), never exposed. Rolls are not predictable from client-visible info.

## 6. What the player sees
- **In the world:** creature scale = speciesBaseScale × sizeRoll × stageScale (Young 0.6, Adult/Elder 1.0). Giants are visibly giant in the herd.
- **Inspection card:** "1.94× · Colossal · Top 0.06% of Clovertails", with a bar showing where it sits on the bell curve, and the species record ("Server record 2.31× · Global record 2.77×").
- **Compare:** select two creatures → side-by-side card with size, class, percentile, coat, trait, rarity score.
- **Info button** ("Size odds"): the class table above. We publish our odds even though free rolls don't legally require it [S07], because transparency builds trade trust.

## 7. Effect on value
- **Income:** class multiplier (table above). Extreme *either way* earns more, so tiny creatures are as valuable as giant ones.
- **Trading:** rarity score multiplies class odds (see [CREATURE_SYSTEM](CREATURE_SYSTEM.md#5-rarity-score)).
- **Status:** Records Board ranks exact sizes per species.

## 8. Growth is separate (D-011)
Growth stages change visual scale (Young 0.6) and income, **never** `sizeRoll`. Comparisons and records always use the adult-equivalent size (`sizeRoll`). A Young Titanic is still a Titanic.

## 9. Open questions
- Should class names avoid "Huge"/"Titanic" (used by another game, IP-06)? Q-07.
- Is σ=0.20 visually distinct enough between Normal and Large? Playtest (A-11).
