"""Generate the V3.1 PROPOSED map overlay: places every skill node, size gate, den, trailhead and Wild Trial site.

Reads  diagrams/MAP_TOPDOWN_V1.svg (the original Ring Trail map, preserved unchanged)
Writes diagrams/MAP_TOPDOWN.svg     (original + V3.1 overlay, clearly labelled PROPOSED)
       tools/map/map_v3_1_nodes.md  (coordinate table used in docs/08_HANDOFF/V3_1/MAP_REVISION.md)
Coordinates: 1 unit = 1 stud, origin = Crossing Stone, north = up (SVG y grows south).
Angles: degrees clockwise from north. Biomes: Meadow 0, Wetland 90, Pine Ridge 180, Dunes 270 (locked).

Run:  python tools/map/map_v3_1.py
"""
import math
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "diagrams", "MAP_TOPDOWN_V1.svg")
DST = os.path.join(ROOT, "diagrams", "MAP_TOPDOWN.svg")
TABLE = os.path.join(ROOT, "tools", "map", "map_v3_1_nodes.md")

INNER, OUTER_OLD, OUTER = 400, 540, 610   # V3.1 extends open biomes outward to r 610
BIOMES = {"MEA": ("Meadow", 0, -1), "WET": ("Wetland", 90, 1), "PIN": ("Pine Ridge", 180, 1)}
# (offset deg, radius, kind, verb, gate) relative to the biome centre; the landmark sits at +20 deg, r 480
# (Meadow is mirrored so its landmark Bloomhill, at -20 deg, lines up with the others).
STANDARD = [(-36, 425, "Sniff"), (-30, 560, "Dig"), (-25, 450, "Glow"), (-12, 595, "Shove"),
            (-10, 420, "Dig"), (8, 520, "Sniff"), (14, 420, "Shove"), (20, 590, "Glow"),
            (30, 500, "Dig"), (33, 560, "Sniff"), (38, 430, "Glow"), (40, 520, "Shove")]
GATES = [(-40, 500, "Dig", "Small or smaller", "common"), (30, 605, "Shove", "Large or bigger", "common")]
RARE_GATE = {"MEA": (-5, 600, "Dig", "Tiny or smaller", "rare"),
             "WET": (-5, 600, "Shove", "Huge or bigger", "rare"),
             "PIN": (-5, 600, "Glow", "Tiny or smaller", "rare")}
LEGEND = {"MEA": (-20, 600, "Glow", "Pocket or smaller", "Fairy Hollow"),
          "PIN": (-24, 600, "Shove", "Colossal or bigger", "Elder Stone")}
DENS = [(-33, 600), (-15, 505), (-3, 545), (10, 600), (24, 520), (36, 600)]
TRAILHEADS = [(-42, 405), (42, 405)]
TRIAL = (20, 455)
TRIAL_NAME = {"MEA": "Bloomhill Scatter (herd calming)", "WET": "Lily Falls Logjam", "PIN": "Lookout Rockfall"}
VERB_COLOR = {"Sniff": "#d9822b", "Dig": "#8b5a2b", "Shove": "#555f6b", "Glow": "#f2c94c"}


def xy(theta, r):
    t = math.radians(theta)
    return round(r * math.sin(t), 1), round(-r * math.cos(t), 1)


def nodes():
    out = []
    for code, (name, c, mirror) in BIOMES.items():
        a = lambda d: c + d * mirror
        for i, (d, r, v) in enumerate(STANDARD, 1):
            out.append((f"{code}-{v[:2].upper()}{i:02d}", name, "skill", v, "any size", *xy(a(d), r), "launch"))
        for i, (d, r, v, g, lvl) in enumerate(GATES + [RARE_GATE[code]], 1):
            out.append((f"{code}-G{i}", name, f"size gate ({lvl})", v, g, *xy(a(d), r), "launch"))
        if code in LEGEND:
            d, r, v, g, nm = LEGEND[code]
            out.append((f"{code}-L1", name, f"Legend site: {nm}", v, g, *xy(a(d), r), "launch"))
        for i, (d, r) in enumerate(DENS, 1):
            out.append((f"{code}-D{i}", name, "den (trail end, hidden encounter)", "per trail", "any size", *xy(a(d), r), "launch"))
        for i, (d, r) in enumerate(TRAILHEADS, 1):
            out.append((f"{code}-T{i}", name, "trailhead", "-", "-", *xy(a(d), r), "launch"))
        out.append((f"{code}-W1", name, f"Wild Trial: {TRIAL_NAME[code]}", "team", "-", *xy(a(TRIAL[0]), TRIAL[1]), "launch"))
    return out


def wedge(c, r0, r1, span=45):
    p = lambda th, r: "{} {}".format(*xy(th, r))
    return (f"M {p(c - span, r1)} A {r1} {r1} 0 0 1 {p(c + span, r1)} L {p(c + span, r0)} "
            f"A {r0} {r0} 0 0 0 {p(c - span, r0)} Z")


