"""V4.2 trait validation (PROPOSED values; every number an ASSUMPTION until owner approval and playtests).

Replaces the V4.1 reading of tools/sim/v4_1/trait_rarity.py (which quoted table B) with table C throughout, and adds:
  1. Table C supply: tiers, copies, per-trait supply, ownership at 30/90/180 days per play style, with and
     without full inspection
  2. Visual traits from a species spawn model (habitats, spawn timers, eligibility, conditional chance)
  3. Mechanical sims of the four unique traits: Herdcaller, Echo, Kindred, Wildheart
  4. Combined stacking: size, visual, hidden, growth, species ability, supports, habitat; soft caps
Run:  python tools/sim/v4_2/trait_validation.py   -> trait_validation_output.txt   (~1 min)
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
L = []
say = L.append
R0 = random.Random(42)
TIERS = ["Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythical"]

# ------------------------------------------------------------ shared assumptions
TABLE_C = [0.62, 0.25, 0.095, 0.03, 0.0045, 0.0005]          # recommended hidden tier table
EVENT_SHARE, BOSS_PER_1000 = 0.05, 3.0
BOSS_TABLE = [0, 0, 0.60, 0.28, 0.10, 0.02]
STYLE = {"Casual": (0.50, 1.3, 0.33), "Regular": (0.35, 4.0, 1.0), "Dedicated": (0.15, 12.0, 3.0)}  # share, catches/d, h/d
INSPECT = {"all inspected": {"Casual": 1.0, "Regular": 1.0, "Dedicated": 1.0},
           "partial (ASSUMPTION)": {"Casual": 0.60, "Regular": 0.80, "Dedicated": 0.95}}
HIDDEN_TIER = {"Common": ["Hardy", "Forager", "Homebody", "Steady"], "Uncommon": ["Keen", "Swift", "Herdmate"],
               "Rare": ["Thrifty", "Iron Will", "Pathfinder", "Gentle Hands"],
               "Epic": ["Fortune Keeper", "Pack Leader", "Second Wind"],
               "Legendary": ["Eternal Bond", "Echo", "Tamer's Calm"], "Mythical": ["Wildheart", "Kindred", "Herdcaller"]}


def event_table(d):
    w = [p * (2 if i >= 3 else 1) for i, p in enumerate(d)]
    return [x / sum(w) for x in w]


def tier_p_per_inspection(d=TABLE_C):
    e = event_table(d)
    return [(1 - EVENT_SHARE) * d[i] + EVENT_SHARE * e[i] for i in range(6)]


# ------------------------------------------------------------ 1. table C supply
def part1():
    say("## 1. Hidden traits, table C (recommended): supply and ownership")
    say("Table C: " + ", ".join(f"{t} {p:.2%}" for t, p in zip(TIERS, TABLE_C)) +
        f". Events stamp {EVENT_SHARE:.0%} of catches (Epic+ x2); Guardians add {BOSS_PER_1000:.0f} captures/day per "
        "1,000 daily players on the Guardian table. Catches per player per day: Casual 1.3, Regular 4, Dedicated 12 "
        "(ASSUMPTION from the V4 relic sim; play-style shares 50/35/15%).")
    p = tier_p_per_inspection()
    for scen, insp in INSPECT.items():
        inspected = sum(s * c * insp[k] for k, (s, c, _) in STYLE.items()) * 1000
        catches = sum(s * c for s, c, _ in STYLE.values()) * 1000
        say(f"\n### Scenario: {scen}. Inspected per day per 1,000 daily players: {inspected:,.0f} of {catches:,.0f} "
            f"catches (sealed backlog grows by {catches - inspected:,.0f}/day and stays latent supply)")
        say("| Tier | Chance per inspection | Copies/day | Copies after 180 d | Per trait after 180 d | "
            "Casual owns >=1: 30 / 90 / 180 d | Regular | Dedicated |")
        say("|---|---|---|---|---|---|---|---|")
        for i, t in enumerate(TIERS):
            day = inspected * p[i] + BOSS_PER_1000 * BOSS_TABLE[i]
            own = {k: "/".join(f"{1 - (1 - p[i]) ** (c * insp[k] * d):.0%}" for d in (30, 90, 180))
                   for k, (_, c, _) in STYLE.items()}
            say(f"| {t} | {p[i]:.3%} | {day:,.1f} | {day * 180:,.0f} | {day * 180 / len(HIDDEN_TIER[t]):,.0f} | "
                f"{own['Casual']} | {own['Regular']} | {own['Dedicated']} |")
    reg = 1 - (1 - p[5]) ** (4 * 180)
    cas = 1 - (1 - p[5]) ** (1.3 * 180)
    say(f"\nReading (table C, all inspected): by day 180 a Regular owns a Mythical-tier hidden trait with chance "
        f"{reg:.0%}, a Casual {cas:.0%}. A Legendary-tier trait: Regular "
        f"{1 - (1 - p[4]) ** 720:.0%}, Casual {1 - (1 - p[4]) ** 234:.0%}. Ownership chances ignore trading.")
    return p


# ------------------------------------------------------------ 2. visual traits from a spawn model
SPECIES = [  # id, tier, habitat, rig
    ("Clovertail", "Common", "Meadow", "Quad-S"), ("Bumbleboar", "Uncommon", "Meadow", "Quad-S"),
    ("Dandelynx", "Rare", "Meadow", "Quad-S"), ("Sunstag", "Epic", "Meadow", "Quad-L"),
    ("Reedwhistle", "Common", "Wetland", "Bird"), ("Lilypaw", "Uncommon", "Wetland", "Quad-S"),
    ("Mossmoose", "Rare", "Wetland", "Quad-L"), ("Tidewing", "Epic", "Wetland", "Bird"),
    ("Pinecub", "Common", "Pine Ridge", "Quad-S"), ("Barkbeak", "Uncommon", "Pine Ridge", "Bird"),
    ("Ridgehorn", "Rare", "Pine Ridge", "Quad-L"), ("Grovehorn", "Legendary", "Pine Ridge", "Quad-L"),
]
# spawns per hour per biome (ASSUMPTION): points x 3600/(respawn timer + 120 s average occupancy), V4 temperament §5
SPAWN_RATE = {"Common": 8 * 3600 / 180, "Uncommon": 4 * 3600 / 240, "Rare": 3 * 3600 / 420, "Epic": 3.0,
              "Legendary": 1.0}
BIOME_TIME = {"Meadow": 0.45, "Wetland": 0.30, "Pine Ridge": 0.25}   # player time share (ASSUMPTION: unlock order)
VISUAL = {  # tier, chance conditional on an eligible species, eligibility
    "Verdant": ("Uncommon", 0.030, lambda s: s[2] in ("Meadow", "Pine Ridge")),
    "Luminous": ("Uncommon", 0.025, lambda s: s[2] in ("Meadow", "Wetland")),
    "Frostbound": ("Rare", 0.010, lambda s: s[2] in ("Pine Ridge", "Wetland")),
    "Ironhide": ("Rare", 0.040, lambda s: s[3] == "Quad-L"),   # V4.1 had 1%: see the reading below
    "Aurum": ("Legendary", 0.0005, lambda s: True),
    "Astral": ("Mythical", 0.00005, lambda s: True),
}


def species_shares():
    spawn = {s[0]: SPAWN_RATE[s[1]] for s in SPECIES}              # per biome per hour (every biome same layout)
    biome_tot = {b: sum(spawn[s[0]] for s in SPECIES if s[2] == b) for b in BIOME_TIME}
    glob = {s[0]: spawn[s[0]] / sum(spawn.values()) for s in SPECIES}
    capt = {s[0]: BIOME_TIME[s[2]] * spawn[s[0]] / biome_tot[s[2]] for s in SPECIES}
    return glob, capt


def part2():
    say("\n## 2. Visual traits from a species spawn model")
    glob, capt = species_shares()
    say("Spawn model (ASSUMPTION): every biome has 8 Common, 4 Uncommon, 3 Rare spawn points (respawn 60/120/300 s "
        "after the creature leaves, ~120 s average occupancy), Epics 3/h per biome, Grovehorn 1/h per server. "
        "Captures follow player time per biome (Meadow 45%, Wetland 30%, Pine Ridge 25%) and the spawn mix inside "
        "the biome; capture difficulty by tier is ignored (players spend more relics on rarer species, not fewer catches).")
    say("| Species | Tier | Habitat | Share of wild spawns (server) | Share of captures |")
    say("|---|---|---|---|---|")
    for s in SPECIES:
        say(f"| {s[0]} | {s[1]} | {s[2]} | {glob[s[0]]:.2%} | {capt[s[0]]:.2%} |")
    assert abs(sum(glob.values()) - 1) < 1e-9 and abs(sum(capt.values()) - 1) < 1e-9
    say("\n| Visual trait | Tier | Chance if eligible | Eligible species | Eligible share of spawns | "
        "Global chance per spawn | Global chance per capture |")
    say("|---|---|---|---|---|---|---|")
    tot_s = tot_c = 0
    for v, (t, p, ok) in VISUAL.items():
        el = [s for s in SPECIES if ok(s)]
        es, ec = sum(glob[s[0]] for s in el), sum(capt[s[0]] for s in el)
        tot_s += p * es
        tot_c += p * ec
        say(f"| {v} | {t} | {p:.3%} | {len(el)} | {es:.1%} | {p * es:.3%} (1 in {1 / (p * es):,.0f}) | {p * ec:.3%} |")
    say(f"| **Any visual trait** | | | | | **{tot_s:.2%}** | **{tot_c:.2%}** |")
    say("The V4.1 figure '~7.6%' summed the conditional chances as if every species were eligible for every trait; "
        f"the real global chance is {tot_s:.1%} per spawn.")
    catches180 = sum(s * c for s, c, _ in STYLE.values()) * 1000 * 180
    say(f"\n### Per-species supply after 180 days per 1,000 daily players ({catches180:,.0f} captures)")
    head = list(VISUAL)
    say("| Species | Captures | " + " | ".join(head) + " |")
    say("|---|---|" + "---|" * len(head))
    for s in SPECIES:
        n = catches180 * capt[s[0]]
        cells = [f"{n * VISUAL[v][1]:,.1f}" if VISUAL[v][2](s) else "-" for v in head]
        say(f"| {s[0]} | {n:,.0f} | " + " | ".join(cells) + " |")
    q = sum(glob[s[0]] for s in SPECIES if s[3] == "Quad-L")
    say(f"Reading: the four Quad-L species are only {q:.1%} of spawns and rare themselves. At the V4.1 chance of 1% "
        f"Ironhide was 1 in {1 / (0.01 * q):,.0f} spawns: rarer in practice than its Rare label and close to Aurum "
        f"(Legendary, 1 in 2,000). At the proposed 4% it's 1 in {1 / (0.04 * q):,.0f}, in the same range as "
        "Frostbound. An Astral Grovehorn: about "
        f"{catches180 * capt['Grovehorn'] * 0.00005:.2f} per 180 days per 1,000 daily players, a true grail.")
    return glob, capt


# ------------------------------------------------------------ 3. unique mechanics
def p_odds(base, dev, h, cond=1.0, cap=0.95):
    odds = base / (1 - base) * dev * (1 + 2 * (1 - h) ** 1.5) * min(2.0, cond)
    return min(cap, odds / (1 + odds))


def herdcaller():
    say("\n### 3a. Herdcaller: a second calm capture per migration herd")
    say("Model: a herd passes every 6 min; players join 60% of herds while online (ASSUMPTION); calm capture of a "
        "Follower (tiers 62/30/8% Common/Uncommon/Rare) with a Field Relic at full health, herd bonus x1.5. "
        "Herdcaller adds one more attempt on another Follower in the same herd; it can never target the Leader.")
    f_tiers = {"Common": (0.62, .45), "Uncommon": (0.30, .32), "Rare": (0.08, .20)}
    p_catch = sum(w * p_odds(b, 1.0, 1.0, 1.5) for w, b in f_tiers.values())
    say("| Style | Herds joined/day | Herd catches/day | V4.1 rule: extra per herd | Increase | "
        "Proposed: 1 extra per hour of play | Increase |")
    say("|---|---|---|---|---|---|---|")
    inc = {}
    for k, (_, c, h) in STYLE.items():
        herds = h * 10 * 0.6
        extra_v41, extra_new = herds * p_catch, h * p_catch
        inc[k] = (extra_v41 / c, extra_new / c)
        say(f"| {k} | {herds:.1f} | {herds * p_catch:.1f} | +{extra_v41:.1f} (+{herds:.0f} relics) | +{extra_v41 / c:.0%} | "
            f"+{extra_new:.2f} (+{h:.1f} relics) | +{extra_new / c:.0%} |")
    say(f"Calm-capture chance per attempt: {p_catch:.0%}. **Finding:** the V4.1 rule (a second capture in every herd) "
        f"adds about +{inc['Regular'][0]:.0%} catches for anyone who joins migrations: far above any stat trait and "
        "directly inflating supply. **Proposed fix:** one extra calm capture per hour of play (any herd), about "
        f"+{inc['Regular'][1]:.0%} catches for every play style. Still the best economic trait, but bounded.")
    return inc


SPECIALS = {"Burrow Rush (dash + daze 2 s)": dict(dmg=200, control=2.0, aoe=1),
            "Tusk Sweep (arc, stagger 1.5 s, 3 targets)": dict(dmg=200, control=1.5, aoe=3)}
ENEMY = {"Brute": dict(hp=1400, every=2.6, dmg=120, dodge=0.9, n=1, res=0.0, eva=0.0),
         "Swarm of 3": dict(hp=260, every=1.4, dmg=22, dodge=0.3, n=3, res=0.0, eva=0.05),
         "Skirmisher": dict(hp=700, every=1.8, dmg=45, dodge=0.5, n=1, res=0.0, eva=0.35),
         "Boss (Elder Bumbleboar)": dict(hp=6000, every=2.2, dmg=140, dodge=0.85, n=1, res=0.75, eva=0.0)}


def fight(enemy, special, echo=None, kindred=(), cdr=0.0, dmg=1.0, prec=0.0, aoe_basic=1, R=R0):
    """Proposed V4.2 rules:
    - one control per special: a special and everything it triggers (Echo, Kindred) apply at most one control
    - control DR: a control landing within 4 s of the previous one on the same enemy lasts 50%, a third is ignored
    - bosses resist `res` of every control duration
    echo: None | "all" (V4.1: repeats on every target) | "primary" (proposed: repeats on the primary target only)
    kindred: support verbs; each support strikes the primary target for 40 x dmg; Glow/Sniff also mark
    (+10% damage taken for 4 s). Supports never add a second control. (A first pass with 60 on every target
    made Kindred the best trait in 3 of 4 fights.)
    aoe_basic: targets of each auto-attack (size role); specials keep their own target count."""
    e = ENEMY[enemy]
    hp = [e["hp"]] * e["n"]
    disabled = [0.0] * e["n"]
    recent = [[] for _ in range(e["n"])]
    mark_until = 0.0
    t, t_hit, t_spec, t_att, taken, ctl = 0.0, 0.0, 1.0, 1.5, 0.0, 0.0
    queue = []

    def control(i, dur, now):
        recent[i][:] = [x for x in recent[i] if now - x < 4.0]
        k = len(recent[i])
        f = (1.0, 0.5)[k] if k < 2 else 0.0
        recent[i].append(now)
        disabled[i] = max(disabled[i], now + dur * f * (1 - e["res"]))

    def mk():
        return 1.10 if t < mark_until else 1.0

    def special_hit(now):
        nonlocal mark_until
        alive = [i for i, x in enumerate(hp) if x > 0][:special["aoe"]]
        for i in alive:
            hp[i] -= special["dmg"] * dmg * mk()
            control(i, special["control"], now)
        for verb in kindred:
            if alive:
                hp[alive[0]] -= 40 * dmg * mk()
            if verb in ("Glow", "Sniff"):
                mark_until = now + 4.0
        return alive[:1] if echo == "primary" else alive

    while t < 300 and any(x > 0 for x in hp):
        t = round(t + 0.1, 1)
        if t >= t_hit:
            t_hit = t + 1.2
            for i in [i for i, x in enumerate(hp) if x > 0][:aoe_basic]:
                if R.random() >= e["eva"] * (1 - prec):
                    hp[i] -= 45 * dmg * mk()
        if t >= t_spec:
            t_spec = t + 10 * (1 - cdr)
            targets = special_hit(t)
            if echo:
                queue.append((t + 1.0, targets))
        for q in [q for q in queue if q[0] <= t]:
            queue.remove(q)
            for i in q[1]:
                hp[i] -= special["dmg"] * 0.4 * dmg * mk()
        for i in range(e["n"]):
            if hp[i] > 0 and t < disabled[i]:
                ctl += 0.1 / e["n"]
        if t >= t_att:
            t_att = t + e["every"]
            for i in range(e["n"]):
                if hp[i] > 0 and t >= disabled[i] and not (R.random() < e["dodge"] * 0.75):
                    taken += e["dmg"]
    return t, taken, ctl / t


def avg_fight(n=300, **kw):
    r = [fight(**kw) for _ in range(n)]
    return sum(x[0] for x in r) / n, sum(x[1] for x in r) / n, sum(x[2] for x in r) / n


def echo_kindred():
    say("\n### 3b. Echo and 3c. Kindred: duel sim with real mechanics (not % scores)")
    say("Model: auto-attack 45 every 1.2 s, special every 10 s x (1 - CDR), the enemy can't attack while controlled; "
        "player dodges 75% of telegraphed hits. Proposed rules: **one control per special** (Echo and Kindred never "
        "add a second stun), **control DR** (a control within 4 s of the previous one lasts 50%, a third is ignored), "
        "bosses resist 75% of control duration. A first pass with an 8 s DR window made faster cooldowns *worse* "
        "(a special's own daze got halved), so the window is 4 s, shorter than any cooldown. 300 fights per row. "
        "Iron Will (Rare) is the comparison.")
    rows = [("No trait", {}), ("Echo V4.1: repeats on every target", {"echo": "all"}),
            ("Echo proposed: repeats on the primary target only", {"echo": "primary"}),
            ("Kindred, supports Glow + Shove", {"kindred": ("Glow", "Shove")}),
            ("Kindred, supports Sniff + Dig", {"kindred": ("Sniff", "Dig")}),
            ("Kindred Glow+Shove + CDR 35%", {"kindred": ("Glow", "Shove"), "cdr": 0.35}),
            ("No trait + CDR 35% (reference)", {"cdr": 0.35})]
    res = {}
    for enemy in ("Brute", "Swarm of 3", "Boss (Elder Bumbleboar)"):
        sp = "Tusk Sweep (arc, stagger 1.5 s, 3 targets)" if enemy == "Swarm of 3" else "Burrow Rush (dash + daze 2 s)"
        say(f"\n**{enemy}, special {sp}**")
        say("| Trait | Time to win (s) | Damage taken | Enemy controlled |")
        say("|---|---|---|---|")
        base = None
        for name, kw in rows:
            tt, tk, cu = avg_fight(enemy=enemy, special=SPECIALS[sp], **kw)
            base = base or (tt, tk)
            res[(enemy, name)] = (tt, tk)
            say(f"| {name} | {tt:.1f} | {tk:.0f} ({tk / base[1] - 1:+.0%}) | {cu:.0%} |")
        say(f"| Iron Will (Rare), for comparison | {base[0]:.1f} | {base[1] * 0.86:.0f} (-14%) | - |")
    return res


def wildheart():
    say("\n### 3d. Wildheart: points to the nearest existing notable creature once per biome visit")
    say("Model: a biome holds 15 wild creatures; 'notable' = Tiny-or-smaller or Huge-or-larger size (2.0%) or a "
        "Rare+ visual trait (~0.4% of spawns): 2.4% each. A 12-minute visit sees ~25 creatures pass through; "
        "without help a player spots a notable one they pass with chance 55% (sizes are hard to judge at range) "
        "and another player gets there first 30% of the time (ASSUMPTIONS). Wildheart marks the nearest notable "
        "present at visit start, for the owner only.")
    R = random.Random(7)
    N = 200000

    def run(avail):
        tot = 0
        for _ in range(N):
            present = sum(R.random() < 0.024 for _ in range(15))
            passing = sum(R.random() < 0.024 for _ in range(10))
            if present and R.random() < avail:
                f = 1 if R.random() < 0.9 else 0          # marked target reached first 90% of the time
                f += sum(R.random() < 0.55 * 0.7 for _ in range(present - 1 + passing))
            else:
                f = sum(R.random() < 0.55 * 0.7 for _ in range(present + passing))
            tot += f
        return tot / N
    a = run(0.0)
    say("| Rule | Notable creatures found per visit | Change |")
    say("|---|---|---|")
    say(f"| Without Wildheart | {a:.3f} | - |")
    out = {}
    for name, avail in (("V4.1: once per biome visit", 1.0), ("Proposed: once per 30 min of play (~40% of visits)", 0.4)):
        b = run(avail)
        out[name] = b / a - 1
        say(f"| {name} | {b:.3f} | {b / a - 1:+.0%} |")
    say("Wildheart creates no creatures (it points at what already spawned), so global supply of notable creatures "
        "is unchanged; it shifts who finds them. Epic/Legendary species spawns stay announced to everyone "
        "(temperament doc §4); Wildheart covers only size and visual-trait notables, which aren't announced. "
        "Once per visit gives its owner most of the notable finds on a busy server, so the proposal limits it.")
    return out


# ------------------------------------------------------------ 4. stacking
def soft(raw, cap):
    """Diminishing returns: linear at first, approaches cap; never exceeds it."""
    return cap * (1 - math.exp(-raw / cap))


SOURCES = {  # additive bonus sources per stat at their maximum (PROPOSED)
    "damage": [("tier Legendary", .20), ("size Titanic/Microscopic perk", .30), ("growth Elder", .10),
               ("Eternal Bond (hidden L)", .09), ("support Shove x2 (cap +30%)", .30), ("habitat: none", 0.0)],
    "damage reduction": [("size Titanic body mass", .09), ("Ironhide (visual R, charges/area)", .12),
                         ("Iron Will (hidden R, <50% HP)", .14), ("support (none gives DR)", 0.0)],
    "cooldown reduction": [("size Microscopic", .45), ("Swift (hidden U)", .08), ("support: none", 0.0)],
    "evasion": [("size Microscopic", .36)],
    "gathering": [("Verdant (visual U)", .12), ("Forager (hidden C)", .08), ("support Dig x2 (cap +30%)", .30),
                  ("habitat: none", 0.0)],
    "trait income": [("Aurum (visual L)", .15), ("Thrifty (hidden R)", .20), ("Herdmate neighbours (cap +10%)", .10)],
}
CAPS = {"damage": .50, "damage reduction": .30, "cooldown reduction": .35, "evasion": .25, "gathering": .60,
        "trait income": .40}
INCOME_MULT = {"size (Titanic/Microscopic)": 2.5, "coat (Aurora)": 5.0, "growth Elder": 1.25,
               "habitat level 20 (+10%/level)": 3.0}


def part4():
    say("\n## 4. Combined attribute stacking")
    say("Rule change proposed: within each stat, bonuses **add** (they no longer multiply), and the sum passes "
        "through a soft cap: effective = cap x (1 - e^(-raw/cap)). Small stacks are almost linear; big stacks "
        "approach the cap but never exceed it. Traits act from the **lead** only (income traits from the display "
        "spot); support creatures contribute only their verb bonus.")
    say("| Stat | Max raw (all sources) | Old hard cap result | Soft cap result | Cap | One typical source alone -> soft |")
    say("|---|---|---|---|---|---|")
    for stat, src in SOURCES.items():
        raw = sum(v for _, v in src)
        one = max(v for _, v in src)
        say(f"| {stat} | +{raw:.0%} ({', '.join(f'{n} {v:+.0%}' for n, v in src if v)}) | +{min(raw, CAPS[stat]):.0%} | "
            f"+{soft(raw, CAPS[stat]):.0%} | +{CAPS[stat]:.0%} | +{one:.0%} -> +{soft(one, CAPS[stat]):.0%} |")
    say("\n**Capture probability** (Rare target, Field Relic, full health; condition multipliers multiply, "
        "total capped x2.0, probability capped 95%):")
    say("| Conditions | Multiplier | P(catch) |")
    say("|---|---|---|")
    for name, m in [("none", 1.0), ("bait", 1.5), ("bait + Tamer's Calm (x1.15)", 1.5 * 1.15),
                    ("bait + unaware + dazed (Kindred Glow)", 1.5 * 1.3 * 1.2),
                    ("everything: bait, unaware, dazed, Tamer's Calm", 1.5 * 1.3 * 1.2 * 1.15)]:
        say(f"| {name} | x{m:.2f} -> x{min(2.0, m):.2f} | {p_odds(.20, 1.0, 1.0, m):.0%} |")
    say("\n**Sanctuary income** per creature, relative to a plain Normal Standard Adult (base 1.00; V3.2 tables):")
    plain = 1.0
    full = 1.0
    for v in INCOME_MULT.values():
        full *= v
    trait_hard, trait_soft = 1 + min(.45, .40), 1 + soft(.45, .40)
    say(f"| Build | Income |\n|---|---|\n| Plain | {plain:.2f} |\n| Size x coat x growth x habitat maxed | {full:.1f} |"
        f"\n| ... plus Thrifty + Aurum + Herdmate (soft-capped +{soft(.45, .40):.0%}) | {full * trait_soft:.1f} |")
    say(f"Traits add at most +{soft(.45, .40):.0%} on top of the existing V3 income multipliers "
        f"(x{full:.0f} for a maxed Titanic Aurora Elder on a level-20 habitat). Traits are not the income outlier; "
        "the V3 coat (Aurora x5) and size (x2.5) multipliers are, and they were already simulated in V3.2.2.")


def builds():
    say("\n### 4b. Is any build best at everything? (duel sim, soft caps, Burrow Rush special)")
    say("Every combat build is a **Legendary Elder with two Adult supports**, so only size, visual trait, hidden "
        "trait and support verbs differ (comparing a maxed Legendary with a plain Common only shows that tier and "
        "growth matter). The plain Common is listed as a reference. Size roles from SIZE_AND_ABILITY_SCALING_V4.")
    LE = .20 + .10   # Legendary tier + Elder growth, shared chassis
    B = {  # dmg, cdr, dr, eva, prec, aoe: summed raw bonuses before the soft cap
        "Reference: plain Normal Common Adult": dict(dmg=0.0, cdr=0, dr=0, eva=0, prec=0, aoe=1, kin=(), echo=None,
                                                     gat=0, cap=1, inc=1),
        "Titanic + Echo, Shove supports": dict(dmg=LE + .30 + .30, cdr=0, dr=.09, eva=0, prec=0, aoe=3, kin=(),
                                               echo="primary", gat=0, cap=1, inc=2.5 * 1.25),
        "Titanic, no hidden trait, Shove supports": dict(dmg=LE + .30 + .30, cdr=0, dr=.09, eva=0, prec=0, aoe=3,
                                                         kin=(), echo=None, gat=0, cap=1, inc=2.5 * 1.25),
        "Microscopic + Kindred, Glow+Sniff supports": dict(dmg=LE, cdr=.45, dr=0, eva=.36, prec=.75, aoe=1,
                                                           kin=("Glow", "Sniff"), echo=None, gat=0, cap=1.2,
                                                           inc=2.5 * 1.25),
        "Microscopic, no hidden trait, Glow+Sniff supports": dict(dmg=LE, cdr=.45, dr=0, eva=.36, prec=.75, aoe=1,
                                                                  kin=(), echo=None, gat=0, cap=1.2, inc=2.5 * 1.25),
        "Microscopic + Echo, Glow+Sniff supports": dict(dmg=LE, cdr=.45, dr=0, eva=.36, prec=.75, aoe=1, kin=(),
                                                        echo="primary", gat=0, cap=1.2, inc=2.5 * 1.25),
        "Tiny + Swift, Glow supports": dict(dmg=LE, cdr=.27 + .08, dr=0, eva=.22, prec=.45, aoe=1, kin=(), echo=None,
                                            gat=0, cap=1.2, inc=1.35 * 1.25),
        "Huge + Ironhide + Iron Will": dict(dmg=LE + .18, cdr=0, dr=.05 + .12 + .14, eva=0, prec=0, aoe=2, kin=(),
                                            echo=None, gat=0, cap=1, inc=1.35 * 1.25),
        "Normal + Verdant + Pathfinder, Dig supports": dict(dmg=LE, cdr=0, dr=0, eva=0, prec=0, aoe=1, kin=(),
                                                            echo=None, gat=.12 + .30, cap=1, inc=1.25),
        "Colossal + Aurum + Thrifty, Aurora coat (display)": dict(dmg=LE + .25, cdr=0, dr=.08, eva=0, prec=0, aoe=3,
                                                                  kin=(), echo=None, gat=0, cap=1,
                                                                  inc=1.75 * 5 * 1.25 * (1 + soft(.35, .40))),
        "Small + Tamer's Calm": dict(dmg=LE, cdr=.12, dr=0, eva=.10, prec=.20, aoe=1, kin=(), echo=None, gat=0,
                                     cap=1.5 * 1.15, inc=1.1 * 1.25),
    }
    say("| Build | Brute: time / taken | Swarm | Skirmisher | Boss | Gathering | Capture (Rare, bait) | Income |")
    say("|---|---|---|---|---|---|---|---|")
    best = {}
    sp = SPECIALS["Burrow Rush (dash + daze 2 s)"]
    for name, b in B.items():
        cells = []
        for enemy in ENEMY:
            tt, tk, _ = avg_fight(n=200, enemy=enemy, special=sp, echo=b["echo"], kindred=b["kin"],
                                  cdr=soft(b["cdr"], .35), dmg=1 + soft(b["dmg"], .50), prec=min(.9, b["prec"]),
                                  aoe_basic=b["aoe"])
            tk *= (1 - soft(b["dr"], .30)) * (1 - soft(b["eva"], .25))
            cells.append((tt, tk))
            if not name.startswith("Reference"):
                best.setdefault(enemy, []).append((tk, name))
        gat = soft(b["gat"], .60)
        capp = p_odds(.20, 1.0, 1.0, b["cap"] * 1.5)
        for k, v in (("gathering", gat), ("capture", capp), ("income", b["inc"])):
            if not name.startswith("Reference"):
                best.setdefault(k, []).append((-v, name))
        say(f"| {name} | " + " | ".join(f"{a:.0f} s / {c:.0f}" for a, c in cells) +
            f" | +{gat:.0%} | {capp:.0%} | x{b['inc']:.2f} |")
    winners = {k: min(v)[1] for k, v in best.items()}
    say("\nBest build per job (least damage taken in fights): " + "; ".join(f"{k}: {v}" for k, v in winners.items()))
    top = max(list(winners.values()).count(w) for w in winners.values())
    fights = {winners[e] for e in ENEMY}
    say(f"{len(set(winners.values()))} different builds win the {len(winners)} jobs; the most any build wins is {top}; "
        f"{len(fights)} different builds win the {len(ENEMY)} fights.")
    assert top <= len(winners) // 2, "one build wins more than half the jobs"
    return winners


if __name__ == "__main__":
    say("# Trait validation output (V4.2). Generated by tools/sim/v4_2/trait_validation.py. All values PROPOSED.")
    p = part1()
    part2()
    say("\n## 3. Unique trait mechanics (simulated mechanically, not converted to % scores)")
    herdcaller()
    echo_kindred()
    wildheart()
    part4()
    w = builds()
    # self-checks
    assert abs(sum(TABLE_C) - 1) < 1e-9 and abs(sum(p) - 1) < 1e-9 and abs(sum(BOSS_TABLE) - 1) < 1e-9
    assert all(soft(x, c) < c for x in (0.1, 1, 10) for c in (0.3, 0.5))
    assert p_odds(.20, 1.0, 1.0, 99) <= 0.95
    say("\nself-checks passed: tables sum to 1; soft caps never exceed their caps; capture never exceeds 95%; "
        "spawn and capture shares sum to 1; no build wins more than half the jobs")
    out = os.path.join(HERE, "trait_validation_output.txt")
    open(out, "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))
