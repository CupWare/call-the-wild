"""V3.2.1 shared rarity module (PROPOSED). The ONE place that turns a creature's stored mint record into rarity numbers.
Every probability comes from the canonical config (tools/sim/v3_2/balance_config.py); nothing is hardcoded here.

Mint record (stored once at claim, never recomputed from today's config):
  source, gen_version, species, z (full precision), coat, trait, spawn_table (the exact tier table used, incl. any
  low-population adjustment), and the mint odds computed from them.

Separate quantities (never mixed up):
  1 size percentile      P(Z <= z), species-conditioned (all species share sigma .20, but z is per species)
  2 one-sided size tail  P(at least this far out on its own side) = Phi(-|z|)
  3 two-sided extremeness 2*Phi(-|z|)
  4 coat probability     P(coat)
  5 trait probability    P(trait), incl. P(no trait) = 1 - sum
  6 species probability  P_source(tier) / species-in-tier
  7 source               which table the creature was drawn from
  8 mint odds            exact probability of the event below, for THIS source's generation process
  9 collectible index    population-weighted (all sources mixed by today's supply): a ranking number, NOT a drop chance

Mint-odds event: "a creature from this source is this species, has this coat, this trait, and (only if its size is
outside the Normal class) is at least this far out on its side". Every factor is an independent draw in the
generation process, so the product is an exact probability. Normal-class sizes contribute 1 (size not part of the event).
Run:  python tools/sim/v3_2_1/rarity.py   (self-tests, writes rarity_output.txt)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v3_2"))
from balance_config import CFG, SPECIES, SPECIES_BY_TIER, TIERS, Z_CUTS, CLASSES, N  # noqa: E402

GEN_VERSION = "v3.2.1-proposed"
SOURCES = ("follower", "straggler", "leftover", "leader_normal", "leader_grand", "tracking", "tracking_matched", "welcome")
TRAIT_NAMES = list(CFG["traits"])
NORMAL_EDGE = (Z_CUTS[3], Z_CUTS[4])        # Normal class = 15th..85th percentile


def trait_total(cfg=CFG):
    return sum(v[0] for v in cfg["traits"].values())


def p_trait(trait, cfg=CFG):
    return cfg["traits"][trait][0] if trait else 1 - trait_total(cfg)


def p_coat(coat, cfg=CFG):
    return cfg["coat_probs"][coat]


def spawn_table(source, cfg=CFG, pledgers=None):
    """The tier table a source draws from. Leaders take the low-population adjustment by pledgers at the draw."""
    if source in ("follower", "straggler", "leftover"):       # stragglers and losing pledgers get spare Followers
        return dict(cfg["follower_tiers"])
    if source == "tracking":
        return dict(cfg["trail_tiers"])
    if source == "tracking_matched":
        return dict(cfg["trail_tiers_matched"])
    if source in ("leader_normal", "leader_grand"):
        grand = source == "leader_grand"
        t = dict(cfg["leader_tiers_grand" if grand else "leader_tiers_normal"])
        f = 1.0 if pledgers is None else min(1.0, pledgers / cfg["leader_lowpop"]["full_at_pledgers"])
        down = "Epic" if grand else "Rare"
        for tier in (("Legendary",) if grand else ("Epic", "Legendary")):
            if tier in t:
                t[down] = t.get(down, 0) + t[tier] * (1 - f)
                t[tier] *= f
        return t
    if source == "welcome":
        return {"Common": 1.0}
    raise ValueError(source)


def p_species(species_id, table):
    tier = next(s[1] for s in SPECIES if s[0] == species_id.lower())
    return table.get(tier, 0.0) / len(SPECIES_BY_TIER[tier])


def size_class(z):
    from bisect import bisect
    return CLASSES[bisect(Z_CUTS, z)]


def size_facts(z):
    """All size numbers come from the stored z, never from the rounded displayed size (clamping only affects looks)."""
    tail = N.cdf(-abs(z))
    return {"percentile": N.cdf(z), "tail": tail, "two_sided": 2 * tail, "class": size_class(z),
            "outside_normal": not (NORMAL_EDGE[0] <= z < NORMAL_EDGE[1])}


def pct(x):
    """Percent with enough significant digits for tiny tails (0.000414%, 0.045%, 13%)."""
    p = 100 * x
    if p >= 1:
        return f"{p:.0f}%"
    digits = max(2, 1 - math.floor(math.log10(p)) + 1)
    return f"{p:.{digits}f}".rstrip("0").rstrip(".") + "%"


def card_size_text(z, species_name):
    """Directional card text. Large side: 'Among the largest X%'; small side: 'Among the smallest X%'."""
    s = size_facts(z)
    if not s["outside_normal"]:
        return f"Typical size for a {species_name}"
    side = "largest" if z > 0 else "smallest"
    return f"Among the {side} {pct(s['tail'])} of {species_name}s"


def mint_odds(rec, cfg=CFG):
    """Exact probability of this creature's mint event, from its own stored spawn table."""
    if rec["source"] == "welcome":
        return None                              # a gift, not a roll: shown as provenance, never as odds
    s = size_facts(rec["z"])
    p = p_species(rec["species"], rec["spawn_table"]) * p_coat(rec["coat"], cfg) * p_trait(rec["trait"], cfg)
    return p * (s["tail"] if s["outside_normal"] else 1.0)