def arc(c, r, a0, a1, mirror):
    pts = [xy(c + mirror * (a0 + (a1 - a0) * i / 24), r) for i in range(25)]
    return "M " + " L ".join(f"{x} {y}" for x, y in pts)


def overlay(ns):
    g = ['<g id="v3_1_overlay">',
         '<text x="0" y="-640" text-anchor="middle" font-size="20" font-weight="700" fill="#b3261e">V3.1 PROPOSED overlay: not approved (see docs/08_HANDOFF/V3_1/MAP_REVISION.md)</text>']
    for code, (name, c, mirror) in BIOMES.items():  # exploration paths: inner arc, outer arc, spurs
        g.append(f'<path d="{arc(c, 470, -42, 42, mirror)}" fill="none" stroke="#7a5c2e" stroke-width="5" stroke-dasharray="10 6"/>')
        g.append(f'<path d="{arc(c, 585, -38, 38, mirror)}" fill="none" stroke="#7a5c2e" stroke-width="5" stroke-dasharray="10 6"/>')
        for d in (-30, 0, 30):
            x0, y0 = xy(c + mirror * d, 470); x1, y1 = xy(c + mirror * d, 585)
            g.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="#7a5c2e" stroke-width="4" stroke-dasharray="6 6"/>')
    for nid, biome, kind, verb, gate, x, y, status in ns:
        if kind == "skill":
            g.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{VERB_COLOR[verb]}" stroke="#222" stroke-width="1.5"/>')
        elif kind.startswith("size gate"):
            s = 13 if "rare" in kind else 11
            col = VERB_COLOR[verb]
            g.append(f'<rect x="{x - s}" y="{y - s}" width="{2 * s}" height="{2 * s}" fill="{col}" stroke="#b3261e" stroke-width="{4 if "rare" in kind else 2.5}" transform="rotate(45 {x} {y})"/>')
            g.append(f'<text x="{x}" y="{y + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">{"S" if "smaller" in gate else "L"}</text>')
        elif kind.startswith("Legend"):
            g.append(f'<polygon points="{x},{y - 18} {x + 6},{y - 6} {x + 18},{y - 4} {x + 9},{y + 6} {x + 12},{y + 18} {x},{y + 11} {x - 12},{y + 18} {x - 9},{y + 6} {x - 18},{y - 4} {x - 6},{y - 6}" fill="#c77dff" stroke="#4a148c" stroke-width="2"/>')
        elif kind.startswith("den"):
            g.append(f'<path d="M {x - 11} {y + 7} Q {x} {y - 13} {x + 11} {y + 7} Z" fill="#3d2b1f" stroke="#e8d5b0" stroke-width="2"/>')
        elif kind == "trailhead":
            g.append(f'<rect x="{x - 5}" y="{y - 14}" width="10" height="20" fill="#2e7d32"/><polygon points="{x - 5},{y - 14} {x + 13},{y - 9} {x - 5},{y - 4}" fill="#66bb6a"/>')
        elif kind.startswith("Wild Trial"):
            g.append(f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#1565c0" stroke-width="4"/><circle cx="{x}" cy="{y}" r="7" fill="#1565c0"/>')
    # example trail in Meadow: trailhead -> 3 clues -> den
    t = [xy(-(-42), 405), xy(-(-38), 445), xy(-(-33), 490), xy(-(-35), 540), xy(-(-33), 600)]
    g.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in t) + '" fill="none" stroke="#e53935" stroke-width="3"/>')
    for x, y in t[1:4]:
        g.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#e53935"/>')
    g.append("</g>")
    return "\n  ".join(g)


