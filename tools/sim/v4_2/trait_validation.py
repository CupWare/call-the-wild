"""V4.2 / V4.2.1 trait validation (PROPOSED values; every number an ASSUMPTION until owner approval and playtests).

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


# ------------------------------------------------------------ 2b. single-slot visual trait generation (V4.2.1)
VISUAL_ORDER = ["Verdant", "Luminous", "Frostbound", "Ironhide", "Aurum", "Astral"]   # fixed order = test vectors


def visual_weights(sp):
    """Chance of each eligible visual trait for one species; the rest is 'none'. One categorical draw."""
    w = [(v, VISUAL[v][1]) for v in VISUAL_ORDER if VISUAL[v][2](sp)]
    none = 1 - sum(p for _, p in w)
    assert none > 0.5, "eligible chances must leave room for 'none'"
    return w, none


def roll_visual(sp, u):
    """Server generation at wild spawn. u = one uniform draw in [0,1) from the server Random, used once.
    Returns one trait name or None. Same u -> same result, so a stored result can't be rerolled by re-calling."""
    acc = 0.0
    for v, p in visual_weights(sp)[0]:
        acc += p
        if u < acc:
            return v
    return None


def part2b(glob, capt):
    say("\n## 2b. Single-slot visual trait generation (V4.2.1)")
    say("Rule: at wild spawn the server makes **one** categorical draw over the species' eligible traits plus "
        "'none'. P(trait | species) = its chance if eligible, else 0; P(none | species) = 1 - sum of eligible "
        "chances. At most one visual trait by construction; stored in the mint record, never rolled again. "
        "Because the draw uses the same per-trait chances, the V4.2 global figures are unchanged.")
    combos = {}
    for s in SPECIES:
        key = tuple(v for v, _ in visual_weights(s)[0])
        combos.setdefault(key, []).append(s[0])
    say(f"\n{len(combos)} eligibility combinations across the 12 species:")
    say("| Eligible traits | Species | P(none) | " + " | ".join(VISUAL_ORDER) + " |")
    say("|---|---|---|" + "---|" * len(VISUAL_ORDER))
    for key, names in combos.items():
        sp = next(s for s in SPECIES if s[0] == names[0])
        w, none = visual_weights(sp)
        d = dict(w)
        say(f"| {', '.join(key)} | {', '.join(names)} | {none:.4%} | " +
            " | ".join(f"{d[v]:.3%}" if v in d else "-" for v in VISUAL_ORDER) + " |")
    # tests: every species, 400k draws each; frequencies match; never two traits; ineligible never appears
    R = random.Random(2101)
    N = 400000
    worst = 0.0
    for s in SPECIES:
        w, none = visual_weights(s)
        cnt = {}
        for _ in range(N):
            r = roll_visual(s, R.random())
            cnt[r] = cnt.get(r, 0) + 1
        allowed = {v for v, _ in w} | {None}
        assert set(cnt) <= allowed, f"{s[0]} got an ineligible trait {set(cnt) - allowed}"
        for v, p in w + [(None, none)]:
            sd = math.sqrt(p * (1 - p) / N)
            z = abs(cnt.get(v, 0) / N - p) / sd if sd else 0
            worst = max(worst, z)
            assert z < 5, (s[0], v, cnt.get(v, 0) / N, p)
    for s in SPECIES:                                # boundaries: u just below/above each cumulative edge
        acc = 0.0
        for v, p in visual_weights(s)[0]:
            assert roll_visual(s, acc) == v and roll_visual(s, acc + p - 1e-12) == v
            acc += p
        assert roll_visual(s, acc) is None and roll_visual(s, 0.999999) is None
    tot_s = sum(glob[s[0]] * (1 - visual_weights(s)[1]) for s in SPECIES)
    tot_c = sum(capt[s[0]] * (1 - visual_weights(s)[1]) for s in SPECIES)
    say(f"\nTests passed: 12 species x {N:,} draws each; every frequency within 5 standard errors of its chance "
        f"(worst {worst:.1f}); no ineligible trait ever drawn; exact boundary checks on every cumulative edge. "
        f"Global chance of any visual trait: **{tot_s:.2%} per spawn, {tot_c:.2%} per capture** (same as V4.2), "
        f"so **{1 - tot_s:.2%} of spawns have none**.")
    return tot_s, tot_c


