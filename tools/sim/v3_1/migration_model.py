"""Shared V3.1 event model: migrations, rewards and Tracking. Used by size_supply_audit.py and
economy_final.py so both report the SAME creature supply.

Rules modelled (docs/08_HANDOFF/V3_1/CORE_GAMEPLAY_V3_1.md, all PROPOSED):
  slots every 360 s on a UTC clock; Grand = slot index % 5 == 0 (:00 and :30), replacing a regular herd
  per slot T (seconds relative to T):
    visible window     T-30 .. T+178   preview cards, herd on the map, Leader until it leaves
    pledge window      T-30 .. T+20    must be in the server to pledge
    claim-start window T+20 .. T+158   a Follower call must START here (3 s hold ends by T+161)
    claim window end   T+161           Followers leave the trail
    Leader draw        T+178           among pledgers still in the server
    Straggler          non-pledgers with no claim, present >= 60 s inside T+20..T+161 and present at T+161;
                       losing pledgers present at T+178; delivered T+193 (lowest-value leftovers first)
  10 Followers + 1 Leader spawned per herd. One reward per player per herd at most.
Tracking (exact sequence, see the doc): 1 charge per 12 min, 1 banked, +1 free trail per day;
  a trail = 3 clues -> 1 den; the den is rolled at trail start; completing the trail always yields the
  den's creature; abandoning loses it and the charge. Yield = TRAIL_USE x TRAIL_COMPLETE per charge.
All behaviour numbers are ASSUMPTIONS (listed in ASSUMPTIONS below and in the docs).
"""
import math
import random
from bisect import bisect
from itertools import accumulate

CYCLE = 360
VIS = (-30, 178)
PLEDGE = (-30, 20)
CLAIM_START = (20, 158)
CLAIM_END = 161
DRAW = 178
HOLD = 3.0
REACH = 9.0          # max walk from anywhere on the ring area to the nearest grazing stop (s)
STRAGGLER_MIN = 60.0

ASSUMPTIONS = {
    "P_ACTIVE": 0.85,         # present non-pledgers who actively call a Follower (others track/trade/AFK)
    "TRAIL_USE": 0.80,        # share of available Tracking charges players use
    "TRAIL_COMPLETE": 0.90,   # share of started trails finished (den reached and creature called)
    "ARRIVALS_PER_MIN": 0.185,  # player arrivals per server per minute (gives ~5.5-6 players present)
    "SERVER_CAP": 8,
    "BOND_START": ([1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5], [.30, .20, .15, .12, .10, .08, .05]),
}
STYLES = {  # share of DAU, sessions/day, minutes per session
    "Casual": (0.50, 1, 20), "Regular": (0.35, 2, 30), "Dedicated": (0.15, 3, 60)}

FOLLOWER_T = (["Common", "Uncommon", "Rare"], [.62, .30, .08])
TRAIL_T = (["Common", "Uncommon", "Rare"], [.70, .25, .05])
TRAIL_T_MATCHED = (["Common", "Uncommon", "Rare"], [.55, .35, .10])   # team covers the den's verb
LEADER_T = {False: {"Rare": .78, "Epic": .20, "Legendary": .02}, True: {"Epic": .88, "Legendary": .12}}
BASE = {"Common": 1, "Uncommon": 2, "Rare": 4, "Epic": 8, "Legendary": 15}
SIGMA = 0.20
CLASS_P = [1e-4, 1e-3, 1e-2, .15, .85, .99, .999, .9999]
CLASSES = ["Microscopic", "Pocket", "Tiny", "Small", "Normal", "Large", "Huge", "Colossal", "Titanic"]
SIZE_M = [2, 1.6, 1.3, 1.05, 1, 1.05, 1.3, 1.6, 2]
COAT_P, COAT_M = [.97225, .025, .0025, .00025], [1, 1.3, 1.6, 2]


def _z_cut(p):  # inverse normal CDF via bisection on erf (stdlib only)
    lo, hi = -10.0, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if 0.5 * (1 + math.erf(mid / math.sqrt(2))) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


Z_CUTS = [_z_cut(p) for p in CLASS_P]
COAT_C = list(accumulate(COAT_P))


