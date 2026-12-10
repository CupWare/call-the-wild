"""V4.0 balance simulations (PROPOSED values, every number an ASSUMPTION until playtested).

  1. size perk formulas   owner's M = min(1.35, 1 + 0.20|log2 s|) vs alternatives, on the real size distribution
  2. capture              multiplicative (owner) vs odds-form formula; table per device x health x difficulty
  3. combat               duel model: companion (size role x trait) vs 4 encounter archetypes; mobile vs PC dodge
  4. relic economy        materials in vs relics used: can a player keep exploring? do grades keep meaning?
  5. boss capture         four rules for a shared boss capture: fairness and supply
Run:  python tools/sim/v4/v4_balance.py   -> v4_balance_output.txt   (~1 min)
"""
import math
import os
import random
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v3_2"))
from balance_config import CFG, Z_CUTS, CLASSES, N  # noqa: E402

SIGMA = 0.20
L = []
say = L.append


def size_of(z):
    return math.exp(SIGMA * z)


# ------------------------------------------------------------------ 1. size perk
def m_owner(z):
    return min(1.35, 1 + 0.20 * abs(math.log2(size_of(z))))


def m_rank(z):
    """Alternative B: perk from how rare the size is (two-sided tail), so the whole class ladder is used.
    1.00 inside Normal (70%), then +0.05 per decade of rarity, capped at 1.30."""
    tail = 2 * N.cdf(-abs(z))
    if tail >= 0.30:
        return 1.0
    return min(1.30, 1.03 + 0.05 * math.log10(0.30 / tail))


def m_class(z):
    """Alternative C: a fixed step per size class (readable on the card)."""
    i = sum(1 for c in Z_CUTS if z >= c)
    return {0: 1.30, 1: 1.25, 2: 1.18, 3: 1.08, 4: 1.00, 5: 1.08, 6: 1.18, 7: 1.25, 8: 1.30}[i]


FORMULAS = {"A owner: 1+0.20|log2 s| (cap 1.35)": m_owner, "B rarity-based (cap 1.30)": m_rank,
            "C class steps (cap 1.30)": m_class}


def part1():
    say("## 1. Size perk formulas on the real size distribution (sigma 0.20)")
    say("| Size | z | Class | " + " | ".join(FORMULAS) + " |")
    say("|---|---|---|" + "---|" * len(FORMULAS))
    for s in (0.35, 0.50, 0.75, 0.90, 1.00, 1.25, 1.50, 2.00, 2.85):
        z = math.log(s) / SIGMA
        cls = CLASSES[sum(1 for c in Z_CUTS if z >= c)]
        say(f"| {s:.2f}x | {z:+.2f} | {cls} | " + " | ".join(f"{f(z):.3f}" for f in FORMULAS.values()) + " |")
    say("\nShare of all wild creatures reaching each perk level (exact, from the normal z):")
    say("| Formula | median perk | >= 1.05 | >= 1.10 | >= 1.20 | >= 1.30 |")
    say("|---|---|---|---|---|---|")
    zs = [N.inv_cdf((i + 0.5) / 200000) for i in range(200000)]
    for name, f in FORMULAS.items():
        ms = [f(z) for z in zs]
        say(f"| {name} | {st.median(ms):.3f} | " + " | ".join(f"{sum(m >= t for m in ms) / len(ms):.4%}"
                                                          for t in (1.05, 1.10, 1.20, 1.30)) + " |")
    say("\nReading: with sigma 0.20, 0.35x and 2.85x are 1-in-10^7 events; formula A gives 99% of creatures less than "
        "+15%, so size barely matters in play. B and C pay out by rarity class, so a 1-in-100 Huge feels different.")