# ------------------------------------------------------------ 3a. Herdcaller attempts (V4.2.1)
HC = dict(minutes_per_token=60, bank_cap=1, daily_grants=4)


def herdcaller_tokens(events, persist=True, hc=HC):
    """events: list of (t_seconds, kind) with kind in {'act', 'join', 'leave', 'use'} for one UTC day.
    A minute counts as active if the player acted (moved, attacked, gathered...) during it while online;
    minutes with no action (AFK) never count.
    Active minutes accrue in the server profile; tokens are granted every 60 active minutes, at most
    4 grants per UTC day and at most 1 banked. 'use' spends a banked token. Returns (granted, used, banked).
    persist=False models a naive per-session implementation (no profile counter, no caps) for the exploit test."""
    if not persist:
        hc = dict(hc, daily_grants=10**9, bank_cap=10**9)
    active_min, granted, used, banked = 0, 0, 0, 0
    online, last_min = False, None
    for t, kind in sorted(events):
        if kind == "join":
            online = True
            if not persist:
                active_min = 59                              # naive: "first hour" counter starts nearly full
        elif kind == "leave":
            online = False
        elif kind == "act" and online:
            m = int(t // 60)
            if m != last_min:
                active_min += 1
                last_min = m
            if active_min >= hc["minutes_per_token"]:
                active_min -= hc["minutes_per_token"]
                if granted < hc["daily_grants"] and banked < hc["bank_cap"]:
                    granted += 1
                    banked += 1
        elif kind == "use" and online and banked:
            banked -= 1
            used += 1
    return granted, used, banked


def herdcaller():
    say("\n### 3a. Herdcaller: one additional calm capture **attempt** per active hour (V4.2.1 wording)")
    f_tiers = {"Common": (0.62, .45), "Uncommon": (0.30, .32), "Rare": (0.08, .20)}
    p_catch = sum(w * p_odds(b, 1.0, 1.0, 1.5) for w, b in f_tiers.values())
    say("Rules (PROPOSED):")
    say("- **Eligibility:** Herdcaller creature is the active lead; the player is inside a herd's calm-capture "
        "window, has already used that herd's normal calm attempt, and targets a Follower (never the Leader).")
    say("- **Active time:** a minute counts only if the player moved or acted during it; counted on the "
        "server and stored in the profile, so leaving and rejoining neither resets nor speeds it up.")
    say("- **Grant:** one attempt per 60 active minutes; **at most 4 per UTC day**; **at most 1 banked**. A banked "
        "attempt doesn't expire, but no more accrue while one is banked.")
    say(f"- **Cost and odds:** consumes one relic; normal calm-capture odds (Field Relic, herd bonus: {p_catch:.0%} "
        "on average). A failed attempt is spent. Not a guaranteed capture.")
    # tests on event traces
    def trace(minutes_active, idle_after=0, rejoin_every=None, use_each=True):
        ev, t = [(0, "join")], 0
        for m in range(minutes_active):
            t = m * 60 + 30
            ev.append((t, "act"))
            if rejoin_every and m % rejoin_every == rejoin_every - 1:
                ev += [(t + 1, "leave"), (t + 2, "join")]
            if use_each and m % 60 == 59:
                ev.append((t + 5, "use"))
        ev.append((t + 60 * idle_after + 10, "leave"))
        return ev
    tests = [("Plays 3 h actively, uses each attempt", trace(180), (3, 3)),
             ("Plays 30 min, then idles 8 h online (AFK)", trace(30, idle_after=480), (0, 0)),
             ("Plays 2 h, never uses attempts", trace(120, use_each=False), (1, 0)),
             ("Plays 10 h actively", trace(600), (4, 4)),
             ("Plays 2 h, rejoins every 5 min", trace(120, rejoin_every=5), (2, 2))]
    say("\n| Test trace | Granted | Used | Expected | Result |")
    say("|---|---|---|---|---|")
    for name, ev, exp in tests:
        g, u, b = herdcaller_tokens(ev)
        ok = (g, u) == exp
        assert ok, (name, g, u, exp)
        say(f"| {name} | {g} | {u} | {exp[0]} granted, {exp[1]} used | pass |")
    g_naive = herdcaller_tokens(trace(120, rejoin_every=5), persist=False)[0]
    say(f"| Same rejoin trace, naive per-session counter (what not to build) | {g_naive} | - | must exceed 2 to show "
        f"the exploit | {'exploit reproduced' if g_naive > 2 else 'no exploit'} |")
    assert g_naive > 2
    say("\n| Style | Active h/day (ASSUMPTION) | Attempts/day | Extra catches/day | Base catches | Increase |")
    say("|---|---|---|---|---|---|")
    inc = {}
    for k, (_, c, h) in STYLE.items():
        att = min(HC["daily_grants"], h)              # expected attempts with the cap
        inc[k] = att * p_catch / c
        say(f"| {k} | {h} | {att:.2f} | {att * p_catch:.2f} | {c} | +{inc[k]:.0%} |")
    say("Python tests check the counting rule only. Whether a Roblox server enforces it (profile writes, "
        "server hops, clock handling) can only be tested in Roblox.")
    return inc


# ------------------------------------------------------------ 3b/3c. combat with per-target marks (V4.2.1)
SPECIALS = {"Burrow Rush (dash + daze 2 s)": dict(dmg=200, control=2.0, aoe=1),
            "Tusk Sweep (arc, stagger 1.5 s, 3 targets)": dict(dmg=200, control=1.5, aoe=3)}
ENEMY = {"Brute": dict(hp=1400, every=2.6, dmg=120, dodge=0.9, n=1, res=0.0, eva=0.0),
         "Swarm of 3": dict(hp=260, every=1.4, dmg=22, dodge=0.3, n=3, res=0.0, eva=0.05),
         "Skirmisher": dict(hp=700, every=1.8, dmg=45, dodge=0.5, n=1, res=0.0, eva=0.35),
         # solo share of a 4-player boss: a quarter of its health, it turns to you every 4th attack
         "Boss share (Elder Bumbleboar, 1 of 4 players)": dict(hp=1500, every=8.8, dmg=140, dodge=0.85, n=1,
                                                               res=0.75, eva=0.0)}
MARK = dict(bonus=0.10, dur=4.0)


def fight(enemy, special, echo=None, kindred=(), cdr=0.0, dmg=1.0, prec=0.0, aoe_basic=1, dr=0.0, eva=0.0,
          comp_hp=700.0, R=R0, log=None):
    """One fight. Rules (PROPOSED): one control per special; control DR 4 s; bosses resist `res` of control;
    Echo repeats on the primary target only; Kindred supports strike the primary target for 40 power each;
    a Glow or Sniff support **marks the primary target only** (+10% damage taken, 4 s, refreshes, never stacks).
    Enemy hits go to player (500 HP) or companion (comp_hp) at random; the fight is lost if either reaches 0.
    Returns (duration, damage received, won, damage dealt)."""
    e = ENEMY[enemy]
    hp = [e["hp"]] * e["n"]
    disabled = [0.0] * e["n"]
    recent = [[] for _ in range(e["n"])]
    mark = [-1.0] * e["n"]                    # per-target mark expiry time
    t, t_hit, t_spec, t_att, taken, dealt = 0.0, 0.0, 1.0, 1.5, 0.0, 0.0
    hp_p, hp_c = 500.0, comp_hp
    queue = []

    def hurt(i, amount):
        nonlocal dealt
        full = amount * (1 + MARK["bonus"] if t < mark[i] else 1.0)
        a = min(full, hp[i])                      # overkill isn't counted as damage output
        hp[i] -= a
        dealt += a
        if log is not None:
            log.append((t, i, full, t < mark[i]))

    def control(i, dur, now):
        recent[i][:] = [x for x in recent[i] if now - x < 4.0]
        k = len(recent[i])
        f = (1.0, 0.5)[k] if k < 2 else 0.0
        recent[i].append(now)
        disabled[i] = max(disabled[i], now + dur * f * (1 - e["res"]))

    while t < 300 and any(x > 0 for x in hp):
        t = round(t + 0.1, 1)
        if t >= t_hit:
            t_hit = t + 1.2
            for i in [i for i, x in enumerate(hp) if x > 0][:aoe_basic]:
                if R.random() >= e["eva"] * (1 - prec):
                    hurt(i, 45 * dmg)
        if t >= t_spec:
            t_spec = t + 10 * (1 - cdr)
            alive = [i for i, x in enumerate(hp) if x > 0][:special["aoe"]]
            for i in alive:
                hurt(i, special["dmg"] * dmg)
                control(i, special["control"], t)
            if alive:
                p = alive[0]
                for verb in kindred:
                    if hp[p] > 0:
                        hurt(p, 40 * dmg)
                    if verb in ("Glow", "Sniff"):
                        mark[p] = t + MARK["dur"]        # refresh, not stack
                if echo:
                    queue.append((t + 1.0, p))
        for q in [q for q in queue if q[0] <= t]:
            queue.remove(q)
            if hp[q[1]] > 0:
                hurt(q[1], special["dmg"] * 0.4 * dmg)
        if t >= t_att:
            t_att = t + e["every"]
            for i in range(e["n"]):
                if hp[i] > 0 and t >= disabled[i] and not (R.random() < e["dodge"] * 0.75) and R.random() >= eva:
                    d = e["dmg"] * (1 - dr)
                    taken += d
                    if R.random() < 0.5:
                        hp_p -= d
                    else:
                        hp_c -= d
                    if hp_p <= 0 or hp_c <= 0:
                        return t, taken, False, dealt
    return t, taken, all(x <= 0 for x in hp), dealt


def paired(n=400, **kw):
    """Paired seeds: fight k of every build uses Random(10_000 + k)."""
    rows = [fight(R=random.Random(10_000 + k), **kw) for k in range(n)]
    def ci(xs):
        m = sum(xs) / len(xs)
        sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) if len(xs) > 1 else 0
        return m, 1.96 * sd / math.sqrt(len(xs))
    dur, taken = ci([r[0] for r in rows]), ci([r[1] for r in rows])
    win = sum(r[2] for r in rows) / n
    dps = ci([r[3] / r[0] for r in rows])
    return dict(dur=dur, taken=taken, win=win, dps=dps, raw=rows)


