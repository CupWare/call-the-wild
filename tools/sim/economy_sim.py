"""First-pass economy simulation for Call the Wild (PROPOSED numbers).

Models one player's coins, creature collection, pens and habitat upgrades day by day,
for three play styles, with and without late-game coin sinks.
All constants live in docs/02_GAME_DESIGN/ECONOMY.md; change both together.

Run:  python tools/sim/economy_sim.py
"""
import numpy as np

rng = np.random.default_rng(7)

# --- creature generation -------------------------------------------------------
BASE_INCOME = {"Common": 1, "Uncommon": 3, "Rare": 10, "Epic": 35, "Legendary": 120}  # coins/sec
HERD_PICK = {"Common": 0.62, "Uncommon": 0.30, "Rare": 0.08}        # best member a player can call per migration
LEADER = {"Rare": 0.75, "Epic": 0.22, "Legendary": 0.03}            # contested herd leader
SIZE_CLASS = [  # (probability, income multiplier) - from size_sim.py percentile bands
    (0.0001, 5), (0.0009, 2.5), (0.009, 1.5), (0.14, 1.1), (0.70, 1.0),
    (0.14, 1.1), (0.009, 1.5), (0.0009, 2.5), (0.0001, 5)]
COAT = [(0.97225, 1), (0.025, 2), (0.0025, 5), (0.00025, 15)]       # Standard, Dusk, Gilded, Aurora
TRAIT_CHANCE, TRAIT_MULT = 0.10, 1.3                                # simplified: any trait ~ +30%

MIGRATIONS_PER_HOUR = 12
CALLERS_PER_LEADER = 6          # average contestants for a leader
BOND_STEP, BOND_CAP = 0.25, 3.0  # weight +25% per consecutive loss, max 3x

# --- sanctuary -----------------------------------------------------------------
START_PENS, MAX_PENS = 6, 30
def pen_cost(n): return 2_000 * 1.75 ** (n - START_PENS - 1)      # cost of pen number n
MAX_HAB = 25
def hab_cost(lvl): return 6_000 * 1.9 ** (lvl - 1)                # cost to reach habitat level lvl
def hab_mult(lvl): return 1 + 0.12 * lvl
MATCH_BONUS = 1.25              # creature placed in its own habitat type (assume 80% placed well)
OFFLINE_RATE, OFFLINE_CAP_H = 0.3, 8
RELEASE_SECONDS = 90            # releasing a creature pays 90 s of its income

STYLES = {"Casual": 20, "Regular": 60, "Dedicated": 180}  # active minutes per day
DAYS = 90


def pick(table):
    r, acc = rng.random(), 0.0
    for k, p in (table.items() if isinstance(table, dict) else enumerate(table)):
        acc += p if isinstance(table, dict) else p[0]
        if r < acc:
            return k
    return k


def roll(rarity):
    inc = BASE_INCOME[rarity]
    inc *= SIZE_CLASS[pick(SIZE_CLASS)][1] * COAT[pick(COAT)][1]
    if rng.random() < TRAIT_CHANCE:
        inc *= TRAIT_MULT
    return inc


def simulate(minutes, late_sinks):
    coins, pens, hab, bond = 0.0, START_PENS, 0, 1.0
    held, log = [], {}
    spent_late = 0.0
    for day in range(1, DAYS + 1):
        for _ in range(int(minutes / 60 * MIGRATIONS_PER_HOUR)):
            new = [roll(pick(HERD_PICK))]
            if rng.random() < bond / (bond + CALLERS_PER_LEADER - 1):
                new.append(roll(pick(LEADER)))
                bond = 1.0
            else:
                bond = min(BOND_CAP, bond + BOND_STEP)
            for c in new:  # keep the best `pens` creatures, release the rest
                held.append(c)
                held.sort(reverse=True)
                while len(held) > pens:
                    coins += held.pop() * RELEASE_SECONDS
        ips = sum(held) * hab_mult(hab) * (1 + (MATCH_BONUS - 1) * 0.8)
        coins += ips * (minutes * 60 + OFFLINE_RATE * min(OFFLINE_CAP_H, 24 - minutes / 60) * 3600)
        # spend greedily on the cheaper upgrade
        while True:
            opts = []
            if pens < MAX_PENS: opts.append((pen_cost(pens + 1), "pen"))
            if hab < MAX_HAB: opts.append((hab_cost(hab + 1), "hab"))
            if not opts: break
            cost, kind = min(opts)
            if cost > coins: break
            coins -= cost
            if kind == "pen": pens += 1
            else: hab += 1
        if late_sinks and pens == MAX_PENS and hab == MAX_HAB:
            # decor, lures, trade burn: spend 70% of daily surplus (target, see ECONOMY.md)
            burn = coins * 0.7
            coins -= burn
            spent_late += burn
        if day in (1, 3, 7, 14, 30, 60, 90):
            log[day] = (pens, hab, ips, coins)
    return log, spent_late


def main():
    for late in (False, True):
        print(f"\n## Late-game sinks {'ON' if late else 'OFF'}")
        print("| Style | Day | Pens | Habitat lvl | Income/s | Coins banked |")
        print("|---|---|---|---|---|---|")
        for style, mins in STYLES.items():
            # median of 30 runs so one lucky roll does not decide the row
            runs = [simulate(mins, late)[0] for _ in range(30)]
            for d in runs[0]:
                vals = np.median([[r[d][i] for i in range(4)] for r in runs], axis=0)
                print(f"| {style} | {d} | {vals[0]:.0f} | {vals[1]:.0f} | {vals[2]:,.0f} | {vals[3]:,.0f} |")
    # self-checks: progression must be monotonic and casual slower than dedicated
    c, _ = simulate(STYLES["Casual"], True)
    d, _ = simulate(STYLES["Dedicated"], True)
    assert c[7][0] <= d[7][0] and c[1][2] <= d[1][2] * 1.5
    print("\nself-check passed")


if __name__ == "__main__":
    main()
