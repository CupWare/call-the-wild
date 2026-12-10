"""Canonical V3.2 balance configuration (PROPOSED). Every V3.2 simulation reads its values from here.

Each parameter records:
  baseline  - value in the original design docs (docs/02_GAME_DESIGN). These are PROPOSED (D-008..D-021), not approved:
              the only APPROVED decisions are D-001..D-007 and D-025, and none of them sets a number.
  proposed  - value(s) from the v2 / V3 / V3.1 reviews (also PROPOSED)
  conflict  - where the repo disagrees with itself (docs vs docs, docs vs sims)
  rec       - V3.2 recommended value (what CFG holds). Chosen from the simulations, reasons in the doc.
  approval  - True if the owner must approve before it becomes canonical game data
A simulation that tests something else must pass an explicit scenario override: scenario(name, **changes).

Run:  python tools/sim/v3_2/balance_config.py   -> writes balance_config_table.md (used in the V3.2 doc)
"""
import math
import os
from statistics import NormalDist

N = NormalDist()

P = {}


def param(key, baseline, proposed, rec, approval=True, conflict="", note="", source=""):
    P[key] = dict(baseline=baseline, proposed=proposed, rec=rec, approval=approval,
                  conflict=conflict, note=note, source=source)


TIERS = ["Common", "Uncommon", "Rare", "Epic", "Legendary"]
CLASSES = ["Microscopic", "Pocket", "Tiny", "Small", "Normal", "Large", "Huge", "Colossal", "Titanic"]
HABITATS = ["Meadow", "Wetland", "Pine Ridge"]

# ---------------- creatures ----------------
param("follower_tiers", {"Common": .62, "Uncommon": .30, "Rare": .08}, "same in v2/V3/V3.1",
      {"Common": .62, "Uncommon": .30, "Rare": .08}, approval=True, source="MIGRATION_EVENTS §2")
param("leader_tiers_normal", {"Rare": .78, "Epic": .20, "Legendary": .02}, "same",
      {"Rare": .78, "Epic": .20, "Legendary": .02}, source="MIGRATION_EVENTS §3")
param("leader_tiers_grand", {"Epic": .88, "Legendary": .12}, "same",
      {"Epic": .88, "Legendary": .12}, source="MIGRATION_EVENTS §3")
param("leader_lowpop", "none", "V3: Epic/Legendary x players/6 below 6 players; for Grand both scale, so the "
      "renormalised Epic:Legendary ratio is unchanged (no effect: bug)",
      {"full_at_pledgers": 3},
      conflict="V3 rule is a no-op for Grand herds",
      note="Scale Epic+Legendary (normal) and Legendary (Grand) by min(1, pledgers/3); the removed share goes to the "
           "next tier down. Caps one pledger's expected Legendary per Grand at 0.12/3 = 0.04 (stops 1-2 player servers farming Leaders)")
param("trail_tiers", "none (Tracking is new in V3)", {"Common": .70, "Uncommon": .25, "Rare": .05},
      {"Common": .70, "Uncommon": .25, "Rare": .05}, source="V3 GAMEPLAY")
param("trail_tiers_matched", "none", {"Common": .55, "Uncommon": .35, "Rare": .10},
      {"Common": .55, "Uncommon": .35, "Rare": .10})
param("base_income", {"Common": 1, "Uncommon": 3, "Rare": 10, "Epic": 35, "Legendary": 120},
      {"V3/V3.1": {"Common": 1, "Uncommon": 2, "Rare": 4, "Epic": 8, "Legendary": 15}},
      {"Common": 1, "Uncommon": 2, "Rare": 5, "Epic": 12, "Legendary": 30},
      conflict="CREATURE_SYSTEM 1/3/10/35/120 vs V3.1 sims 1/2/4/8/15",
      note="Middle table: keeps a Legendary worth chasing (30x) without making Commons worthless", source="CREATURE_SYSTEM §2")
param("sigma_mode", {"variance": "per species Low .15 / Standard .20 / High .25"},
      "v2/V3.1: one sigma .20 for all launch species", "single",
      conflict="CREATURE_SYSTEM assigns High to Commons, Low to Epic/Legendary; V3.1 sims used .20 for all",
      note="See SIZE_RARITY_FINAL: one rule players can learn; 2.85x stays 1 in 12.2M for every species")
param("sigma_values", {"Low": .15, "Standard": .20, "High": .25}, "same", {"Low": .15, "Standard": .20, "High": .25},
      approval=False, note="Kept for future event species only")
param("size_clamp", (0.25, 4.0), "same", (0.25, 4.0), approval=False)
param("class_percentiles", [1e-4, 1e-3, 1e-2, .15, .85, .99, .999, .9999], "same",
      [1e-4, 1e-3, 1e-2, .15, .85, .99, .999, .9999], approval=False, source="SIZE_RANDOMIZATION §3")