def mark_tests():
    """Kindred marking: only the intended target, independent expiry, no stacking, correct support damage."""
    ENEMY["_test trio"] = dict(hp=5000, every=99, dmg=0, dodge=0, n=3, res=0.0, eva=0.0)
    ENEMY["_test single"] = dict(hp=5000, every=99, dmg=0, dodge=0, n=1, res=0.0, eva=0.0)
    try:
        sweep = SPECIALS["Tusk Sweep (arc, stagger 1.5 s, 3 targets)"]
        rush = SPECIALS["Burrow Rush (dash + daze 2 s)"]
        # 1. support damage: special 200, Glow strike 40 (mark is set after its own strike), Sniff strike 44 (marked)
        log = []
        fight("_test single", rush, kindred=("Glow", "Sniff"), R=random.Random(5), log=log)
        at1 = [round(a, 1) for t, _, a, _ in log if abs(t - 1.0) < 1e-9]
        assert at1 == [200.0, 40.0, 44.0], at1
        # 2. only the primary target is marked: basic attacks hit all three during the mark window
        log = []
        fight("_test trio", sweep, kindred=("Glow",), aoe_basic=3, R=random.Random(6), log=log)
        win = [x for x in log if 1.0 < x[0] < 5.0]
        assert win and all(x[3] for x in win if x[1] == 0), "primary not marked"
        assert not any(x[3] for x in win if x[1] != 0), "mark leaked to another target"
        # 3. independent expiry: unmarked between expiry (5.0) and the next special (11.0)
        assert not any(x[3] for x in log if 5.05 <= x[0] < 11.0), "mark did not expire"
        # 4. no stacking: every marked hit is exactly 1.10x its unmarked amount
        for _, _, amount, marked in log:
            if marked:
                assert any(abs(amount - base * 1.10) < 1e-6 for base in (45, 200, 40, 80)), amount
        # 5. different targets can be in different mark states at the same moment
        states = {}
        for t, i, _, m in log:
            states.setdefault(round(t, 1), {})[i] = m
        assert any(len(set(v.values())) > 1 for v in states.values()), "never saw mixed mark states"
    finally:
        del ENEMY["_test trio"], ENEMY["_test single"]
    return True


