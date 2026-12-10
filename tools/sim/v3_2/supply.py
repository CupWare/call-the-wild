"""Creature supply per player and per DAU (V3.2): herd rewards from migration.py's saved bags + Tracking from the
stateful tracker. Shared by size_rarity.py, economy.py and trading.py so all report the same supply.
Run migration.py first (it writes supply_bags.json)."""
import json
import os
import random
import sys
import zlib

sys.path.insert(0, os.path.dirname(__file__))
from balance_config import CFG, TIERS  # noqa: E402
from migration import STYLES  # noqa: E402
import tracking  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
TEAM_COVER = 0.75          # ASSUMPTION: a team of 3 covers the den's verb 3 times in 4
TRAIL_USE_P = 0.5          # ASSUMPTION (tracking.py sensitivity table)
TRAIL_COMPLETE = 0.9       # ASSUMPTION: started trails finished


def bags():
    with open(os.path.join(HERE, "supply_bags.json")) as f:
        return json.load(f)


def trail_mix(cfg=CFG):
    return {t: (1 - TEAM_COVER) * cfg["trail_tiers"].get(t, 0) + TEAM_COVER * cfg["trail_tiers_matched"].get(t, 0)
            for t in TIERS}


def tracks_per_day(style, runs=100, days=30):
    share, n, mins = STYLES[style]
    rng, tot = random.Random(zlib.crc32(style.encode())), 0
    for r in range(runs):
        tr = tracking.Tracker()
        for d in range(days):
            for s in sorted(rng.uniform(0, tracking.DAY - mins * 60) for _ in range(n)):
                tot += tracking.run_session(tr, d * tracking.DAY + s, mins, TRAIL_USE_P, rng, 90)
    return tot / (runs * days) * TRAIL_COMPLETE


def daily(cfg=CFG):
    """Mean creatures per player per day by style and per DAU, split by tier and source."""
    b = bags()
    mix = trail_mix(cfg)
    out = {}
    for style, (share, n, mins) in STYLES.items():
        herd = {t: 0.0 for t in TIERS}
        for sess in b[style]:
            for t, src in sess:
                herd[t] += 1
        herd = {t: v * n / len(b[style]) for t, v in herd.items()}
        tr = tracks_per_day(style)
        out[style] = {"herd": herd, "track": {t: tr * mix[t] for t in TIERS}, "share": share}
    dau = {t: sum(o["share"] * (o["herd"][t] + o["track"][t]) for o in out.values()) for t in TIERS}
    return out, dau


if __name__ == "__main__":
    out, dau = daily()
    for s, o in out.items():
        print(s, round(sum(o["herd"].values()), 2), "herd +", round(sum(o["track"].values()), 2), "track")
    print("per DAU", round(sum(dau.values()), 2), {t: round(v, 3) for t, v in dau.items()})
