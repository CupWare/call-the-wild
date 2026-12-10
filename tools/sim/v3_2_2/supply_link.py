"""Bridge to the V3.2 supply model (migration bags + stateful Tracking). Kept separate so rarity.py stays import-light."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "v3_2"))
import supply  # noqa: E402


def dau_tiers():
    if not os.path.exists(os.path.join(os.path.dirname(supply.__file__), "supply_bags.json")):
        raise SystemExit("run tools/sim/v3_2/migration.py first (writes supply_bags.json)")
    return supply.daily()[1]
