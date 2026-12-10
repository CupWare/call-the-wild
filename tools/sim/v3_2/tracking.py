"""Account-level Tracking charge model (V3.2, PROPOSED). Fixes the V3.1 bug that granted a banked charge and a
free charge at the start of EVERY session.

State (saved in the profile): charges (earned, 0..max_banked), free (0/1, the daily free charge),
progress (seconds of active play toward the next earned charge), free_day (UTC day the free charge was granted).
Rules (all from balance_config.CFG["tracking"]):
  - progress grows only during active play, and only while charges < max_banked (no hidden stockpile)
  - every recharge_s of progress converts into one earned charge; the remainder carries to the next session
  - the daily free charge is granted at the first session of a UTC day; it does not stack (away 5 days = 1 free)
  - spending uses the free charge first (it is the one that would be lost at day rollover)
Run:  python tools/sim/v3_2/tracking.py   -> tracking_output.txt (traces + yield table + self-checks)
"""
import os
import random
import zlib
import sys

sys.path.insert(0, os.path.dirname(__file__))
from balance_config import CFG  # noqa: E402

CYCLE, W = CFG["cycle_s"], CFG["windows"]

DAY = 86400


class Tracker:
    def __init__(self, cfg=CFG):
        t = cfg["tracking"]
        self.recharge, self.cap, self.stack = t["recharge_s"], t["max_banked"], t["free_stacks"]
        self.charges, self.free, self.progress, self.free_day = 0, 0, 0.0, -1
        self.granted_free = self.earned = self.spent = 0

    def start_session(self, t):
        day = int(t // DAY)
        if day != self.free_day:
            self.free = min(self.free + 1, 9) if self.stack else 1
            self.free_day = day
            self.granted_free += 1
        self.check()

    def play(self, seconds):
        """Active play. Returns the times (offsets) at which earned charges appear."""
        appeared, elapsed = [], 0.0
        while seconds > 1e-9:
            if self.charges >= self.cap:
                break                                  # full: recharge pauses, nothing accumulates
            need = self.recharge - self.progress
            step = min(need, seconds)
            self.progress += step
            seconds -= step
            elapsed += step
            if self.progress >= self.recharge - 1e-9:
                self.progress = 0.0
                self.charges += 1
                self.earned += 1
                appeared.append(elapsed)
        self.check()
        return appeared

    def available(self):
        return self.charges + self.free

    def spend(self):
        assert self.available() > 0, "spent a charge that does not exist"
        if self.free:
            self.free -= 1
        else:
            self.charges -= 1
        self.spent += 1
        self.check()

    def check(self):
        assert 0 <= self.charges <= self.cap, self.charges
        assert self.free in (0, 1) or self.stack
        assert 0 <= self.progress < self.recharge + 1e-6
        assert self.progress == 0 or self.charges < self.cap


def run_session(tr, t0, minutes, use_p, rng, trail_s, herd_first=True):
    """Play one session; spend a charge whenever one is available (with probability use_p per decision) and no
    trail is running. Returns number of trails started."""
    tr.start_session(t0)
    t, end, started, busy_until = 0.0, minutes * 60.0, 0, 0.0
    step = 30.0                                       # decision points every 30 s of play
    while t < end:
        rel = (t0 + t) % CYCLE
        in_herd = herd_first and W["claim_start"][0] <= rel < W["claim_end"]   # Calling the herd comes first
        if t >= busy_until and not in_herd and tr.available() and rng.random() < use_p:
            tr.spend()
            started += 1
            busy_until = t + trail_s
        dt = min(step, end - t)
        tr.play(dt)
        t += dt
    return started


def trace(lines):
    rng = random.Random(1)
    lines.append("## 1. Trace: one Regular player, 2 x 30 min per day, always uses charges")
    lines.append("| UTC day/time | Event | Earned charges | Free | Progress (s) | Trails started |")
    lines.append("|---|---|---|---|---|---|")
    tr = Tracker()
    for d in range(3):
        for hh in (8, 19):
            t0 = d * DAY + hh * 3600
            tr.start_session(t0)
            lines.append(f"| d{d} {hh:02d}:00 | join | {tr.charges} | {tr.free} | {tr.progress:.0f} | |")
            n = run_session(tr, t0, 30, 1.0, rng, 90)
            lines.append(f"| d{d} {hh:02d}:30 | leave | {tr.charges} | {tr.free} | {tr.progress:.0f} | {n} |")
    lines.append(f"Totals: free granted {tr.granted_free}, earned {tr.earned}, spent {tr.spent} (3 days).")
    lines.append("\n## 2. Trace: stops mid-recharge, returns after 5 days, does not stack")
    tr = Tracker()
    tr.start_session(0)
    tr.play(500)
    lines.append(f"- day 0: 500 s played, never spends: earned {tr.charges}, free {tr.free}, progress {tr.progress:.0f} s")
    tr.play(1000)
    lines.append(f"- day 0: +1000 s: earned {tr.charges} (cap {tr.cap}), progress {tr.progress:.0f} s (paused at cap)")
    tr.start_session(5 * DAY + 60)
    lines.append(f"- day 5: rejoins: earned {tr.charges}, free {tr.free} (one free, not five)")
    tr.spend(); tr.spend()
    tr.play(200)
    lines.append(f"- day 5: spends both, plays 200 s: earned {tr.charges}, progress {tr.progress:.0f} s")
    assert tr.charges == 0 and abs(tr.progress - 200) < 1e-6


def yields(lines, use_p=0.5, complete=0.9, days=60, runs=400):
    from migration import STYLES                       # same play styles as the supply model
    lines.append(f"\n## 3. Trails per day by play style (stateful; {runs} players x {days} days)")
    lines.append(f"Behaviour (ASSUMPTION): at each 30 s decision point outside a herd's claim window, a player with a charge "
                 f"starts a trail with probability {use_p}; a trail takes 90 s.")
    lines.append("| Style | Sessions x min | V3.1 formula (per day) | **Stateful trails/day** | Creatures/day (x completion "
                 f"{complete}) | p10-p90 trails/day |")
    lines.append("|---|---|---|---|---|---|")
    out = {}
    for name, (share, n, mins) in STYLES.items():
        rng, per = random.Random(zlib.crc32(name.encode())), []
        for r in range(runs):
            tr, tot = Tracker(), 0
            for d in range(days):
                starts = sorted(rng.uniform(0, DAY - mins * 60) for _ in range(n))
                for s in starts:
                    tot += run_session(tr, d * DAY + s, mins, use_p, rng, 90)
            per.append(tot / days)
        per.sort()
        mean = sum(per) / runs
        old = n * (1 + mins / 12) + 1
        out[name] = mean * complete
        lines.append(f"| {name} | {n} x {mins} | {old:.2f} charges | **{mean:.2f}** | {mean * complete:.2f} | "
                     f"{per[runs // 10]:.2f}-{per[9 * runs // 10]:.2f} |")
    lines.append("\n| use_p (sensitivity) | Casual | Regular | Dedicated |")
    lines.append("|---|---|---|---|")
    for u in (0.1, 0.25, 0.5, 1.0):
        row = []
        for name, (share, n, mins) in STYLES.items():
            rng, tot = random.Random(zlib.crc32(f"{name}{u}".encode())), 0
            for r in range(100):
                tr = Tracker()
                for d in range(30):
                    for s0 in sorted(rng.uniform(0, DAY - mins * 60) for _ in range(n)):
                        tot += run_session(tr, d * DAY + s0, mins, u, rng, 90)
            row.append(tot / 3000)
        lines.append(f"| {u} | " + " | ".join(f"{x:.2f}" for x in row) + " |")
    # edge players
    rng = random.Random(7)
    tr, tot = Tracker(), 0
    for d in range(30):
        for k in range(6):                             # 6 short logins of 3 min
            tot += run_session(tr, d * DAY + k * 4 * 3600, 3, 1.0, rng, 90)
    lines.append(f"\n- Many short logins (6 x 3 min/day, 30 days): {tot / 30:.2f} trails/day "
                 f"(V3.1 formula would give {6 * (1 + 3 / 12) + 1:.2f}).")
    tr, tot = Tracker(), 0
    for d in range(30):
        tot += run_session(tr, d * DAY + 3600, 20, 0.0, rng, 90)
    lines.append(f"- Never uses charges (20 min/day): {tot} trails, holds earned {tr.charges}, free {tr.free}: nothing stockpiles.")
    return out


if __name__ == "__main__":
    lines = ["# Tracking state model output (V3.2). Generated by tools/sim/v3_2/tracking.py"]
    trace(lines)
    res = yields(lines)
    lines.append("\nself-check passed")
    path = os.path.join(os.path.dirname(__file__), "tracking_output.txt")
    open(path, "w", encoding="utf8").write("\n".join(lines) + "\n")
    assert os.path.getsize(path) > 500
    print("\n".join(lines))