# ------------------------------------------------------------------ 2. capture
DIFF = {"Common": .45, "Uncommon": .32, "Rare": .20, "Epic": .10, "Legendary": .05, "Elite": .04, "Guardian": .015}
DEV = {"Field": 1.0, "Copper": 1.5, "Verdant": 2.2, "Azure": 3.2, "Apex": 4.5, "Ancient": 6.0}
HEALTH = (1.0, 0.75, 0.50, 0.25, 0.10)
CAP = {"wild": 0.95, "Elite": 0.60, "Guardian": 0.35}


def m_health(h):
    return 1 + 2.0 * (1 - h) ** 1.5        # 100% -> x1, 50% -> x1.71, 10% -> x2.71


def p_mult(base, dev, h, cond=1.0):
    return min(1.0, base * dev * m_health(h) * cond)


def p_odds(base, dev, h, cond=1.0, cap=0.95):
    o = base / (1 - base) * dev * m_health(h) * cond
    return min(cap, o / (1 + o))


def part2():
    say("\n## 2. Capture probability")
    say("Odds form: odds = base/(1-base) x M_device x M_health x M_condition; P = odds/(1+odds), capped "
        "(wild 95%, Elite 60%, Guardian 35%). M_health = 1 + 2(1-h)^1.5. Never exceeds the cap however bonuses stack.")
    say("\n### Multiplicative (owner start) vs odds form, Rare (base 20%)")
    say("| Device | 100% mult | 100% odds | 25% mult | 25% odds | 10% mult | 10% odds |")
    say("|---|---|---|---|---|---|---|")
    for d, m in DEV.items():
        say(f"| {d} | {p_mult(.2, m, 1):.0%} | {p_odds(.2, m, 1):.0%} | {p_mult(.2, m, .25):.0%} | {p_odds(.2, m, .25):.0%} | "
            f"{p_mult(.2, m, .1):.0%} | {p_odds(.2, m, .1):.0%} |")
    say("Multiplicative hits 100% from Verdant at 25% health on a Rare: grades above that stop mattering.")
    for diff, base in DIFF.items():
        cap = CAP.get(diff, CAP["wild"])
        say(f"\n### {diff} (base {base:.1%}, cap {cap:.0%}); cells = P(catch) per attempt, (expected relics per catch)")
        say("| Device | " + " | ".join(f"{int(h * 100)}% HP" for h in HEALTH) + " |")
        say("|---|" + "---|" * len(HEALTH))
        for d, m in DEV.items():
            say(f"| {d} | " + " | ".join(f"{p_odds(base, m, h, cap=cap):.0%} ({1 / p_odds(base, m, h, cap=cap):.1f})"
                                       for h in HEALTH) + " |")
    say("\nPeaceful capture: Docile/Curious approached calmly with bait gives M_condition x1.5 at full health "
        f"(Common, Field: {p_odds(.45, 1, 1, 1.5):.0%}; Rare, Copper: {p_odds(.2, 1.5, 1, 1.5):.0%}). Condition bonuses "
        "are capped at x2.0 in total (bait x1.5, asleep/unaware x1.3, status x1.2), so stacking cannot trivialise rares.")


# ------------------------------------------------------------------ 3. combat
TIER_STAT = {"Common": 1.00, "Uncommon": 1.04, "Rare": 1.08, "Epic": 1.14, "Legendary": 1.20}
CAPS = {"dmg": 1.50, "dr": 0.30, "cdr": 0.35, "eva": 0.25}
TRAITS = {None: {}, "Swift": {"cdr": 0.15}, "Resilient": {"dr": 0.15}, "Keen": {"prec": 0.15}, "Fortunate": {},
          "Thrifty": {}}
ARCH = {  # hp, attack every s, dmg, dodgeable share, evasion vs imprecise, count
    "Brute (one big charger)": dict(hp=1400, every=2.6, dmg=120, dodge=0.9, eva=0.0, n=1, stagger=True),
    "Swarm (3 small biters)": dict(hp=260, every=1.4, dmg=22, dodge=0.3, eva=0.05, n=3, stagger=False),
    "Skirmisher (evasive darter)": dict(hp=700, every=1.8, dmg=45, dodge=0.5, eva=0.35, n=1, stagger=False),
}


