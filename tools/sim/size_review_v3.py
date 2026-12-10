"""Size review v3: corrects the session and supply math of size_review_v2.py (which stays as the v2 record).

Fixes vs v2:
  * herds every 360 s on a global UTC-aligned clock (v2 used 300 s in its session math)
  * sessions start at random times; a herd counts as "seen" if the session overlaps its visible
    window (preview cards at t=-30 through Leader exit at t=178), not "every herd from minute 0"
  * personal Tracking encounters added to what a player sees and to supply
  * supply built from a session model (styles, sessions/day), Leader = 1 per herd per server
The size model itself is unchanged: log-normal, median 1.00x, sigma 0.20 for every species (v2 proposal).

Run:  python tools/sim/size_review_v3.py   (numpy + scipy)
"""
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(7)
SIGMA = 0.20
CYCLE = 360                 # s between herd starts (sighting-to-sighting is also 360 s)
VIS_START, VIS_END = -30, 178   # preview cards appear at -30, Leader leaves the trail at 178
PER_HERD = 11               # 10 Followers + 1 Leader
TRACK_REGEN = 12 * 60       # proposed v3: 1 charge per 12 min, max 1 banked, +1 free first track of the day
TRACK_BANK, TRACK_USE = 1, 0.8   # ASSUMPTION: players use 80% of available tracks
SERVER_POP = 6              # ASSUMPTION: average players per server


def p_ge(size, s=SIGMA):
    z = np.log(size) / s
    return norm.sf(z) if size > 1 else norm.cdf(z)


def herds_seen(length_s, n=200_000):
    """Number of herds whose visible window overlaps a session starting at a random time."""
    t0 = rng.uniform(0, CYCLE, n)
    first = np.floor((t0 - VIS_END) / CYCLE) + 1          # first herd start s with s+VIS_END > t0
    last = np.floor((t0 + length_s - VIS_START) / CYCLE)  # last herd start with s+VIS_START < t0+L
    return (last - first + 1).astype(int)


def tracks_in_session(length_s, first_of_day=True):
    return TRACK_USE * (TRACK_BANK + length_s / TRACK_REGEN + (1 if first_of_day else 0))


def what_players_see():
    print("## 1. What a player sees in one session (random start time, sigma .20)")
    print("| Session | Herds seen (mean) | Creatures seen | P(>=1 Huge+) | P(>=1 Colossal+) | P(>=1 >=2.0x) |")
    print("|---|---|---|---|---|---|")
    out = {}
    for mins in (15, 45):
        h = herds_seen(mins * 60)
        tr = tracks_in_session(mins * 60)
        n = h * PER_HERD + tr
        row = [h.mean(), n.mean()]
        for p in (.01, .001, p_ge(2.0)):
            row.append(np.mean(1 - (1 - p) ** n))
        out[mins] = row
        print(f"| {mins} min | {row[0]:.2f} | {row[1]:.1f} | {row[2]:.1%} | {row[3]:.1%} | {row[4]:.2%} |")
    # analytic check: expected overlaps = (L + window) / cycle
    for mins in (15, 45):
        expect = (mins * 60 + VIS_END - VIS_START) / CYCLE
        assert abs(out[mins][0] - expect) < 0.02, (out[mins][0], expect)
    print("  (v2 assumed 3 herds per 15 min and 9 per 45 min from a 5-min clock; corrected means above)")
    return out


def per_server():
    print("\n## 2. Per server (8 players): herd creatures seen by everyone")
    per_hour = 3600 / CYCLE * PER_HERD
    assert per_hour == 110
    for cls, p in (("Huge+", .01), ("Colossal+", .001), ("Titanic", 1e-4), (">=2.0x", p_ge(2.0)), (">=2.5x", p_ge(2.5))):
        print(f"  one {cls} every {1 / (p * per_hour):,.1f} h  (v2 said {1 / (p * 132):,.1f} h)")


STYLES = {"Casual": (0.50, 1, 20), "Regular": (0.35, 2, 30), "Dedicated": (0.15, 3, 60)}  # share, sessions, min each


def claims_per_dau():
    """Owned creatures per DAU per day by source. ASSUMPTION: style mix above."""
    f = l = t = 0.0
    for share, sessions, mins in STYLES.values():
        for i in range(sessions):
            # claimable herds: present >= 60 s inside the herd window; approx = (L + 208 - 2*60)/360
            claimable = max(0.0, (mins * 60 + (VIS_END - VIS_START) - 120) / CYCLE)
            f += share * claimable              # Follower or Straggler: everyone eligible gets one
            l += share * claimable / SERVER_POP  # one Leader per herd per server
            t += share * tracks_in_session(mins * 60, first_of_day=(i == 0))
    return f, l, t


def supply():
    f, l, t = claims_per_dau()
    tot = f + l + t
    print(f"\n## 3. Supply: {tot:.2f} owned creatures per DAU per day "
          f"(Followers {f:.2f}, Leaders {l:.2f}, Tracks {t:.2f})")
    grand = 2 / 10
    leg = (1 - grand) * .02 + grand * .12
    epi = (1 - grand) * .20 + grand * .88
    tier = {"Common": (f * .62 + t * .70) / tot, "Uncommon": (f * .30 + t * .25) / tot,
            "Rare": (f * .08 + t * .05 + l * (1 - leg - epi)) / tot,
            "Epic": l * epi / tot, "Legendary": l * leg / tot}
    assert abs(sum(tier.values()) - 1) < 1e-9
    print("  tier shares:", ", ".join(f"{k} 1 in {1 / v:,.1f}" for k, v in tier.items()))
    n_species = {"Common": 3, "Uncommon": 3, "Rare": 3, "Epic": 2, "Legendary": 1}
    print("| DAU | Per Common species/day | Titanic Common/month | Titanic Legendary/month | >=2.85x of one Rare species/year | >=2.0x Legendary/month |")
    print("|---|---|---|---|---|---|")
    for dau in (1_000, 10_000, 100_000, 1_000_000):
        c = dau * tot * tier["Common"] / 3
        lg = dau * tot * tier["Legendary"]
        r = dau * tot * tier["Rare"] / 3
        print(f"| {dau:,} | {c:,.0f} | {c * 1e-4 * 30:,.1f} | {lg * 1e-4 * 30:,.2f} | "
              f"{r * p_ge(2.85) * 365:,.3f} | {lg * p_ge(2.0) * 30:,.2f} |")
    return tot, tier


if __name__ == "__main__":
    what_players_see()
    per_server()
    tot, tier = supply()
    assert 5 < tot < 25
    assert abs(1 / p_ge(2.85) - 12_227_473) < 1e3   # owner's anchor unchanged
    print("\nself-check passed")