param("size_income", [5, 2.5, 1.5, 1.1, 1, 1.1, 1.5, 2.5, 5], {"V3/V3.1": [2, 1.6, 1.3, 1.05, 1, 1.05, 1.3, 1.6, 2]},
      [2.5, 1.75, 1.35, 1.1, 1, 1.1, 1.35, 1.75, 2.5],
      conflict="SIZE_RANDOMIZATION up to 5x vs V3.1 up to 2x", source="SIZE_RANDOMIZATION §3")
param("coat_probs", {"Standard": .97225, "Dusk": 1 / 40, "Gilded": 1 / 400, "Aurora": 1 / 4000}, "same",
      {"Standard": .97225, "Dusk": 1 / 40, "Gilded": 1 / 400, "Aurora": 1 / 4000}, source="PERKS_AND_MUTATIONS")
param("coat_income", {"Standard": 1, "Dusk": 2, "Gilded": 5, "Aurora": 15},
      {"V2/V3.1": {"Standard": 1, "Dusk": 1.3, "Gilded": 1.6, "Aurora": 2}},
      {"Standard": 1, "Dusk": 1.5, "Gilded": 2.5, "Aurora": 5},
      conflict="PERKS 1/2/5/15 vs V3.1 sims 1/1.3/1.6/2")
param("traits", {"Thrifty": (1 / 30, "x1.3 own"), "Herdmate": (1 / 40, "+4% zone, max +20%"),
                 "Night Glow": (1 / 40, "x1.6 at night (~40%)"), "Keen Caller": (1 / 50, "Call -0.5 s")},
      "V3.1 sims: 10% of creatures x1.2 (simplification)",
      {"Thrifty": (1 / 30, 1.3), "Herdmate": (1 / 40, 0.04), "Night Glow": (1 / 40, 1.24), "Keen Caller": (1 / 50, 1.0)},
      conflict="V3.1 sims used a flat 10% x1.2. (V3.2 wrongly said the PERKS odds sum to 7.83%; they sum to 10.33%, matching PERKS '~10%'. Corrected in V3.2.1)",
      note="Night Glow as its day-average 1 + 0.6 x 0.4 = 1.24; total trait chance 10.33%")
param("growth_hours", {"Common": (0.25, 4), "Uncommon": (1 / 3, 6), "Rare": (0.5, 10), "Epic": (1, 18), "Legendary": (2, 24)},
      "V3.1 sims: 0.5 h / 10 h for every tier, aged for the whole day (bug)",
      {"Common": (0.25, 4), "Uncommon": (1 / 3, 6), "Rare": (0.5, 10), "Epic": (1, 18), "Legendary": (2, 24)},
      approval=False, note="(Young->Adult, Adult->Elder) hours while DISPLAYED, online and offline", source="CREATURE_SYSTEM §4")
param("stage_income", {"Young": .5, "Adult": 1.0, "Elder": 1.25}, "same", {"Young": .5, "Adult": 1.0, "Elder": 1.25},
      approval=False)

# ---------------- sanctuary ----------------
param("habitat_match", 1.25, "V3.1 sims: omitted", 1.25, conflict="V3.1 economy ignored habitats", source="SANCTUARY_SYSTEM")
param("habitat_levels", {"max": 25, "per_level": .12, "cost": "6000*1.9**(L-1)"},
      {"V3": {"max": 20, "per_level": .10, "cost": "2250*L**3.6"}},
      {"max": 20, "per_level": .10, "cost": "2250*L**3.6"})
param("spots", {"start": 6, "max": 30, "pass": 6, "cost": "2000*1.75**(n-7)", "zones": 0, "zone_spots": 0},
      {"V3": {"start": 6, "max": 24, "cost": "750*(n-6)**3", "zones": 5, "zone_spots": 4}},
      {"start": 6, "max": 24, "cost": "750*(n-6)**3", "zones": 5, "zone_spots": 4},
      conflict="DATA_MODEL 6..30(+6) vs V3 44 total; 352 displayed per server needs a perf test")
param("zone_layout", "3 habitat zones, 2 spots each at start", "V3 extra zones add 4 spots", "spots dealt round-robin "
      "Meadow, Wetland, Pine Ridge; each extra zone adds 4 more the same way", approval=False)
param("zone_open_days", "n/a", (30, 60, 90, 120, 150), (30, 60, 90, 120, 150))
param("zone_price_hours", "n/a", 8, 8, note="Each zone costs ~8 h of median Regular income on its opening day")
param("storage", {"free": 150, "pass": 350, "full": "blocks claiming, prompt to release"},
      "V3.1 sims auto-released the lowest earner (conflict)",
      {"free": 150, "full": "blocks claiming", "filter": "opt-in auto-release filter",
       "upgrade": {"slots": 50, "max": 6, "cost": "25000*4**n"},
       "filter": {"tiers": ["Common", "Uncommon"], "classes": ["Small", "Normal", "Large"], "coat": "Standard", "trait": None}},
      conflict="V3.1 economy silently released creatures; the design blocks claiming")