def roles(z, perk, tier, trait):
    """Explicit per-ability formulas. Large side: power, range, knockback. Small side: cooldown, evasion, precision."""
    k = perk - 1.0
    big, small = (k, 0.0) if z > 0 else (0.0, k)
    t = TRAITS[trait]
    return {"dmg": min(CAPS["dmg"], TIER_STAT[tier] * (1 + 1.0 * big)),
            "kb": 1 + 4 * big,                          # knockback -> stagger chance vs chargers
            "aoe": 1 + min(2, int(10 * big)),           # targets hit by the basic attack (1..3)
            "cdr": min(CAPS["cdr"], 1.5 * small + t.get("cdr", 0)),
            "eva": min(CAPS["eva"], 1.2 * small),
            "prec": min(0.9, 2.5 * small + t.get("prec", 0)),   # ignores this share of enemy evasion
            "dr": min(CAPS["dr"], t.get("dr", 0) + 0.3 * big),  # big bodies shrug off chip damage
            "hit_taken": 1 + 0.6 * big}                 # big hitbox: harder to avoid area hits


def duel(z, perk, tier, trait, arch, dodge_p, R):
    a = ARCH[arch]
    r = roles(z, perk, tier, trait)
    hp_c = 700 * TIER_STAT[tier]
    hp_p = 500
    enemies = [a["hp"]] * a["n"]
    t, t_att, t_hit, t_spec, taken = 0.0, 0.0, 0.0, 0.0, 0.0
    cd = 10.0 * (1 - r["cdr"])
    while t < 180 and any(e > 0 for e in enemies):
        t += 0.1
        if t >= t_hit:                                   # companion auto-attack every 1.2 s
            t_hit = t + 1.2
            alive = [i for i, e in enumerate(enemies) if e > 0]
            for i in alive[:r["aoe"]]:
                if R.random() < a["eva"] * (1 - r["prec"]):
                    continue
                enemies[i] -= 45 * r["dmg"]
                if a["stagger"] and R.random() < 0.12 * (r["kb"] - 1):
                    t_att = max(t_att, t + 1.5)          # knockback interrupts the charger's wind-up
        if t >= t_spec:                                  # special on cooldown
            t_spec = t + cd
            alive = [i for i, e in enumerate(enemies) if e > 0]
            if alive:
                enemies[alive[0]] -= 200 * r["dmg"]
                if a["stagger"] and R.random() < min(0.8, 0.25 * r["kb"]):
                    t_att += 2.0                         # staggered: its next attack is delayed
        if t >= t_att:
            t_att = t + a["every"]
            for _ in range(sum(1 for e in enemies if e > 0)):
                if R.random() < a["dodge"] and R.random() < dodge_p:
                    continue                             # player dodged a telegraphed hit (companion repositions too)
                if R.random() < r["eva"]:
                    continue
                d = a["dmg"] * (1 - r["dr"]) * min(1.6, r["hit_taken"])
                if R.random() < 0.5:
                    hp_c -= d
                else:
                    hp_p -= d
                taken += d
        if hp_c <= 0 or hp_p <= 0:
            return 180.0, taken, False
    return t, taken, all(e <= 0 for e in enemies)