class Model:
    def __init__(self, seed, team_verbs=3, **over):
        self.R = random.Random(seed)
        self.A = {**ASSUMPTIONS, **over}
        self.team_cover = team_verbs / 4  # share of den verbs the player's team can open

    def draw(self, cum):
        return min(bisect(cum, self.R.random() * cum[-1]), len(cum) - 1)

    def creature(self, tier, source):
        R = self.R
        z = R.gauss(0, 1)
        cls = bisect(Z_CUTS, z)
        coat = self.draw(COAT_C)
        trait = R.random() < .1
        inc = BASE[tier] * SIZE_M[cls] * COAT_M[coat] * (1.2 if trait else 1)
        return {"tier": tier, "z": z, "cls": cls, "coat": coat, "inc": inc, "src": source, "age": 0.0}

    def tier(self, table):
        names, p = table
        return names[self.draw(list(accumulate(p)))]

    def leader_tier(self, grand, pop):
        t = dict(LEADER_T[grand])
        if pop < 6:
            for k in ("Epic", "Legendary"):
                if k in t:
                    t[k] *= pop / 6
        names = list(t)
        return names[self.draw(list(accumulate(t[k] for k in names)))]

    # ---------- one server, many herds ----------
    def run_server(self, t_start, t_end, me=None, warmup=1800):
        """Simulate a server between t_start and t_end (absolute UTC seconds).
        Other players arrive as a Poisson process; `me` = (join, leave, bond) is inserted if given.
        Returns (herd_records, rewards_by_agent, agents)."""
        R, A = self.R, self.A
        agents = []
        t = t_start - warmup
        rate = A["ARRIVALS_PER_MIN"] / 60
        mix = [(s, n * sh) for s, (sh, n, m) in STYLES.items()]
        cum = list(accumulate(w for _, w in mix))
        while t < t_end:
            t += R.expovariate(rate)
            present = sum(1 for a in agents if a["join"] <= t < a["leave"])
            if present >= A["SERVER_CAP"] - (1 if me and me[0] <= t < me[1] else 0):
                continue
            style = mix[self.draw(cum)][0]
            mins = STYLES[style][2]
            bonds, bw = A["BOND_START"]
            agents.append({"id": len(agents), "join": t, "leave": t + mins * 60, "style": style,
                           "bond": bonds[self.draw(list(accumulate(bw)))], "me": False})
        if me:
            agents.append({"id": len(agents), "join": me[0], "leave": me[1], "style": "me",
                           "bond": me[2], "me": True})
        rewards = {a["id"]: [] for a in agents}
        herds = []
        first = math.ceil((t_start - VIS[1]) / CYCLE)
        last = math.floor((t_end - VIS[0]) / CYCLE)
        for k in range(first, last + 1):
            herds.append(self.herd(k, agents, rewards))
        return herds, rewards, agents

    def herd(self, k, agents, rewards):
        R, A = self.R, self.A
        T = k * CYCLE
        grand = k % 5 == 0
        rel = [(a, a["join"] - T, a["leave"] - T) for a in agents if a["join"] < T + VIS[1] and a["leave"] > T + VIS[0]]
        pop = sum(1 for a, j, l in rel if j <= 20 < l) or 1
        followers = sorted((self.creature(self.tier(FOLLOWER_T), "follower") for _ in range(10)),
                           key=lambda c: -c["inc"])
        pledgers, claimers, straggle = [], [], []
        for a, j, l in rel:
            can_pledge = j <= PLEDGE[1] and l > PLEDGE[0]
            if can_pledge and (grand or a["bond"] >= 2.0):
                pledgers.append((a, j, l))
                continue
            start = max(j, CLAIM_START[0]) + REACH
            if start <= CLAIM_START[1] and l >= start + HOLD and R.random() < A["P_ACTIVE"]:
                claimers.append(a)
                continue
            inside = max(0.0, min(l, CLAIM_END) - max(j, CLAIM_START[0]))
            if inside >= STRAGGLER_MIN and l >= CLAIM_END:
                straggle.append(a)
        R.shuffle(claimers)                               # contest order is random (contest window)
        rec = {"k": k, "grand": grand, "present": len(rel), "spawned": 11,
               "follower": 0, "straggler": 0, "leader": 0, "pledgers": len(pledgers), "unclaimed": 0}
        for a in claimers:
            rewards[a["id"]].append(followers.pop(0))     # best remaining by value
            rec["follower"] += 1
        live = [p for p in pledgers if p[2] > DRAW]
        if live:
            tot = sum(p[0]["bond"] for p in live)
            r, acc, win = R.random() * tot, 0.0, live[-1]
            for p in live:
                acc += p[0]["bond"]
                if r < acc:
                    win = p
                    break
            rewards[win[0]["id"]].append(self.creature(self.leader_tier(grand, pop), "leader"))
            win[0]["bond"] = 1.0
            rec["leader"] = 1
            for p in live:
                if p is not win:
                    p[0]["bond"] = min(3.0, p[0]["bond"] + .25)
                    straggle.append(p[0])
        R.shuffle(straggle)
        followers.reverse()                               # lowest value first
        for a in straggle:
            rewards[a["id"]].append({**followers.pop(0), "src": "straggler"})
            rec["straggler"] += 1
        rec["unclaimed"] = len(followers) + (0 if rec["leader"] else 1)
        return rec

    # ---------- Tracking ----------
    def trails(self, minutes, first_of_day):
        """Creatures from Tracking in one session (exact sequence in the doc)."""
        R, A = self.R, self.A
        charges = 1 + minutes / 12 + (1 if first_of_day else 0)   # 1 banked at join (away >= 12 min)
        n = int(charges) + (R.random() < charges % 1)
        out = []
        for _ in range(n):
            if R.random() >= A["TRAIL_USE"]:
                continue
            table = TRAIL_T_MATCHED if R.random() < self.team_cover else TRAIL_T
            den = self.creature(self.tier(table), "track")         # rolled at trail start
            if R.random() < A["TRAIL_COMPLETE"]:
                out.append(den)
        return out

    def session(self, t0, minutes, bond, first_of_day):
        """One player session inside a simulated server. Returns (creatures, bond_after, herd_records)."""
        me = (t0, t0 + minutes * 60, bond)
        herds, rewards, agents = self.run_server(t0 - 60, t0 + minutes * 60 + 60, me=me)
        mine = agents[-1]
        got = rewards[mine["id"]] + self.trails(minutes, first_of_day)
        return got, mine["bond"], herds
