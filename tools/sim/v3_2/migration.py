"""V3.2 migration model and validation. Balance values come from balance_config.CFG; player behaviour values are
ASSUMPTIONS listed in BEHAVIOUR and varied in the sensitivity table.

Changes from V3.1 (tools/sim/v3_1/migration_model.py, kept as the record):
  - Pledging is a player CHOICE (expected-value logit), not "everyone pledges on Grand".
  - Low-population Leader adjustment is based on pledgers at the draw and actually moves probability
    (V3.1 scaled Epic and Legendary together for Grand herds, so normalising left the ratio unchanged).
  - Self-checks: one reward per player per herd, conservation of the 11 spawned creatures, at most one Leader.
  - Multiple seeds; per-session reward bags saved for the economy (supply_bags.json).
  - Tracking is NOT simulated here: it is account-level state (tracking.py).

Run:  python tools/sim/v3_2/migration.py   -> migration_output.txt, supply_bags.json   (~2-3 min, 16 processes)
"""
import json
import math
import os
import random
import sys
from bisect import bisect
from itertools import accumulate
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(__file__))
from balance_config import CFG, TIERS  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
STYLES = {"Casual": (0.50, 1, 20), "Regular": (0.35, 2, 30), "Dedicated": (0.15, 3, 60)}  # DAU share, sessions/day, min
BEHAVIOUR = {                      # ASSUMPTIONS (not balance values)
    "arrivals_per_min": 0.185,     # per server, Poisson; ~6 players present with cap 8
    "server_cap": 8,
    "reach_s": 9.0,                # walk to the nearest grazing stop
    "p_active": 0.85,              # present, non-pledging players who actually Call a Follower
    "unaware": 0.15,               # never consider pledging (new, distracted, don't understand)
    "tau": 0.35,                   # logit temperature on ln(EV pledge / EV follow)
    "follow_choice": 1.3,          # a claimer picks among visible Followers: value premium over the table mean
    "bond_start": ([1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5], [.30, .20, .15, .12, .10, .08, .05]),
}


def ev_tables(cfg):
    v = cfg["base_income"]
    f = sum(p * v[t] for t, p in cfg["follower_tiers"].items()) * BEHAVIOUR["follow_choice"]
    ln = sum(p * v[t] for t, p in cfg["leader_tiers_normal"].items())
    lg = sum(p * v[t] for t, p in cfg["leader_tiers_grand"].items())
    return f, ln, lg, v["Common"]


def leader_table(grand, pledgers, cfg, fix=True):
    t = dict(cfg["leader_tiers_grand" if grand else "leader_tiers_normal"])
    if not fix:                                       # V3.1 rule, kept to show it is a no-op for Grand
        pop = pledgers
        if pop < 6:
            for k in ("Epic", "Legendary"):
                if k in t:
                    t[k] *= pop / 6
        s = sum(t.values())
        return {k: x / s for k, x in t.items()}
    f = min(1.0, pledgers / cfg["leader_lowpop"]["full_at_pledgers"])
    if grand:
        cut = t["Legendary"] * (1 - f)
        t["Legendary"] -= cut
        t["Epic"] += cut
    else:
        cut = (t["Epic"] + t["Legendary"]) * (1 - f)
        t["Epic"] *= f
        t["Legendary"] *= f
        t["Rare"] += cut
    assert abs(sum(t.values()) - 1) < 1e-9
    return t