def part3():
    say("\n## 3. Combat: time to win (s) and damage taken, by size and trait (Common companion unless named)")
    say("Duel model, 400 fights per cell; perk from formula C; player dodge success 75% (mobile 70% vs PC 80% below).")
    sizes = (("Tiny 1 in 100", -2.6), ("Small", -1.5), ("Normal", 0.0), ("Large", 1.5), ("Huge 1 in 100", 2.6),
             ("Titanic 1 in 10k", 3.8))
    R = random.Random(4)
    for arch in ARCH:
        say(f"\n### {arch}")
        say("| Companion | no trait: win s / taken | Swift | Resilient | Keen |")
        say("|---|---|---|---|---|")
        for name, z in sizes:
            cells = []
            for tr in (None, "Swift", "Resilient", "Keen"):
                res = [duel(z, m_class(z), "Common", tr, arch, 0.75, R) for _ in range(400)]
                cells.append(f"{st.mean(x[0] for x in res):.0f} / {st.mean(x[1] for x in res):.0f}"
                             f"{'' if all(x[2] for x in res) else ' (' + format(1 - sum(x[2] for x in res) / 400, '.0%') + ' lose)'}")
            say(f"| {name} | " + " | ".join(cells) + " |")
        res = [duel(0, 1.0, "Legendary", None, arch, 0.75, R) for _ in range(400)]
        say(f"| *Normal Legendary, no trait* | {st.mean(x[0] for x in res):.0f} / {st.mean(x[1] for x in res):.0f} | | | |")
    say("\n### Environment interactions (binary, no simulation needed)")
    say("| Interaction | Tiny/Pocket | Small | Normal | Large | Huge+ |")
    say("|---|---|---|---|---|---|")
    say("| Burrow passage (hidden den, nook loot) | yes | yes | no | no | no |")
    say("| Shove log / boulder | no | no | light logs | logs | boulders, sealed gates |")
    say("| Rope bridge / thin ice | yes | yes | yes | slow | no |")
    say("\n### Mobile vs PC parity (Brute, Normal Common, no trait)")
    say("| Dodge success | Win s | Taken | Losses |")
    say("|---|---|---|---|")
    for lab, p in (("mobile 70% (ASSUMPTION)", .70), ("mobile with assist: 0.8 s telegraph + 0.35 s i-frames, 77%", .77),
                   ("PC 80% (ASSUMPTION)", .80)):
        res = [duel(0, 1.0, "Common", None, "Brute (one big charger)", p, R) for _ in range(2000)]
        say(f"| {lab} | {st.mean(x[0] for x in res):.1f} | {st.mean(x[1] for x in res):.0f} | {1 - sum(x[2] for x in res) / 2000:.1%} |")


# ------------------------------------------------------------------ 4. relic economy
def part4():
    say("\n## 4. Relic supply vs use (per hour of exploring, Meadow-tier player)")
    gather = {"fibre": 18, "ore": 5, "sap": 1.5}
    drops = 2.0
    want = 8
    make = {"Field": {"fibre": 3}, "Copper": {"fibre": 2, "ore": 2}, "Verdant": {"ore": 2, "sap": 2}}
    say(f"ASSUMPTIONS: {want} capture attempts/h wanted (6 Common/Uncommon, 2 Rare+); gathering per hour "
        f"{gather}; drops add {drops:.0f} Field Relics/h; recipes {make}.")
    say("| Plan | Field made/h | Copper made/h | Verdant made/h | Relics/h incl. drops | Attempts/h covered | Catches/h |")
    say("|---|---|---|---|---|---|---|")
    cover = []
    for plan, order in (("all Field", ["Field"]), ("Copper first, rest Field", ["Copper", "Field"]),
                        ("Verdant first, rest Field", ["Verdant", "Field"])):
        left, made = dict(gather), {k: 0.0 for k in make}
        for k in order:                                  # craft as many as the materials allow, in priority order
            n = min(left[r] / q for r, q in make[k].items())
            made[k] = n
            for r, q in make[k].items():
                left[r] -= n * q
        total = sum(made.values()) + drops
        cover.append(total / want)
        grade = 2.2 if made["Verdant"] else 1.5 if made["Copper"] else 1.0
        c = 6 * p_odds(.40, 1.0, .5) + 2 * p_odds(.2, grade, .5)
        say(f"| {plan} | {made['Field']:.1f} | {made['Copper']:.1f} | {made['Verdant']:.1f} | {total:.1f} | "
            f"{min(1, total / want):.0%} | {min(total, want) / want * c:.1f} |")
    say(f"Reading: relics cover {min(cover):.0%}-{max(cover):.0%} of the attempts a player wants, so normal "
        "exploring never stalls; a Verdant costs ~1.3 h of sap, so higher grades are a deliberate choice and keep a "
        "trade value. Azure+ come only from bosses, quests and rare nodes (not simulated here).")


