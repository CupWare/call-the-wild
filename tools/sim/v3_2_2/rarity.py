"""V3.2.2 rarity module (PROPOSED). Replaces tools/sim/v3_2_1/rarity.py (kept as history).

Change from V3.2.1: mint odds now include the probability of the size event for EVERY creature.
  size event = "Normal class (15th-85th percentile)"        if the creature is Normal   -> P = 0.70
             = "at least this far out on its own side"      otherwise                   -> P = Phi(-|z|)
  mint odds  = P(tier | actual spawn table) / species-in-tier x P(coat) x P(trait or no trait) x P(size event)
Every factor is an independent draw of the generation process, so this is the exact probability of a defined event.
The population-weighted number is renamed 'attribute rarity index': a ranking number, never a drop chance.

The mint record is built from the ACTUAL generation event (the spawn table the server used, with pledgers at the
draw and the low-population factor), frozen, and checksummed. Nothing is inferred from the tier.
Run:  python tools/sim/v3_2_2/rarity.py   (self-tests; writes rarity_output.txt)
"""
import hashlib
import json
import math
import os
import sys
from types import MappingProxyType

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "v3_2"))
from balance_config import CFG, SPECIES, SPECIES_BY_TIER, Z_CUTS, CLASSES, N  # noqa: E402

GEN_VERSION = "v3.2.2-proposed"
NORMAL_EDGE = (Z_CUTS[3], Z_CUTS[4])
P_NORMAL = N.cdf(NORMAL_EDGE[1]) - N.cdf(NORMAL_EDGE[0])          # 0.70
TIER_OF = {s[0]: s[1] for s in SPECIES}


def trait_total(cfg=CFG):
    return sum(v[0] for v in cfg["traits"].values())


def p_trait(trait, cfg=CFG):
    return cfg["traits"][trait][0] if trait else 1 - trait_total(cfg)


def p_coat(coat, cfg=CFG):
    return cfg["coat_probs"][coat]


def p_species(species, table):
    tier = TIER_OF[species.lower()]
    return table.get(tier, 0.0) / len(SPECIES_BY_TIER[tier])


def size_class(z):
    from bisect import bisect
    return CLASSES[bisect(Z_CUTS, z)]


def size_facts(z):
    """Percentile, one-sided tail, two-sided extremeness and the mint size event, all from the stored z."""
    tail = N.cdf(-abs(z))
    normal = NORMAL_EDGE[0] <= z < NORMAL_EDGE[1]
    return {"percentile": N.cdf(z), "tail": tail, "two_sided": 2 * tail, "class": size_class(z), "normal": normal,
            "p_size_event": P_NORMAL if normal else tail,
            "size_event": "Normal class" if normal else ("at least this large" if z > 0 else "at least this small")}


def pct(x):
    p = 100 * x
    if p >= 1:
        return f"{p:.0f}%"
    digits = max(2, 1 - math.floor(math.log10(p)) + 1)
    return f"{p:.{digits}f}".rstrip("0").rstrip(".") + "%"


def card_size_text(z, species_name):
    s = size_facts(z)
    if s["normal"]:
        return f"Typical size for a {species_name}"
    return f"Among the {'largest' if z > 0 else 'smallest'} {pct(s['tail'])} of {species_name}s"


def odds_of(species, z, coat, trait, table, cfg=CFG):
    return p_species(species, table) * p_coat(coat, cfg) * p_trait(trait, cfg) * size_facts(z)["p_size_event"]


def population_species_share(dau_tiers):
    tot = sum(dau_tiers.values())
    return {s[0]: dau_tiers[s[1]] / tot / len(SPECIES_BY_TIER[s[1]]) for s in SPECIES}


def attribute_index(species, z, coat, trait, species_share, cfg=CFG):
    """log10 of a population-weighted one-in-N (ranking, records, trade warning). NOT a drop chance."""
    p = species_share[species.lower()] * p_coat(coat, cfg) * p_trait(trait, cfg) * size_facts(z)["p_size_event"]
    return -math.log10(p)


