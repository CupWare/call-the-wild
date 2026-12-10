"""Rebuild every V3.2 output in dependency order (all seeds are fixed, so outputs are reproducible).
balance_config -> migration (writes supply_bags.json) -> tracking -> size_rarity -> trading -> economy
Run:  python tools/sim/v3_2/run_all.py      (~35-45 min on 16 processes; economy is most of it)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for script in ("balance_config.py", "migration.py", "tracking.py", "size_rarity.py", "trading.py", "economy.py"):
    print("==", script, flush=True)
    subprocess.run([sys.executable, os.path.join(HERE, script)], check=True, cwd=HERE, stdout=subprocess.DEVNULL)
for out in ("balance_config_table.md", "migration_output.txt", "tracking_output.txt", "size_rarity_output.txt",
            "trading_output.txt", "economy_output.txt"):
    assert os.path.getsize(os.path.join(HERE, out)) > 500, out
print("all outputs rebuilt")