class Server:
    def __init__(self, seed, cfg=CFG, beh=None):
        self.R = random.Random(seed)
        self.seed = seed
        self.cfg, self.B = cfg, {**BEHAVIOUR, **(beh or {})}
        self.W = cfg["windows"]
        self.n_est = {False: 1.0, True: 2.0}          # players' running estimate of rivals pledging
        self.evf, self.evl_n, self.evl_g, self.evleft = ev_tables(cfg)

    def pick(self, table):
        names = list(table)
        cum = list(accumulate(table[k] for k in names))
        return names[min(bisect(cum, self.R.random() * cum[-1]), len(names) - 1)]

    def decide_pledge(self, a, grand):
        if a["unaware"]:
            return False
        rivals = self.n_est[grand]
        pwin = a["bond"] / (a["bond"] + rivals * 1.5)
        evl = self.evl_g if grand else self.evl_n
        evp = pwin * evl + (1 - pwin) * self.evleft
        x = math.log(evp / self.evf) / self.B["tau"]
        return self.R.random() < 1 / (1 + math.exp(-x))

    def run(self, hours, warmup=0.5):
        R, B, W, cyc = self.R, self.B, self.W, self.cfg["cycle_s"]
        t_end = hours * 3600
        agents, t = [], -warmup * 3600
        mix = [(s, n * sh) for s, (sh, n, m) in STYLES.items()]
        cum = list(accumulate(w for _, w in mix))
        rate = B["arrivals_per_min"] / 60
        while t < t_end:
            t += R.expovariate(rate)
            if sum(1 for a in agents if a["join"] <= t < a["leave"]) >= B["server_cap"]:
                continue
            style = mix[min(bisect(cum, R.random() * cum[-1]), 2)][0]
            bonds, bw = B["bond_start"]
            agents.append({"id": len(agents), "join": t, "leave": t + STYLES[style][2] * 60, "style": style,
                           "bond": bonds[min(bisect(list(accumulate(bw)), R.random()), len(bonds) - 1)],
                           "unaware": R.random() < B["unaware"]})
        rewards = {a["id"]: [] for a in agents}
        self.prov = {a["id"]: [] for a in agents}      # V3.2.2: actual provenance per reward (consumes no randomness)
        self.leader_herds = {}
        herds = []
        for k in range(math.ceil(-W["visible"][0] / cyc), math.floor((t_end - W["visible"][1]) / cyc)):
            herds.append(self.herd(k, agents, rewards))
        return herds, rewards, agents

    def herd(self, k, agents, rewards):
        R, B, W, cfg = self.R, self.B, self.W, self.cfg
        T = k * cfg["cycle_s"]
        grand = k % cfg["grand_every"] == 0
        rel = [(a, a["join"] - T, a["leave"] - T) for a in agents
               if a["join"] < T + W["visible"][1] and a["leave"] > T + W["visible"][0]]
        nf = cfg["followers_per_herd"]
        followers = [self.pick(cfg["follower_tiers"]) for _ in range(nf)]
        followers.sort(key=lambda t: -cfg["base_income"][t])
        pledgers, claimers, straggle = [], [], []
        for a, j, l in rel:
            if j <= W["pledge"][1] and l > W["pledge"][0] and self.decide_pledge(a, grand):
                pledgers.append((a, j, l))
                continue
            start = max(j, W["claim_start"][0]) + B["reach_s"]
            if start <= W["claim_start"][1] and l >= start + W["hold_s"] and R.random() < B["p_active"]:
                claimers.append(a)
                continue
            inside = max(0.0, min(l, W["claim_end"]) - max(j, W["claim_start"][0]))
            if inside >= W["straggler_min_s"] and l >= W["claim_end"]:
                straggle.append(a)
        self.n_est[grand] = 0.7 * self.n_est[grand] + 0.3 * max(0, len(pledgers) - 1)
        got = set()
        rec = {"k": k, "grand": grand, "present": len(rel), "spawned": nf + 1, "follower": 0, "straggler": 0,
               "leader": 0, "pledgers": len(pledgers), "live": 0, "leader_tier": None, "unclaimed": 0}
        R.shuffle(claimers)
        assert len(claimers) <= nf
        for a in claimers:
            rewards[a["id"]].append((followers.pop(0), "follower"))
            self.prov[a["id"]].append([rewards[a["id"]][-1][0], "follower", f"{self.seed}:{k}", grand])
            got.add(a["id"])
            rec["follower"] += 1
        live = [p for p in pledgers if p[2] > W["draw"]]
        losers = set()
        rec["live"] = len(live)
        if live:
            tot = sum(p[0]["bond"] for p in live)
            r, acc, win = R.random() * tot, 0.0, live[-1]
            for p in live:
                acc += p[0]["bond"]
                if r < acc:
                    win = p
                    break
            tier = self.pick(leader_table(grand, len(live), cfg))
            assert win[0]["id"] not in got
            rewards[win[0]["id"]].append((tier, "leader"))
            self.prov[win[0]["id"]].append([tier, "leader_grand" if grand else "leader_normal", f"{self.seed}:{k}", grand])
            self.leader_herds[f"{self.seed}:{k}"] = {
                "grand": grand, "pledgers_at_draw": len(live),
                "lowpop_f": min(1.0, len(live) / cfg["leader_lowpop"]["full_at_pledgers"]),
                "table": leader_table(grand, len(live), cfg)}
            got.add(win[0]["id"])
            win[0]["bond"] = cfg["bond"]["start"]
            rec["leader"], rec["leader_tier"] = 1, tier
            for p in live:
                if p is not win:
                    p[0]["bond"] = min(cfg["bond"]["max"], p[0]["bond"] + cfg["bond"]["step"])
                    straggle.append(p[0])
                    losers.add(p[0]["id"])
        R.shuffle(straggle)
        followers.reverse()                            # lowest value first
        for a in straggle:
            if not followers:
                break
            assert a["id"] not in got, "two rewards in one herd"
            rewards[a["id"]].append((followers.pop(0), "straggler"))
            self.prov[a["id"]].append([rewards[a["id"]][-1][0], "leftover" if a["id"] in losers else "straggler",
                                       f"{self.seed}:{k}", grand])
            got.add(a["id"])
            rec["straggler"] += 1
        rec["unclaimed"] = len(followers) + (1 - rec["leader"])
        assert rec["follower"] + rec["straggler"] + rec["leader"] + rec["unclaimed"] == nf + 1   # conservation
        return rec