def _checksum(d):
    return hashlib.sha256(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()[:16]


def mint(*, species, z, coat, trait, source, spawn_table, first_owner, claim_time, server_id, herd_id=None,
         grand=None, pledgers_at_draw=None, lowpop_f=None, species_share=None, cfg=CFG):
    """Build the frozen mint record from the ACTUAL generation event. spawn_table is the exact tier table used."""
    assert abs(sum(spawn_table.values()) - 1) < 1e-9, "spawn table must be a probability table"
    if source.startswith("leader"):
        assert pledgers_at_draw is not None and lowpop_f is not None and grand is not None, "Leader needs draw data"
    d = {"gen_version": GEN_VERSION, "species": species.lower(), "z": float(z), "coat": coat, "trait": trait,
         "source": source, "spawn_table": dict(sorted(spawn_table.items())), "herd_id": herd_id, "grand": grand,
         "pledgers_at_draw": pledgers_at_draw, "lowpop_f": lowpop_f, "first_owner": first_owner,
         "claim_time": float(claim_time), "server_id": server_id}
    d["mint_odds"] = None if source == "welcome" else odds_of(species, z, coat, trait, spawn_table, cfg)
    d["attribute_index"] = attribute_index(species, z, coat, trait, species_share, cfg) if species_share else None
    d["checksum"] = _checksum(d)
    return MappingProxyType(d)                     # read-only view: any write raises TypeError


def verify(rec):
    """True if the record is unchanged since minting."""
    d = dict(rec)
    c = d.pop("checksum")
    return c == _checksum(d)


def one_in(p):
    if p is None:
        return "gift (no odds)"
    n = 1 / p
    if n >= 1e12:
        return f"1 in {n:.2e}"
    return f"1 in {n / 1e6:,.1f}M" if n >= 1e7 else f"1 in {n:,.0f}" if n >= 100 else f"1 in {n:,.1f}"


# ---------------------------------------------------------------- self-tests + output
def leader_table_ref(grand, pledgers, cfg=CFG):
    """Reference copy of migration.leader_table, only used to test stored tables."""
    sys.path.insert(0, os.path.join(HERE, "..", "v3_2"))
    from migration import leader_table
    return leader_table(grand, pledgers, cfg)


def tests():
    zf = lambda x: math.log(x) / .20
    assert abs(trait_total() - 0.1033333333) < 1e-9
    assert abs(P_NORMAL - 0.70) < 1e-9
    # directional text and tails (both sides) from z
    for x, side, p_pct in ((0.47, "smallest", 0.0080), (0.41, "smallest", 0.000414), (2.85, "largest", 0.0000082)):
        assert side in card_size_text(zf(x), "Clovertail")
        assert abs(100 * size_facts(zf(x))["tail"] - p_pct) / p_pct < 0.02
    for x in (0.351, 0.41, 0.47):
        assert abs(size_facts(zf(x))["tail"] - N.cdf(zf(x))) < 1e-15
    for x in (1.25, 2.11, 2.5, 2.85, 3.0):
        assert abs(size_facts(zf(x))["tail"] - (1 - N.cdf(zf(x)))) < 1e-12
    # Normal creatures now carry the Normal-interval probability (V3.2.1 used 1)
    f = CFG["follower_tiers"]
    r = mint(species="clovertail", z=0.1, coat="Standard", trait=None, source="follower", spawn_table=f,
             first_owner="p1", claim_time=0, server_id="s1")
    assert abs(r["mint_odds"] - .62 / 3 * .97225 * (1 - trait_total()) * 0.70) < 1e-12
    # exact-event check: the size events for a fixed outcome partition the z line consistently
    assert abs(sum(N.cdf(e) - N.cdf(b) for b, e in zip([-9] + Z_CUTS, Z_CUTS + [9])) - 1) < 1e-9
    # immutability
    try:
        r["z"] = 2.0
        raise AssertionError("record writable")
    except TypeError:
        pass
    assert verify(r)
    forged = dict(r)
    forged["z"] = 2.0
    assert not verify(forged)
    # Leader record reproducible from its stored draw
    t = leader_table_ref(True, 1)
    g = mint(species="grovehorn", z=0.0, coat="Standard", trait=None, source="leader_grand", spawn_table=t,
             first_owner="p1", claim_time=5, server_id="s1", herd_id="101:5", grand=True, pledgers_at_draw=1,
             lowpop_f=1 / 3)
    assert abs(g["mint_odds"] - odds_of("grovehorn", 0.0, "Standard", None, leader_table_ref(True, 1))) < 1e-15
    assert g["mint_odds"] < mint(species="grovehorn", z=0.0, coat="Standard", trait=None, source="leader_grand",
                                 spawn_table=leader_table_ref(True, 5), first_owner="p1", claim_time=5, server_id="s1",
                                 herd_id="101:5", grand=True, pledgers_at_draw=5, lowpop_f=1.0)["mint_odds"]
    try:
        mint(species="grovehorn", z=0.0, coat="Standard", trait=None, source="leader_grand", spawn_table=t,
             first_owner="p1", claim_time=5, server_id="s1")
        raise AssertionError("Leader without draw data accepted")
    except AssertionError as e:
        assert "draw data" in str(e)


def main():
    import supply_link
    tests()
    share = population_species_share(supply_link.dau_tiers())
    L = ["# Rarity output (V3.2.2). Generated by tools/sim/v3_2_2/rarity.py", "",
         "self-tests passed: trait total, P(Normal) = 0.70, directional tails, Normal-interval mint odds, frozen + "
         "checksummed record, Leader record reproducible from its stored draw", ""]
    say = L.append
    zf = lambda x: math.log(x) / .20
    say("| Creature | Source (table) | Size event | Mint odds (exact) | V3.2.1 value | Attribute index (ranking only) |")
    say("|---|---|---|---|---|---|")
    F = CFG["follower_tiers"]
    lt = leader_table_ref
    for sp, x, coat, trait, src, tab, tname in (
            ("clovertail", 1.02, "Standard", None, "follower", F, "follower"),
            ("clovertail", 1.25, "Standard", None, "follower", F, "follower"),
            ("clovertail", 1.942, "Gilded", "Thrifty", "follower", F, "follower"),
            ("sunstag", 1.0, "Standard", None, "leader_grand", lt(True, 5), "Grand, 5 pledgers"),
            ("grovehorn", 1.0, "Standard", None, "leader_grand", lt(True, 5), "Grand, 5 pledgers"),
            ("grovehorn", 1.0, "Standard", None, "leader_grand", lt(True, 1), "Grand, 1 pledger"),
            ("grovehorn", 1.0, "Standard", None, "leader_normal", lt(False, 4), "Normal, 4 pledgers")):
        z = zf(x)
        new = odds_of(sp, z, coat, trait, tab)
        s = size_facts(z)
        old = p_species(sp, tab) * p_coat(coat) * (CFG["traits"][trait][0] if trait else 1 - trait_total()) * \
            (1 if s["normal"] else s["tail"])
        say(f"| {sp.title()} {x}x {coat}{' ' + trait if trait else ''} | {src} ({tname}) | {s['size_event']} | "
            f"{one_in(new)} | {one_in(old)} | {one_in(10 ** -attribute_index(sp, z, coat, trait, share))} |")
    p = os.path.join(HERE, "rarity_output.txt")
    open(p, "w", encoding="utf8").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