param("release_reward_s", "90 s of the creature's own income before sanctuary multipliers",
      "V3.1 sims: 90 s of tier base income only", 90, approval=False)
param("offline", {"rate": .30, "hours": 8, "long_rest": {"rate": .50, "hours": 16}},
      {"V3": {"rate": .30, "hours": 12, "long_rest": None}},
      {"rate": .30, "hours": 8, "long_rest": None},
      conflict="SANCTUARY 8 h + Long Rest vs V3 12 h for all",
      note="Keep 8 h; remove the Long Rest pass: it is pay-for-progress (+11% Regular income at day 30) and leaky "
           "(a Dedicated holder has 39% of earnings discarded by the cap)")
param("vault", "none", {"V3/V3.1": "24 h hard cap on all income"},
      {"mode": "offline_only", "hours": 24},
      conflict="V3.1 discarded active-play income above 24 h",
      note="Only offline income stops at 24 h of banked income; active play is never discarded. Plus endgame sinks")
param("endgame_sinks", "decor catalog 500-5M (pure cosmetic)", "V3.1 open issue F-08",
      {"journal_mastery": {"species": 12, "ranks": 10, "cost": "2e7*1.35**r", "only_when_maxed": True}},
      note="Endgame only: bought when no spot/habitat/zone upgrade is available. Ranks unlock Journal pages, habitat "
           "decor and signature VFX (progression, not income). Every rank costs less than ~24 h of late income so the offline cap never blocks it. First run (5 ranks from 5M, always available) starved "
           "normal progression and ran dry by day 180")

# ---------------- migration & tracking ----------------
param("cycle_s", 300, {"V3": 360}, 360, source="D-013 (5 min) vs V3 UTC slots")
param("grand_every", "every 8th migration (~40 min)", {"V3": "slot % 5 == 0 (:00 and :30)"}, 5)
param("windows", "v1: herd 0-105 s, Calling Circle 90-110 s, draw at 110", "V3.1: visibility -30..178, pledge -30..20, "
      "claim start 20..158, claims close 161, Leader draw 178, Straggler needs 60 s present",
      {"visible": (-30, 178), "pledge": (-30, 20), "claim_start": (20, 158), "claim_end": 161, "draw": 178,
       "hold_s": 3.0, "straggler_min_s": 60}, note="Seeing the preview gives no eligibility")
param("followers_per_herd", "clamp(players + 2, 6, 10)", {"v2/V3": 10}, 10)
param("bond", {"start": 1.0, "step": .25, "max": 3.0}, "V3 Pledge replaces Trust; Bond unchanged",
      {"start": 1.0, "step": .25, "max": 3.0})
param("tracking", "none", "V3: 1 charge per 12 min, 1 banked, +1 free per day",
      {"recharge_s": 720, "max_banked": 1, "daily_free": 1, "free_stacks": False},
      conflict="V3.1 sim granted 1 banked + 1 free on EVERY session (bug)")
param("trail", "none", "3 clues + den, 3 s Call", {"clues": 3, "abandon_timeout_s": 600, "duration_s": 90}, approval=False)

# ---------------- trading ----------------
param("trading", {"scope": "same server", "max_items": 9, "coins": True, "coin_burn": .05, "rank": 5,
                  "playtime_h": 1, "account_age_d": 7, "lopsided_warning": "summed rarity < 1/3"},
      "unchanged in reviews",
      {"scope": "same server", "max_items": 9, "coins": True, "coin_burn": .05, "rank": 5, "playtime_h": 1,
       "account_age_d": 7, "lopsided_warning": "summed log-rarity < 1/3 (exact size rarity)"},
      note="Rarity score now uses exact size rarity (SIZE_RARITY_FINAL)", source="TRADING_SYSTEM")

# ---------------- canonical values and helpers ----------------
CFG = {k: v["rec"] for k, v in P.items()}

ALT = {  # named alternatives the sims may test (each documented above)
    "base_income": {"v1": P["base_income"]["baseline"], "v31": P["base_income"]["proposed"]["V3/V3.1"]},
    "size_income": {"v1": P["size_income"]["baseline"], "v31": P["size_income"]["proposed"]["V3/V3.1"]},
    "coat_income": {"v1": P["coat_income"]["baseline"], "v31": P["coat_income"]["proposed"]["V2/V3.1"]},
    "offline": {"v1": P["offline"]["baseline"], "v3": P["offline"]["proposed"]["V3"]},   # v1 keeps the Long Rest pass
    "habitat_levels": {"v1": P["habitat_levels"]["baseline"]},
    "spots": {"v1": P["spots"]["baseline"]},
    "habitat_levels_v1": P["habitat_levels"]["baseline"],
}