def echo_kindred():
    say("\n### 3b. Echo and 3c. Kindred (V4.2.1: per-target marks, paired seeds, 400 fights per row)")
    mark_tests()
    say("Mark tests passed: a Glow/Sniff mark lands on the primary target only, other targets in the same swarm "
        "stay unmarked; the mark expires 4 s after its last refresh, independently per target; refreshing never "
        "stacks above +10%; support strikes deal exactly 40 (44 on a marked target).")
    rows = [("No trait", {}), ("Echo (primary target only)", {"echo": "primary"}),
            ("Kindred, supports Glow + Shove", {"kindred": ("Glow", "Shove")}),
            ("Kindred, supports Sniff + Dig", {"kindred": ("Sniff", "Dig")}),
            ("Kindred Glow+Shove + CDR 35%", {"kindred": ("Glow", "Shove"), "cdr": 0.35}),
            ("No trait + CDR 35% (reference)", {"cdr": 0.35})]
    res = {}
    for enemy in ("Brute", "Swarm of 3", "Boss share (Elder Bumbleboar, 1 of 4 players)"):
        sp = "Tusk Sweep (arc, stagger 1.5 s, 3 targets)" if enemy == "Swarm of 3" else "Burrow Rush (dash + daze 2 s)"
        say(f"\n**{enemy}, special {sp}** (Common Adult companion)")
        say("| Trait | Duration (s) ± 95% CI | Damage received ± CI | Win rate | Damage output (per s) |")
        say("|---|---|---|---|---|")
        for name, kw in rows:
            r = paired(enemy=enemy, special=SPECIALS[sp], **kw)
            res[(enemy, name)] = r
            say(f"| {name} | {r['dur'][0]:.1f} ± {r['dur'][1]:.1f} | {r['taken'][0]:.0f} ± {r['taken'][1]:.0f} | "
                f"{r['win']:.1%} | {r['dps'][0]:.0f} |")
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
               ("Eternal Bond (hidden L)", .09), ("support verbs: none add damage", 0.0)],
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
    say("\n### 4b. Combat builds: matched baseline, paired seeds, Pareto comparison (V4.2.1)")
    say("Every build except the reference is a **Legendary Elder** (tier +20%, growth +10%) with **two Adult "
        "supports**. Support verbs add no combat stats (Shove = +15% stagger, not modelled here; Glow/Sniff only "
        "matter through Kindred). The **matched baseline** is that chassis at Normal size with no visual and no "
        "hidden trait. The plain Common Adult is a separate reference. 400 fights per build per enemy, fight k "
        "uses the same seed for every build. Companion HP 700 x tier x growth.")
    LE = .20 + .10
    B = {
        "Reference: plain Normal Common Adult": dict(dmg=0, cdr=0, dr=0, eva=0, prec=0, aoe=1, kin=(), echo=None, hp=700),
        "Matched baseline: Legendary Elder, Normal, no traits": dict(dmg=LE, cdr=0, dr=0, eva=0, prec=0, aoe=1, kin=(),
                                                                     echo=None, hp=700 * 1.2 * 1.1),
        "Titanic, no hidden trait": dict(dmg=LE + .30, cdr=0, dr=.09, eva=0, prec=0, aoe=3, kin=(), echo=None,
                                         hp=700 * 1.2 * 1.1),
        "Titanic + Echo": dict(dmg=LE + .30, cdr=0, dr=.09, eva=0, prec=0, aoe=3, kin=(), echo="primary",
                               hp=700 * 1.2 * 1.1),
        "Microscopic, no hidden trait": dict(dmg=LE, cdr=.45, dr=0, eva=.36, prec=.75, aoe=1, kin=(), echo=None,
                                             hp=700 * 1.2 * 1.1),
        "Microscopic + Kindred (Glow+Sniff supports)": dict(dmg=LE, cdr=.45, dr=0, eva=.36, prec=.75, aoe=1,
                                                            kin=("Glow", "Sniff"), echo=None, hp=700 * 1.2 * 1.1),
        "Tiny + Swift": dict(dmg=LE, cdr=.27 + .08, dr=0, eva=.22, prec=.45, aoe=1, kin=(), echo=None,
                             hp=700 * 1.2 * 1.1),
        "Huge + Ironhide + Iron Will": dict(dmg=LE + .18, cdr=0, dr=.05 + .12 + .14, eva=0, prec=0, aoe=2, kin=(),
                                            echo=None, hp=700 * 1.2 * 1.1),
        "Normal + Eternal Bond (+9%)": dict(dmg=LE + .09, cdr=0, dr=0, eva=0, prec=0, aoe=1, kin=(), echo=None,
                                            hp=700 * 1.2 * 1.1 * 1.09),
    }
    sp = SPECIALS["Burrow Rush (dash + daze 2 s)"]
    out = {}
    for enemy in ENEMY:
        say(f"\n**{enemy}**")
        say("| Build | Duration (s) ± 95% CI | Damage received ± CI | Win rate | Damage output (per s) ± CI | Pareto |")
        say("|---|---|---|---|---|---|")
        rs = {}
        for name, b in B.items():
            rs[name] = paired(enemy=enemy, special=sp, echo=b["echo"], kindred=b["kin"], cdr=soft(b["cdr"], .35),
                              dmg=1 + soft(b["dmg"], .50), prec=min(.9, b["prec"]), aoe_basic=b["aoe"],
                              dr=soft(b["dr"], .30), eva=soft(b["eva"], .25), comp_hp=b["hp"])
        cand = {k: v for k, v in rs.items() if not k.startswith("Reference")}
        def dominated(a):
            A = cand[a]
            return any(B_["dur"][0] <= A["dur"][0] and B_["taken"][0] <= A["taken"][0] and
                       (B_["dur"][0] < A["dur"][0] or B_["taken"][0] < A["taken"][0]) for k, B_ in cand.items() if k != a)
        front = [k for k in cand if not dominated(k)]
        out[enemy] = (rs, front)
        for name, r in rs.items():
            tag = "front" if name in front else ("-" if name.startswith("Reference") else "dominated")
            say(f"| {name} | {r['dur'][0]:.1f} ± {r['dur'][1]:.1f} | {r['taken'][0]:.0f} ± {r['taken'][1]:.0f} | "
                f"{r['win']:.1%} | {r['dps'][0]:.0f} ± {r['dps'][1]:.0f} | {tag} |")
        say("Pareto front (no other build is both faster and safer on average): " + "; ".join(front))
    base = "Matched baseline: Legendary Elder, Normal, no traits"
    say("\n**Paired differences vs the matched baseline** (mean of per-fight differences, 95% CI; negative = better):")
    say("| Build | " + " | ".join(f"{e.split(' (')[0]}: duration / damage received" for e in ENEMY) + " |")
    say("|---|" + "---|" * len(ENEMY))
    for name in B:
        if name in (base,) or name.startswith("Reference"):
            continue
        cells = []
        for enemy in ENEMY:
            a, b = out[enemy][0][name]["raw"], out[enemy][0][base]["raw"]
            dd = [x[0] - y[0] for x, y in zip(a, b)]
            dt = [x[1] - y[1] for x, y in zip(a, b)]
            def m_ci(xs):
                m = sum(xs) / len(xs)
                sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))
                return m, 1.96 * sd / math.sqrt(len(xs))
            (md, cd), (mt, ct) = m_ci(dd), m_ci(dt)
            cells.append(f"{md:+.1f}±{cd:.1f} s / {mt:+.0f}±{ct:.0f}")
        say(f"| {name} | " + " | ".join(cells) + " |")
    say("Reading: a build on the Pareto front is a defensible choice for that enemy; dominated builds are not "
        "useless (they may win other enemies or other jobs). No claim is made from counting winners.")
    return out


if __name__ == "__main__":
    say("# Trait validation output (V4.2.1). Generated by tools/sim/v4_2/trait_validation.py. All values PROPOSED.")
    say("Python checks rules and numbers. It does not test Roblox networking, replication or multiplayer security.")
    p = part1()
    glob, capt = part2()
    tot = part2b(glob, capt)
    say("\n## 3. Unique trait mechanics (simulated mechanically, not converted to % scores)")
    herdcaller()
    echo_kindred()
    wildheart()
    part4()
    builds()
    assert abs(sum(TABLE_C) - 1) < 1e-9 and abs(sum(p) - 1) < 1e-9 and abs(sum(BOSS_TABLE) - 1) < 1e-9
    assert all(soft(x, c) < c for x in (0.1, 1, 10) for c in (0.3, 0.5))
    assert p_odds(.20, 1.0, 1.0, 99) <= 0.95
    say("\nself-checks passed: tables sum to 1; single-slot visual generation (12 species, frequencies, eligibility, "
        "boundaries); Herdcaller token rules (5 traces + naive exploit reproduced); per-target mark tests; soft caps "
        "below caps; capture below 95%")
    out = os.path.join(HERE, "trait_validation_output.txt")
    open(out, "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))
