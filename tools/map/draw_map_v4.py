"""Draws diagrams/MAP_TOPDOWN_V4.png: the V3 Ring Trail map (kept) plus the V4 combat/capture overlay (PROPOSED).
Coordinates in studs, origin = Crossing Stone; +y = north. Same radii as MAP_AND_WORLD_DESIGN.md.
Run: python tools/map/draw_map_v4.py
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
W, H, S = 2000, 1500, 1.0             # image px, px per stud
CX, CY = 720, 750
F = lambda n, b=False: ImageFont.truetype("arialbd.ttf" if b else "arial.ttf", n)
img = Image.new("RGB", (W, H), "#f4efe3")
d = ImageDraw.Draw(img)


def xy(r, deg):
    a = math.radians(90 - deg)        # deg: 0 = north, clockwise
    return CX + r * S * math.cos(a), CY - r * S * math.sin(a)


def circle(r, **k):
    d.ellipse([CX - r * S, CY - r * S, CX + r * S, CY + r * S], **k)


def wedge(r0, r1, a0, a1, fill):
    pts = [xy(r1, a) for a in range(a0, a1 + 1, 2)] + [xy(r0, a) for a in range(a1, a0 - 1, -2)]
    d.polygon(pts, fill=fill)


def dot(r, deg, col, label, shape="o", size=9):
    x, y = xy(r, deg)
    if shape == "o":
        d.ellipse([x - size, y - size, x + size, y + size], fill=col, outline="#222")
    elif shape == "s":
        d.rectangle([x - size, y - size, x + size, y + size], fill=col, outline="#222")
    elif shape == "t":
        d.polygon([(x, y - size - 3), (x - size, y + size), (x + size, y + size)], fill=col, outline="#222")
    elif shape == "*":
        pts = [(x + (size + 6) * (1 if i % 2 == 0 else .45) * math.cos(math.radians(i * 36 - 90)),
                y + (size + 6) * (1 if i % 2 == 0 else .45) * math.sin(math.radians(i * 36 - 90))) for i in range(10)]
        d.polygon(pts, fill=col, outline="#222")
    if label:
        d.text((x + size + 4, y - 8), label, fill="#222", font=F(15))


# outer Wild Reaches ring, biomes, Dunes
circle(700, fill="#d9d2c0")
wedge(380, 640, -45, 45, "#bfe3a0")      # Meadow N
wedge(380, 640, 45, 135, "#a8d8d0")      # Wetland E
wedge(380, 640, 135, 225, "#9fc99a")     # Pine Ridge S
wedge(380, 640, 225, 315, "#ead7a4")     # Dunes W (locked)
circle(370, fill="#e2ecd2")
circle(210, outline="#b5895a", width=int(14 * S))   # Ring Trail
circle(90, fill="#d9cdb4", outline="#8a7a60", width=3)
for deg in (0, 90, 180, 270):            # herd lanes / spokes
    d.line([xy(90, deg), xy(640, deg)], fill="#c9a77a", width=10)
for i in range(8):                       # sanctuary plots
    x, y = xy(320, 22.5 + 45 * i)
    d.rectangle([x - 34, y - 34, x + 34, y + 34], fill="#cfe7b8", outline="#6b4f2a", width=3)
    d.text((x - 10, y - 8), f"P{i + 1}", fill="#333", font=F(15, True))
d.text(xy(30, 200), "Crossroads\n(safe hub)", fill="#333", font=F(16, True))
for txt, r, a in (("MEADOW (open)", 600, 0), ("WETLAND (unlocks lvl 2)", 665, 62), ("PINE RIDGE (unlocks lvl 3)", 600, 180),
                  ("DUNES (locked, update 1)", 610, 270), ("WILD REACHES (later)", 680, 315)):
    x, y = xy(r, a)
    d.text((x - 80, y - 10), txt, fill="#333", font=F(17, True))

# temperament bands (drawn as arcs per biome)
for base in (0, 90, 180):
    for r, col in ((420, "#3f9a3a"), (500, "#d4a514"), (590, "#c0392b")):
        x0, y0, x1, y1 = CX - r * S, CY - r * S, CX + r * S, CY + r * S
        d.arc([x0, y0, x1, y1], start=-90 + base - 40, end=-90 + base + 40, fill=col, width=16)

marks = [  # r, deg, colour, label, shape
    (440, -32, "#ffffff", "Peaceful glade (Docile/Curious)", "o"), (505, 25, "#ffe08a", "Skittish meadow (bait, sneak)", "o"),
    (590, -25, "#f08070", "Territorial nests", "o"), (600, 30, "#8b1e1e", "Elite den", "t"),
    (520, 60, "#ffffff", "Reed flats (peaceful)", "o"), (600, 110, "#8b1e1e", "Ambush marsh", "t"),
    (520, 160, "#ffe08a", "Skittish pines", "o"), (600, 200, "#8b1e1e", "Aggressive ridge pack", "t"),
    (640, -5, "#6a1b9a", "World boss: Meadow Colossus arena", "*"), (650, 95, "#6a1b9a", "Guardian: Lily Falls", "*"),
    (650, 175, "#6a1b9a", "Guardian: Lookout Rock", "*"),
    (450, 12, "#2e86c1", "Crafting bench", "s"), (450, 102, "#2e86c1", "Crafting bench", "s"),
    (450, 192, "#2e86c1", "Crafting bench", "s"), (60, 45, "#2e86c1", "Relic Workshop", "s"),
    (480, -35, "#a0522d", "fibre", "s"), (560, 70, "#a0522d", "ore", "s"), (560, 150, "#a0522d", "sap", "s"),
    (480, 125, "#a0522d", "fibre", "s"), (560, 215, "#a0522d", "ore", "s"),
    (395, 0, "#ffffff", "Safe camp + respawn", "t"), (395, 90, "#ffffff", "Safe camp + respawn", "t"),
    (395, 180, "#ffffff", "Safe camp + respawn", "t"), (560, 40, "#ff9f1c", "Co-op site", "o"),
    (560, 140, "#ff9f1c", "Co-op site", "o"),
]
for r, a, col, lab, sh in marks:
    dot(r, a, col, lab, sh)
# migration: herds still loop the Ring Trail and now cross one biome edge each cycle
for deg in range(0, 360, 30):
    x, y = xy(210, deg)
    d.polygon([(x - 6, y - 6), (x + 6, y), (x - 6, y + 6)], fill="#5b3a1a")

# legend
lx, ly = 1560, 60
d.rectangle([lx - 20, ly - 20, W - 10, ly + 560], fill="#fffdf7", outline="#999")
d.text((lx, ly), "V4 overlay (PROPOSED)", fill="#111", font=F(20, True))
rows = [("#3f9a3a", "band", "Inner band: peaceful wildlife"), ("#d4a514", "band", "Middle: skittish / curious"),
        ("#c0392b", "band", "Outer: territorial / aggressive"), ("#8b1e1e", "t", "Elite / ambush encounter"),
        ("#6a1b9a", "*", "Boss arena (world / Guardian)"), ("#2e86c1", "s", "Crafting station"),
        ("#a0522d", "s", "Relic material node"), ("#ffffff", "t", "Safe camp + respawn point"),
        ("#ff9f1c", "o", "Co-op encounter site"), ("#5b3a1a", "arrow", "Migration herd (Ring Trail)"),
        ("#cfe7b8", "plot", "Sanctuary plot P1-P8 (kept)")]
for i, (col, kind, txt) in enumerate(rows):
    y = ly + 45 + i * 44
    if kind == "band":
        d.rectangle([lx, y, lx + 30, y + 12], fill=col)
    elif kind == "plot":
        d.rectangle([lx, y - 4, lx + 30, y + 20], fill=col, outline="#6b4f2a")
    elif kind == "arrow":
        d.polygon([(lx + 5, y - 2), (lx + 25, y + 6), (lx + 5, y + 14)], fill=col)
    else:
        d.ellipse([lx + 6, y - 2, lx + 24, y + 16], fill=col, outline="#222")
    d.text((lx + 42, y - 2), txt, fill="#222", font=F(15))
d.text((lx, ly + 545 - 40), "Danger rises with distance from\nthe hub; every biome has all three\nbands, so exploring stays one world.",
       fill="#444", font=F(13))
d.text((20, H - 36), "Call the Wild: top-down map V4 (PROPOSED overlay on the Ring Trail layout). North up. Radii in studs.",
       fill="#333", font=F(16))
out = os.path.join(ROOT, "diagrams", "MAP_TOPDOWN_V4.png")
img.save(out)
print(out)