# ------------------------------------------------------------------ 5. boss capture fairness
def part5():
    say("\n## 5. Shared boss capture: who ends up with it (8 players, 2,000 boss fights per rule)")
    say("Player damage shares vary 3:1 (ASSUMPTION). Eligible = dealt >= 5% of damage AND alive in the capture window.")
    R = random.Random(7)
    rules = ("A race: anyone may throw, first success wins",
             "B window: each eligible player gets 1 attempt, in random order; first success wins",
             "C personal: each eligible player rolls their own copy",
             "D contribution lottery: one capture, drawn weighted by damage share")
    say("| Rule | Boss copies per fight | Top-damage player's share of captures | Lowest-damage eligible player's share | Captures by spam-clickers |")
    say("|---|---|---|---|---|")
    for rule in rules:
        copies, top, low, spam, n = 0, 0, 0, 0, 2000
        for _ in range(n):
            dmg = [R.uniform(1, 3) for _ in range(8)]
            tot = sum(dmg)
            elig = [i for i in range(8) if dmg[i] / tot >= 0.05 and R.random() < 0.9]
            spammers = set(R.sample(range(8), 2))
            p = 0.12
            win = []
            if rule[0] == "A":
                for _ in range(40):
                    throwers = [i for i in range(8) if i in spammers or R.random() < 0.3]
                    R.shuffle(throwers)
                    hit = next((i for i in throwers if R.random() < p), None)
                    if hit is not None:
                        win = [hit]
                        break
            elif rule[0] == "B":
                order = elig[:]
                R.shuffle(order)
                win = next(([i] for i in order if R.random() < p * 2.5), [])
            elif rule[0] == "C":
                win = [i for i in elig if R.random() < p]
            else:
                if elig and R.random() < 0.85:
                    win = R.choices(elig, weights=[dmg[i] for i in elig])
            copies += len(win)
            top += sum(1 for i in win if dmg[i] == max(dmg))
            low += sum(1 for i in win if elig and dmg[i] == min(dmg[j] for j in elig))
            spam += sum(1 for i in win if i in spammers)
        say(f"| {rule} | {copies / n:.2f} | {top / max(1, copies):.0%} | {low / max(1, copies):.0%} | {spam / max(1, copies):.0%} |")
    say("Fair shares would be 12.5% each; spam-clickers are 2 of 8 players (25%).")


if __name__ == "__main__":
    say("# V4 balance output. Generated by tools/sim/v4/v4_balance.py. All values PROPOSED/ASSUMPTION.")
    for p in (part1, part2, part3, part4, part5):
        p()
    # self-checks
    assert all(p_odds(DIFF[d], DEV[k], h, 2.0, CAP.get(d, .95)) <= CAP.get(d, .95) + 1e-12
               for d in DIFF for k in DEV for h in HEALTH), "capture above cap"
    assert all(p_odds(b, m, 1.0) > 0.04 for b in (.45, .32, .2, .1, .05) for m in DEV.values()), "healthy capture impossible"
    for z in (-3.8, -1.5, 0, 1.5, 3.8):
        r = roles(z, m_class(z), "Legendary", "Swift")
        assert r["dmg"] <= CAPS["dmg"] and r["cdr"] <= CAPS["cdr"] and r["eva"] <= CAPS["eva"] and r["dr"] <= CAPS["dr"]
    say("\nself-checks passed: capture never above its cap with every bonus stacked; healthy capture always possible "
        "(>= 4% per attempt for wild creatures); every combat multiplier inside its cap for the strongest combination")
    out = os.path.join(HERE, "v4_balance_output.txt")
    open(out, "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))