def population_species_share(dau_tiers):
    tot = sum(dau_tiers.values())
    return {s[0]: dau_tiers[s[1]] / tot / len(SPECIES_BY_TIER[s[1]]) for s in SPECIES}


def collectible_index(rec, species_share, cfg=CFG):
    """log10 of a population-weighted 'one in N' used for ranking, records and trade warnings. Not a drop chance."""
    s = size_facts(rec["z"])
    p = species_share[rec["species"]] * p_coat(rec["coat"], cfg) * p_trait(rec["trait"], cfg)
    p *= s["tail"] if s["outside_normal"] else 1.0
    return -math.log10(p)


def mint(source, species, z, coat, trait, pledgers=None, cfg=CFG):
    rec = {"source": source, "gen_version": GEN_VERSION, "species": species.lower(), "z": z, "coat": coat, "trait": trait,
           "spawn_table": spawn_table(source, cfg, pledgers)}
    rec["mint_odds"] = mint_odds(rec, cfg)       # frozen: later config changes never touch it
    return rec


def one_in(p):
    if p is None:
        return "gift (no odds)"
    n = 1 / p
    if n >= 1e12:
        return f"1 in {n:.2e}"
    return f"1 in {n / 1e6:,.1f}M" if n >= 1e7 else f"1 in {n:,.0f}" if n >= 100 else f"1 in {n:,.1f}"


# ---------------------------------------------------------------- self-tests + output
def _tests(L):
    say = L.append
    zf = lambda x: math.log(x) / .20
    # trait total (was mis-stated as 7.83% in V3.2)
    assert abs(trait_total() - (1 / 30 + 1 / 40 + 1 / 40 + 1 / 50)) < 1e-12
    assert abs(trait_total() - 0.103333) < 1e-6
    assert abs(sum(CFG["coat_probs"].values()) - 1) < 1e-9
    # directional percentile texts, from z
    exp = {0.47: ("smallest", 0.0080), 0.41: ("smallest", 0.000414), 2.85: ("largest", 0.0000082)}
    for x, (side, p_pct) in exp.items():
        t = card_size_text(zf(x), "Clovertail")
        assert side in t, t
        assert abs(100 * size_facts(zf(x))["tail"] - p_pct) / p_pct < 0.02, (x, size_facts(zf(x))["tail"])
    assert abs(N.cdf(zf(2.85)) - 0.99999992) < 5e-9                   # larger than ~99.999992%
    assert abs(1 / size_facts(zf(2.85))["tail"] - 12_227_473) < 2e3
    for x in (0.351, 0.41, 0.47):                                        # lower tail = P(Z <= z)
        assert abs(size_facts(zf(x))["tail"] - N.cdf(zf(x))) < 1e-15
    for x in (1.25, 2.11, 2.5, 2.85, 3.0):                               # upper tail = P(Z >= z)
        assert abs(size_facts(zf(x))["tail"] - (1 - N.cdf(zf(x)))) < 1e-12
    assert "Typical" in card_size_text(0.0, "Clovertail") and "Typical" in card_size_text(zf(1.2), "Clovertail")
    # clamp: z beyond the clamp keeps its own rarity; size shows 0.25x / 4.0x
    for z in (-7.5, 7.5):
        assert size_facts(z)["tail"] < size_facts(math.log(4.0) / .2)["tail"]
    # species and source handling
    for src in SOURCES[:-1]:
        t = spawn_table(src)
        assert abs(sum(t.values()) - 1) < 1e-9, src
        assert abs(sum(p_species(s[0], t) for s in SPECIES) - 1) < 1e-9, src
    assert spawn_table("leader_grand", pledgers=1)["Legendary"] < spawn_table("leader_grand")["Legendary"]
    a = mint("leader_grand", "Grovehorn", 0.0, "Standard", None)
    b = mint("leader_grand", "Grovehorn", 0.0, "Standard", None, pledgers=1)
    assert b["mint_odds"] < a["mint_odds"]                               # stored table changes the odds; frozen per creature
    g = mint("follower", "Clovertail", zf(1.942), "Gilded", "Thrifty")
    assert abs(g["mint_odds"] - .62 / 3 * N.cdf(-zf(1.942)) / 400 / 30 * 1) < 1e-15
    assert mint("welcome", "Clovertail", 0.0, "Standard", None)["mint_odds"] is None
    say("self-tests passed: trait total, directional tails (upper and lower), z-based percentiles, clamp, "
        "species/source tables, frozen mint odds")