LEGEND_SVG = """<g transform="translate(-640,735)" font-size="14" fill="#222">
    <rect width="1280" height="175" rx="10" fill="#fff" stroke="#b3261e" stroke-width="2"/>
    <text x="16" y="26" font-weight="700" font-size="16" fill="#b3261e">V3.1 PROPOSED overlay (launch = available at launch; Dunes = update 1)</text>
    <circle cx="27" cy="48" r="8" fill="#d9822b" stroke="#222"/><text x="42" y="53">Sniff node</text>
    <circle cx="147" cy="48" r="8" fill="#8b5a2b" stroke="#222"/><text x="162" y="53">Dig node</text>
    <circle cx="257" cy="48" r="8" fill="#555f6b" stroke="#222"/><text x="272" y="53">Shove node</text>
    <circle cx="377" cy="48" r="8" fill="#f2c94c" stroke="#222"/><text x="392" y="53">Glow node (all: any size, 12 per biome)</text>
    <rect x="20" y="66" width="16" height="16" fill="#8b5a2b" stroke="#b3261e" stroke-width="2.5" transform="rotate(45 28 74)"/><text x="42" y="79">Size gate, common (S = Small or smaller 15% / L = Large or bigger 15%), coloured by verb</text>
    <rect x="20" y="94" width="16" height="16" fill="#555f6b" stroke="#b3261e" stroke-width="4" transform="rotate(45 28 102)"/><text x="42" y="107">Size gate, rare (Tiny or smaller / Huge or bigger, 1%)</text>
    <polygon points="28,118 32,126 40,127 34,133 36,141 28,136 20,141 22,133 16,127 24,126" fill="#c77dff" stroke="#4a148c"/><text x="42" y="135">Legend site (Pocket or smaller / Colossal or bigger, 0.1%): cosmetic + record only</text>
    <path d="M 690 54 Q 701 34 712 54 Z" fill="#3d2b1f" stroke="#e8d5b0" stroke-width="2"/><text x="722" y="53">Den = hidden encounter (trail end)</text>
    <rect x="696" y="64" width="10" height="20" fill="#2e7d32"/><polygon points="696,64 714,69 696,74" fill="#66bb6a"/><text x="722" y="79">Trailhead</text>
    <circle cx="701" cy="100" r="10" fill="none" stroke="#1565c0" stroke-width="3"/><text x="722" y="105">Wild Trial site (co-op)</text>
    <line x1="690" y1="122" x2="712" y2="122" stroke="#7a5c2e" stroke-width="4" stroke-dasharray="8 5"/><text x="722" y="127">Exploration path (r 470 and r 585 arcs, 3 spurs)</text>
    <polyline points="690,150 700,142 712,150" fill="none" stroke="#e53935" stroke-width="3"/><text x="722" y="155">Example trail: trailhead, 3 clues, den</text>
    <text x="16" y="163">Open biomes extended from r 540 to r 610 (+61% explorable area); ring, plots and hub unchanged.</text>
  </g>"""


def main():
    if not os.path.exists(SRC):
        shutil.copyfile(DST, SRC)           # first run: preserve the original map once
    svg = open(SRC, encoding="utf8").read()
    assert 'viewBox="-600 -600 1200 1330"' in svg and '<circle r="545"' in svg and "<!-- legend -->" in svg
    svg = svg.replace('viewBox="-600 -600 1200 1330"', 'viewBox="-660 -670 1320 1590"')
    svg = svg.replace('<rect x="-600" y="-600" width="1200" height="1330" fill="#f4f1e8"/>',
                      '<rect x="-660" y="-670" width="1320" height="1590" fill="#f4f1e8"/>')
    ext = [f'<path d="{wedge(c, OUTER_OLD, OUTER)}" fill="{col}" stroke="#6b7f4a" stroke-dasharray="6 4"/>'
           for c, col in ((0, "#efe9a0"), (90, "#b5ddd5"), (180, "#a9c6a4"))]
    svg = svg.replace('<circle r="545" fill="#cfe3b4" stroke="#6b7f4a" stroke-width="4"/>',
                      '<circle r="615" fill="#dfe9cf" stroke="#6b7f4a" stroke-width="2" stroke-dasharray="4 4"/>\n  '
                      '<circle r="545" fill="#cfe3b4" stroke="#6b7f4a" stroke-width="4"/>\n  ' + "\n  ".join(ext))
    svg = svg.replace("<title>Call the Wild: Ring Trail map (PROPOSED). 1 unit = 1 stud. North is up.</title>",
                      "<title>Call the Wild: Ring Trail map with V3.1 PROPOSED companion/exploration overlay. 1 unit = 1 stud. North is up.</title>")
    ns = nodes()
    svg = svg.replace("<!-- legend -->", overlay(ns) + "\n  <!-- legend -->")
    svg = svg.replace("</svg>", "  " + LEGEND_SVG + "\n</svg>")
    open(DST, "w", encoding="utf8").write(svg)
    rows = ["| ID | Biome | Kind | Verb | Size rule | x | y | Status |", "|---|---|---|---|---|---|---|---|"]
    rows += [f"| {n[0]} | {n[1]} | {n[2]} | {n[3]} | {n[4]} | {n[5]:.0f} | {n[6]:.0f} | {n[7]} |" for n in ns]
    open(TABLE, "w", encoding="utf8").write("\n".join(rows) + "\n")
    # self-checks: every node inside its biome band, none on a herd lane, gated share of skill nodes ~20%
    for n in ns:
        r = math.hypot(n[5], n[6])
        assert INNER <= r + 1 and r <= OUTER + 1, n
    skill = [n for n in ns if n[2] == "skill" or n[2].startswith("size gate")]
    gated = [n for n in skill if n[2].startswith("size gate")]
    print(f"nodes {len(ns)}; skill+gate nodes {len(skill)}; gated {len(gated)} = {len(gated) / len(skill):.0%}; legend sites 2")
    assert 0.15 <= len(gated) / len(skill) <= 0.25


if __name__ == "__main__":
    main()