SPECIES = [  # id, tier, habitat, rig, variance (v1 catalog), verb (V3.2 mapping)
    ("clovertail", "Common", "Meadow", "Quad-S", "High", "Dig"),
    ("bumbleboar", "Uncommon", "Meadow", "Quad-S", "Standard", "Sniff"),
    ("dandelynx", "Rare", "Meadow", "Quad-S", "Standard", "Sniff"),
    ("sunstag", "Epic", "Meadow", "Quad-L", "Low", "Glow"),
    ("reedwhistle", "Common", "Wetland", "Bird", "High", "Glow"),
    ("lilypaw", "Uncommon", "Wetland", "Quad-S", "Standard", "Dig"),
    ("mossmoose", "Rare", "Wetland", "Quad-L", "Standard", "Shove"),
    ("tidewing", "Epic", "Wetland", "Bird", "Low", "Glow"),
    ("pinecub", "Common", "Pine Ridge", "Quad-S", "High", "Shove"),
    ("barkbeak", "Uncommon", "Pine Ridge", "Bird", "Standard", "Sniff"),
    ("ridgehorn", "Rare", "Pine Ridge", "Quad-L", "Standard", "Shove"),
    ("grovehorn", "Legendary", "Pine Ridge", "Quad-L", "Low", "Glow"),
]
SPECIES_BY_TIER = {t: [s for s in SPECIES if s[1] == t] for t in TIERS}
Z_CUTS = [N.inv_cdf(p) for p in CFG["class_percentiles"]]


def sigma_of(species, cfg=CFG):
    return cfg["sigma_values"]["Standard"] if cfg["sigma_mode"] == "single" else cfg["sigma_values"][species[4]]


def size_of(z, sigma, cfg=CFG):
    lo, hi = cfg["size_clamp"]
    return min(hi, max(lo, math.exp(sigma * z)))


def size_tail(z):
    """Exact one-sided tail on the side the creature sits: P(as extreme in that direction). Uses z, not class."""
    return N.cdf(-abs(z))


def scenario(name, **changes):
    """An explicit alternative: a copy of CFG with named overrides. The name is printed in every sim output."""
    for k in changes:
        assert k in CFG or k.startswith("_"), f"unknown parameter {k}"   # _keys = derived run settings (prices, scale)
    c = dict(CFG)
    c.update(changes)
    c["_name"] = name
    return c


CFG["_name"] = "recommended"


def _fmt(v):
    if isinstance(v, dict):
        return "; ".join(f"{k} {_fmt(x)}" for k, x in v.items())
    if isinstance(v, float):
        return f"{v:.4g}"
    if isinstance(v, (list, tuple)):
        return " / ".join(_fmt(x) for x in v)
    return str(v)


def write_table(path):
    rows = ["| Parameter | Baseline (design docs, PROPOSED) | Review proposals | Conflict | **V3.2 recommended** | Owner approval |",
            "|---|---|---|---|---|---|"]
    for k, v in P.items():
        cells = [k, _fmt(v["baseline"]), _fmt(v["proposed"]), v["conflict"] or "-", f"**{_fmt(v['rec'])}**" +
                 (f" ({v['note']})" if v["note"] else ""), "required" if v["approval"] else "no (derived/technical)"]
        rows.append("| " + " | ".join(c.replace("|", "/") for c in cells) + " |")
    with open(path, "w", encoding="utf8") as f:
        f.write("\n".join(rows) + "\n")


if __name__ == "__main__":
    # self-checks
    for k in ("follower_tiers", "leader_tiers_normal", "leader_tiers_grand", "trail_tiers", "trail_tiers_matched", "coat_probs"):
        assert abs(sum(CFG[k].values()) - 1) < 1e-9, k
    assert len(SPECIES) == 12 and {s[1] for s in SPECIES} == set(TIERS)
    assert all(SPECIES_BY_TIER[t] for t in TIERS)
    assert abs(sum(v[0] for v in CFG["traits"].values()) - (1 / 30 + 1 / 40 + 1 / 40 + 1 / 50)) < 1e-12   # 10.333%
    assert len(CFG["size_income"]) == 9 and CFG["size_income"] == CFG["size_income"][::-1]
    assert abs(1 / size_tail(math.log(2.85) / .20) - 12_227_473) < 2e3
    out = os.path.join(os.path.dirname(__file__), "balance_config_table.md")
    write_table(out)
    assert os.path.getsize(out) > 2000
    print(f"{len(P)} parameters; table written to {out}")