def one_seed(args):
    seed, hours, beh = args
    s = Server(seed, beh=beh)
    herds, rewards, agents = s.run(hours)
    bags = {st: [] for st in STYLES}
    bags["_prov"] = {st: [] for st in STYLES}
    for a in agents:
        if a["join"] >= 1800 and a["leave"] <= hours * 3600 - 1800:
            bags[a["style"]].append(rewards[a["id"]])
            bags["_prov"][a["style"]].append(s.prov[a["id"]])
    bags["_herds"] = s.leader_herds
    keys = ("follower", "straggler", "leader", "unclaimed", "present", "pledgers", "live")
    agg = {g: {k: 0 for k in keys} | {"n": 0} for g in (False, True)}
    tiers = {}
    for h in herds:
        a = agg[h["grand"]]
        a["n"] += 1
        for k in keys:
            a[k] += h[k]
        if h["leader_tier"]:
            tiers[(h["grand"], h["leader_tier"])] = tiers.get((h["grand"], h["leader_tier"]), 0) + 1
    return bags, agg, tiers


def run_many(seeds, hours, beh=None, procs=16):
    with Pool(min(procs, len(seeds))) as pool:
        res = pool.map(one_seed, [(s, hours, beh) for s in seeds])
    return res


def summarize(res):
    bags = {st: [] for st in STYLES}
    agg = {g: {} for g in (False, True)}
    for b, a, _ in res:
        for st in STYLES:
            bags[st] += b[st]
        for g in (False, True):
            for k, v in a[g].items():
                agg[g][k] = agg[g].get(k, 0) + v
    per_seed = [sum(len(x) for x in b["Regular"]) / max(1, len(b["Regular"])) for b, _, _ in res]
    return bags, agg, per_seed