def main():
    import supply_link
    L = ["# Rarity output (V3.2.1). Generated by tools/sim/v3_2_1/rarity.py", ""]
    say = L.append
    _tests(L)
    say(f"\nTrait probability total: {trait_total():.4%} (Thrifty 1/30 + Herdmate 1/40 + Night Glow 1/40 + Keen Caller 1/50). "
        f"V3.2 said 7.83%: wrong.")
    zf = lambda x: math.log(x) / .20
    say("\n## 1. Size facts from the stored z (sigma .20)")
    say("| Displayed size | z | Class | Percentile P(Z<=z) | One-sided tail | Two-sided | Card text |")
    say("|---|---|---|---|---|---|---|")
    for x, z in [(x, zf(x)) for x in (0.351, 0.41, 0.47, 1.0, 1.25, 2.11, 2.5, 2.85, 3.0)] + \
                [("0.25 (clamped)", -7.5), ("4.00 (clamped)", 7.5)]:
        s = size_facts(z)
        say(f"| {x}{'x' if isinstance(x, float) else ''} | {z:.4f} | {s['class']} | {s['percentile']:.10f} | "
            f"{one_in(s['tail'])} | {one_in(s['two_sided'])} | {card_size_text(z, 'Clovertail')} |")
    say("Clamped rows: the displayed size stops at 0.25x / 4.0x, but rarity uses the stored z, so two clamped "
        "creatures still rank correctly.")

    say("\n## 2. Species probability by source (P(tier) x 1/species-in-tier)")
    say("| Species | Tier | " + " | ".join(SOURCES[:-1]) + " |")
    say("|---|---|" + "---|" * (len(SOURCES) - 1))
    for sp in SPECIES:
        say(f"| {sp[0].title()} | {sp[1]} | " + " | ".join(
            (one_in(p_species(sp[0], spawn_table(src))) if p_species(sp[0], spawn_table(src)) else "never")
            for src in SOURCES[:-1]) + " |")
    say("Leader columns are at full population; with fewer than 3 pledgers at the draw the stored table shifts "
        "Legendary to Epic (Grand) or Epic+Legendary to Rare (Normal).")

    dau = supply_link.dau_tiers()
    share = population_species_share(dau)
    say("\n## 3. Mint odds (exact, per source) vs collectible index (population-weighted ranking)")
    say("| Creature | Source | Mint odds (exact for that source) | Collectible index (NOT a drop chance) | V3.2 score |")
    say("|---|---|---|---|---|")
    v32_tier = {"Common": 2, "Uncommon": 3.8, "Rare": 5.5, "Epic": 27, "Legendary": 252}
    examples = [("follower", "Clovertail", 1.02, "Standard", None), ("tracking", "Clovertail", 1.02, "Standard", None),
                ("follower", "Clovertail", 1.942, "Gilded", "Thrifty"), ("follower", "Clovertail", 1.942, "Gilded", None),
                ("tracking_matched", "Dandelynx", 1.30, "Dusk", None), ("leader_normal", "Sunstag", 1.0, "Standard", None),
                ("leader_grand", "Sunstag", 1.0, "Standard", None), ("leader_grand", "Grovehorn", 1.0, "Standard", None),
                ("leader_normal", "Grovehorn", 1.0, "Standard", None), ("leader_grand", "Grovehorn", 0.62, "Gilded", "Thrifty"),
                ("welcome", "Clovertail", 1.0, "Standard", None)]
    for src, spn, x, coat, trait in examples:
        r = mint(src, spn, zf(x), coat, trait)
        tier = next(s[1] for s in SPECIES if s[0] == spn.lower())
        old = v32_tier[tier] / (2 * N.cdf(-abs(zf(x)))) * {"Standard": 1, "Dusk": 40, "Gilded": 400, "Aurora": 4000}[coat] * \
            (1 / CFG["traits"][trait][0] if trait else 1)
        say(f"| {spn} {x}x {coat}{' ' + trait if trait else ''} | {src} | {one_in(r['mint_odds'])} | "
            f"{one_in(10 ** -collectible_index(r, share))} | {one_in(1 / old)} |")
    say("\nART-24 (Colossal 1.942x Gilded Thrifty Clovertail) showed '1 in 888,800' = 2 (Common share) x 1,111 (the "
        "Colossal CLASS share, not its exact size) x 400 (Gilded). It dropped the trait (x30), the named species (x3 "
        "within Common) and the source. Corrected: see the Follower row above.")
    p = os.path.join(HERE, "rarity_output.txt")
    open(p, "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