if __name__ == "__main__":
    L = ["# Migration validation output (V3.2). Generated by tools/sim/v3_2/migration.py", f"Config: {CFG['_name']}"]
    say = L.append
    # 1. low-population Leader fix
    say("\n## 1. Leader low-population adjustment: expected Legendary per pledger per Grand herd")
    say("| Pledgers at draw | V3.1 rule (no-op for Grand) | V3.2 rule | V3.2 normal herd: Epic+Legendary per pledger |")
    say("|---|---|---|---|")
    for n in (1, 2, 3, 4, 6, 8):
        old = leader_table(True, n, CFG, fix=False)["Legendary"] / n
        new = leader_table(True, n, CFG)["Legendary"] / n
        nn = leader_table(False, n, CFG)
        say(f"| {n} | {old:.4f} | {new:.4f} | {(nn['Epic'] + nn['Legendary']) / n:.4f} |")
    assert abs(leader_table(True, 2, CFG, fix=False)["Legendary"] - .12) < 1e-9          # proves the V3.1 no-op
    assert all(leader_table(True, n, CFG)["Legendary"] / n <= .04 + 1e-9 for n in range(1, 9))

    seeds, hours = list(range(101, 117)), 250
    res = run_many(seeds, hours)
    bags, agg, per_seed = summarize(res)
    say(f"\n## 2. Base run: {len(seeds)} seeds x {hours} server-hours = {len(seeds) * hours:,} h")
    say("| Herd type | Herds | Players present | Pledgers | Pledgers present at draw | Follower | Straggler | Leader | Unclaimed |")
    say("|---|---|---|---|---|---|---|---|---|")
    for g, name in ((False, "Regular"), (True, "Grand")):
        a = agg[g]
        n = a["n"]
        say(f"| {name} | {n:,} | {a['present'] / n:.2f} | {a['pledgers'] / n:.2f} ({a['pledgers'] / a['present']:.0%}) | "
            f"{a['live'] / n:.2f} | {a['follower'] / n:.2f} | {a['straggler'] / n:.2f} | {a['leader'] / n:.3f} | {a['unclaimed'] / n:.2f} |")
    allh = sum(agg[g]["n"] for g in agg)
    grand_share = agg[True]["n"] / allh
    assert abs(grand_share - 0.2) < 0.01
    tiers = {}
    for _, _, t in res:
        for k, v in t.items():
            tiers[k] = tiers.get(k, 0) + v
    for g, name in ((False, "Regular"), (True, "Grand")):
        tot = sum(v for (gg, _), v in tiers.items() if gg == g)
        say(f"- {name} Leader tiers awarded: " + ", ".join(f"{t} {v / tot:.1%}" for (gg, t), v in sorted(tiers.items()) if gg == g))
    say("\n## 3. Herd rewards per session (one reward per herd at most)")
    say("| Style | Sessions | Mean | p10 | p50 | p90 | 95% CI of mean | Seed-to-seed sd (Regular) |")
    say("|---|---|---|---|---|---|---|---|")
    import statistics as st
    means = {}
    for name in STYLES:
        xs = sorted(len(b) for b in bags[name])
        m, sd = st.mean(xs), st.pstdev(xs)
        means[name] = m
        say(f"| {name} | {len(xs):,} | {m:.2f} | {xs[len(xs) // 10]} | {xs[len(xs) // 2]} | {xs[9 * len(xs) // 10]} | "
            f"±{1.96 * sd / math.sqrt(len(xs)):.3f} | {st.pstdev(per_seed):.3f} |" if name == "Regular" else
            f"| {name} | {len(xs):,} | {m:.2f} | {xs[len(xs) // 10]} | {xs[len(xs) // 2]} | {xs[9 * len(xs) // 10]} | "
            f"±{1.96 * sd / math.sqrt(len(xs)):.3f} | |")
    srcs = {}
    for name in STYLES:
        for b in bags[name]:
            for t, s in b:
                srcs[(s, t)] = srcs.get((s, t), 0) + 1
    tot = sum(srcs.values())
    say("- Sources: " + ", ".join(f"{s}/{t} {v / tot:.1%}" for (s, t), v in sorted(srcs.items())))
    # 4. sensitivity
    say("\n## 4. Sensitivity (8 seeds x 150 h each): herd rewards per Regular session and pledge share")
    say("| Scenario | Players present | Pledge share Regular / Grand | Leader unclaimed Regular / Grand | Rewards per Regular session |")
    say("|---|---|---|---|---|")
    for label, beh in (("base", {}), ("quiet servers (0.08 arrivals/min)", {"arrivals_per_min": .08}),
                       ("full servers (0.4 arrivals/min)", {"arrivals_per_min": .4}),
                       ("cautious players (tau 0.7, unaware 30%)", {"tau": .7, "unaware": .3}),
                       ("eager players (tau 0.2, unaware 5%)", {"tau": .2, "unaware": .05}),
                       ("lazy callers (p_active 0.6)", {"p_active": .6})):
        r = run_many(list(range(201, 209)), 150, beh)
        b, a, _ = summarize(r)
        reg = st.mean(len(x) for x in b["Regular"])
        say(f"| {label} | {(a[False]['present'] + a[True]['present']) / (a[False]['n'] + a[True]['n']):.2f} | "
            f"{a[False]['pledgers'] / a[False]['present']:.0%} / {a[True]['pledgers'] / a[True]['present']:.0%} | "
            f"{1 - a[False]['leader'] / a[False]['n']:.0%} / {1 - a[True]['leader'] / a[True]['n']:.0%} | {reg:.2f} |")
    with open(os.path.join(HERE, "supply_bags.json"), "w") as f:
        json.dump({k: v for k, v in bags.items()}, f)
    # V3.2.2: same sessions, same order, with actual provenance (herd id, Grand flag, source; Leader herds keep the
    # pledgers at the draw, the low-population factor and the exact tier table used)
    prov = {st: [x for r in res for x in r[0]["_prov"][st]] for st in STYLES}
    herd_meta = {h: m for r in res for h, m in r[0]["_herds"].items()}
    for st in STYLES:
        assert [[t for t, *_ in sess] for sess in prov[st]] == [[t for t, _ in sess] for sess in bags[st]], "provenance mismatch"
    with open(os.path.join(HERE, "supply_bags_prov.json"), "w") as f:
        json.dump({"follower_table": CFG["follower_tiers"], "herds": herd_meta, "sessions": prov}, f)
    say("\nself-check passed (conservation, one reward per player per herd, <=1 Leader, Grand share 20%, low-pop cap)")
    path = os.path.join(HERE, "migration_output.txt")
    open(path, "w", encoding="utf8").write("\n".join(L) + "\n")
    assert os.path.getsize(path) > 1000
    print("\n".join(L))
