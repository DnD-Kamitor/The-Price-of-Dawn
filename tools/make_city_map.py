#!/usr/bin/env python3
"""Build the player-facing Varenhold city map (SVG + PNG).

Writes print/varenhold-map.svg and, via Inkscape, images/varenhold-district-map.png.
Spoiler-free: only places the party can know about.
"""
import math
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W, H = 1600, 1100
CX, CY = 600, 560
INK, AMBER, PAPER = "#3b2a1a", "#b8741f", "#ead9b8"

random.seed(7)


def wall_radius(deg):
    # Irregular city wall; pushed west toward the river.
    r = 415 + 18 * math.sin(math.radians(deg * 3)) + 10 * math.cos(math.radians(deg * 7))
    if 150 < deg < 210:
        r += 25
    return r


def polar(deg, r):
    return CX + r * math.cos(math.radians(deg)), CY + r * math.sin(math.radians(deg))


wall_pts = [polar(d, wall_radius(d)) for d in range(0, 360, 6)]
wall_path = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in wall_pts) + " Z"

# District sectors (degrees, SVG y-down, 0 = east)
DISTRICTS = [
    ("Ashring Quarter", -25, 60, "#e3c99a"),
    ("Ashfen Gate", 60, 125, "#d9cfa8"),
    ("The Lowmark", 125, 185, "#cfd3b4"),
    ("Spire Quarter", 185, 240, "#d6cbbf"),
    ("Outer Ring", 240, 290, "#e2d2b0"),
    ("Dawnhalls", 290, 335, "#e6cfa6"),
]
INNER = 160  # Ashring core radius


def sector_path(a0, a1):
    pts = [polar(a0, INNER)]
    d = a0
    while d <= a1:
        pts.append(polar(d, wall_radius(d % 360)))
        d += 3
    pts.append(polar(a1, wall_radius(a1 % 360)))
    pts.append(polar(a1, INNER))
    return "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts) + " Z"


# (label, x, y, kind, district-note) kind: place | done | job
PLACES = [
    ("Archive of the Ashring", 690, 470, "place"),
    ("Watcher's Hall (tavern)", 530, 700, "place"),
    ("Aldric's Forge", 735, 590, "done"),
    ("East Gate & Road", 1030, 515, "place"),
    ("Regiment's Cairn, Bastion Wall", 1018, 605, "job5"),
    ("Great Dawnhall", 860, 350, "job1"),
    ("Dawnborn Residence", 880, 420, "place"),
    ("Lantern Workshop", 750, 400, "place"),
    ("Chancellor's Hall", 610, 225, "place"),
    ("Auris Cathedral", 690, 275, "place"),
    ("Compact Office", 520, 270, "place"),
    ("Observatory Annex", 300, 250, "job4"),
    ("Civic Repository (Archive)", 385, 320, "place"),
    ("Theoretical Division", 320, 385, "place"),
    ("Scholar's Rest", 430, 395, "place"),
    ("Lowmark Dawnhall", 330, 560, "place"),
    ("Healing House", 265, 690, "job2"),
    ("Grain Measure", 360, 770, "place"),
    ("River Bridge", 175, 800, "place"),
    ("The Crossroads", 445, 640, "job3"),
    ("Restorer Compound", 525, 880, "place"),
    ("Wayfarer's Rest", 690, 880, "place"),
    ("Ashfen Gate", 600, 990, "place"),
]

JOBS = {
    "job1": ("1", "Cormac Drell", "LABOUR"),
    "job2": ("2", "Lira Anwick", "LIME"),
    "job3": ("3", "Nin Fletch", "TIMBER"),
    "job4": ("4", "Tomas Areth", "GLASS + BRASS"),
    "job5": ("5", "Davin Shore", "STONE"),
}

out = []
a = out.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
  f'font-family="\'EB Garamond 12\', \'EB Garamond\', \'DejaVu Serif\', serif">')
a("<title>Varenhold - City Map</title>")
a("""<defs>
<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3"/>
<feDisplacementMap in="SourceGraphic" scale="4"/></filter>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="9" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.33  0 0 0 0 0.18  0 0 0 0.10 0"/>
<feComposite in2="SourceGraphic" operator="in"/></filter>
<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/>
<stop offset="100%" stop-color="#3b2a1a" stop-opacity="0.35"/></radialGradient>
<pattern id="marsh" width="40" height="22" patternUnits="userSpaceOnUse">
<path d="M4,18 q4,-10 8,0 M18,16 q3,-8 6,0 M30,19 q4,-9 8,0" fill="none" stroke="#5d6b3a" stroke-width="1.4"/></pattern>
</defs>""")
a(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
a(f'<rect width="{W}" height="{H}" fill="{PAPER}" filter="url(#paper)"/>')

# Mountains (north)
for i in range(22):
    x = 40 + i * 52 + random.randint(-8, 8)
    h = random.randint(45, 80)
    a(f'<path d="M{x-34},{118} L{x},{118-h} L{x+34},{118}" fill="#d8c7a3" stroke="{INK}" stroke-width="2" filter="url(#rough)"/>')
    a(f'<path d="M{x},{118-h} L{x+10},{118-h+22}" stroke="{INK}" stroke-width="1.2"/>')
a(f'<text x="590" y="30" text-anchor="middle" font-size="20" letter-spacing="6" fill="{INK}">THE GRAYMERE MOUNTAINS</text>')

# Marsh (south)
a(f'<rect x="40" y="1020" width="1100" height="70" fill="url(#marsh)"/>')
a(f'<text x="880" y="1088" text-anchor="middle" font-size="20" letter-spacing="6" fill="{INK}">THE ASHFEN MARSHES</text>')

# River (west)
a(f'<path d="M95,60 C150,240 70,420 140,600 S120,900 220,1090" fill="none" stroke="#7c8f8f" stroke-width="26" stroke-linecap="round" opacity="0.75"/>')
a(f'<path d="M95,60 C150,240 70,420 140,600 S120,900 220,1090" fill="none" stroke="{INK}" stroke-width="1.2" stroke-dasharray="6 10" opacity="0.6"/>')
a(f'<text transform="translate(78,470) rotate(-80)" font-size="17" font-style="italic" fill="{INK}">the river</text>')

# Districts
for name, a0, a1, col in DISTRICTS:
    a(f'<path d="{sector_path(a0, a1)}" fill="{col}" stroke="{INK}" stroke-width="1" stroke-dasharray="5 6" filter="url(#rough)"/>')
a(f'<circle cx="{CX}" cy="{CY}" r="{INNER}" fill="#e8c88f" stroke="{INK}" stroke-width="1" stroke-dasharray="5 6"/>')

# Wall
a(f'<path d="{wall_path}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" filter="url(#rough)"/>')
for d in range(0, 360, 24):
    x, y = polar(d, wall_radius(d))
    a(f'<rect x="{x-7:.0f}" y="{y-7:.0f}" width="14" height="14" fill="{PAPER}" stroke="{INK}" stroke-width="2.5"/>')

# Roads
roads = [
    f"M{CX},{CY} L1030,515 L1150,500",          # East road
    f"M{CX},{CY} L600,990 L600,1095",            # South to Ashfen Gate
    f"M{CX},{CY} L445,640 L265,690 L175,800",    # Lowmark & bridge
    f"M{CX},{CY} L430,395 L300,250",             # Spire
    f"M{CX},{CY} L610,225",                      # Outer Ring
    f"M{CX},{CY} L860,350",                      # Dawnhalls
]
for r in roads:
    a(f'<path d="{r}" fill="none" stroke="#8a6a44" stroke-width="5" stroke-linecap="round" opacity="0.55"/>')

# District labels
LABEL_POS = {"Ashring Quarter": (810, 770), "Ashfen Gate": (600, 830), "The Lowmark": (285, 640),
             "Spire Quarter": (305, 455), "Outer Ring": (560, 190), "Dawnhalls": (765, 262)}
for name, a0, a1, _ in DISTRICTS:
    x, y = LABEL_POS[name]
    a(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-size="24" font-variant="small-caps" '
      f'letter-spacing="2" fill="{INK}" opacity="0.55">{name}</text>')

# Ashring plaza
a(f'<circle cx="{CX}" cy="{CY}" r="58" fill="#f3e4c4" stroke="{INK}" stroke-width="2.5"/>')
for i in range(10):
    x, y = polar(i * 36 - 90, 46)
    a(f'<rect x="{x-5:.0f}" y="{y-5:.0f}" width="10" height="10" fill="#7a6a58" stroke="{INK}"/>')
x, y = polar(-72, 30)
a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{AMBER}" opacity="0.8"/>')
a(f'<rect x="{CX-12}" y="{CY-12}" width="24" height="24" fill="{AMBER}" stroke="{INK}" stroke-width="2" transform="rotate(22.5 {CX} {CY})"/>')
a(f'<text x="{CX}" y="{CY+84}" text-anchor="middle" font-size="19" font-weight="bold" fill="{INK}">THE ASHRING</text>')
a(f'<text x="{CX}" y="{CY+104}" text-anchor="middle" font-size="13" font-style="italic" fill="{INK}">the dais · Orya\'s board</text>')

# Places
for label, x, y, kind in PLACES:
    if kind.startswith("job"):
        n = JOBS[kind][0]
        a(f'<circle cx="{x}" cy="{y}" r="17" fill="{AMBER}" stroke="{INK}" stroke-width="2.5"/>')
        a(f'<text x="{x}" y="{y+7}" text-anchor="middle" font-size="20" font-weight="bold" fill="#fff8e8">{n}</text>')
        if x > 950:
            for i, part in enumerate(label.split(", ")):
                a(f'<text x="{x-26}" y="{y-2+i*19}" text-anchor="end" font-size="16" font-weight="bold" fill="{INK}">{part}</text>')
        else:
            a(f'<text x="{x}" y="{y+38}" text-anchor="middle" font-size="16" font-weight="bold" fill="{INK}">{label}</text>')
    elif kind == "done":
        a(f'<circle cx="{x}" cy="{y}" r="11" fill="#6f7d4a" stroke="{INK}" stroke-width="2"/>')
        a(f'<path d="M{x-5},{y} l4,4 l7,-8" fill="none" stroke="#fff8e8" stroke-width="2.5"/>')
        a(f'<text x="{x}" y="{y+28}" text-anchor="middle" font-size="15" fill="{INK}">{label}</text>')
    else:
        a(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{INK}" transform="rotate(45 {x} {y})"/>')
        a(f'<text x="{x}" y="{y+24}" text-anchor="middle" font-size="14" fill="{INK}">{label}</text>')

# Off-map arrows
a(f'<text x="1140" y="485" font-size="15" font-style="italic" fill="{INK}" text-anchor="end">east road to the plains</text>')
a(f'<path d="M1145,500 l10,0 m-6,-5 l6,5 l-6,5" stroke="{INK}" stroke-width="2" fill="none"/>')
a(f'<rect x="608" y="1024" width="300" height="22" fill="{PAPER}" opacity="0.9"/>')
a(f'<text x="614" y="1040" font-size="15" font-style="italic" fill="{INK}">marsh paths to Greenhollow (half a day)</text>')

# Compass
a(f'<g transform="translate(1080,180)"><circle r="42" fill="none" stroke="{INK}" stroke-width="1.5"/>'
  f'<path d="M0,-52 L9,0 L0,52 L-9,0 Z" fill="{INK}"/><path d="M-52,0 L0,-7 L52,0 L0,7 Z" fill="{INK}" opacity="0.5"/>'
  f'<text y="-58" text-anchor="middle" font-size="18" font-weight="bold" fill="{INK}">N</text></g>')

# Legend panel
LX = 1180
a(f'<rect x="{LX-20}" y="40" width="400" height="1020" fill="#f1e4c8" stroke="{INK}" stroke-width="2.5"/>')
a(f'<text x="{LX+180}" y="95" text-anchor="middle" font-size="38" font-variant="small-caps" letter-spacing="3" fill="{INK}">Varenhold</text>')
a(f'<text x="{LX+180}" y="122" text-anchor="middle" font-size="15" font-style="italic" fill="{INK}">city of the long twilight</text>')
a(f'<line x1="{LX}" y1="142" x2="{LX+360}" y2="142" stroke="{INK}"/>')
a(f'<text x="{LX}" y="180" font-size="21" font-weight="bold" fill="{INK}">Ashring Works</text>')
a(f'<text x="{LX}" y="203" font-size="14" font-style="italic" fill="{INK}">O. Doss, foreman · where to go next</text>')
y = 240
for key in ["job1", "job2", "job3", "job4", "job5"]:
    n, who, mat = JOBS[key]
    place = next(p[0] for p in PLACES if p[3] == key)
    a(f'<circle cx="{LX+16}" cy="{y-6}" r="15" fill="{AMBER}" stroke="{INK}" stroke-width="2"/>')
    a(f'<text x="{LX+16}" y="{y+1}" text-anchor="middle" font-size="17" font-weight="bold" fill="#fff8e8">{n}</text>')
    a(f'<text x="{LX+42}" y="{y-8}" font-size="17" font-weight="bold" fill="{INK}">{who}</text>')
    a(f'<text x="{LX+42}" y="{y+13}" font-size="14" fill="{INK}">{place} · {mat}</text>')
    a(f'<rect x="{LX+332}" y="{y-20}" width="20" height="20" fill="none" stroke="{INK}" stroke-width="2"/>')
    y += 58
a(f'<line x1="{LX}" y1="{y-10}" x2="{LX+360}" y2="{y-10}" stroke="{INK}" stroke-dasharray="4 5"/>')
y += 22
a(f'<text x="{LX}" y="{y}" font-size="18" font-weight="bold" fill="{INK}">Cubes in the box</text>')
y += 30
for who in ["Sera Voss", "Aldric Stone", "Ysel Maren", "Orya Doss"]:
    a(f'<circle cx="{LX+12}" cy="{y-5}" r="9" fill="#6f7d4a" stroke="{INK}" stroke-width="1.5"/>')
    a(f'<path d="M{LX+8},{y-5} l3,3 l6,-7" fill="none" stroke="#fff8e8" stroke-width="2"/>')
    a(f'<text x="{LX+32}" y="{y}" font-size="15" fill="{INK}">{who}</text>')
    y += 26
for who in ["Cormac Drell", "Lira Anwick", "Nin Fletch", "Tomas Areth"]:
    a(f'<rect x="{LX+3}" y="{y-14}" width="18" height="18" fill="none" stroke="{INK}" stroke-width="2"/>')
    a(f'<text x="{LX+32}" y="{y}" font-size="15" fill="{INK}">{who}</text>')
    y += 26
y += 14
a(f'<line x1="{LX}" y1="{y-10}" x2="{LX+360}" y2="{y-10}" stroke="{INK}" stroke-dasharray="4 5"/>')
y += 22
a(f'<text x="{LX}" y="{y}" font-size="18" font-weight="bold" fill="{INK}">The castle</text>')
y += 28
for sec, need in [("Foundations", "stone"), ("Curtain Wall", "labour + lime"), ("Gatehouse", "timber + iron"), ("Watchtower", "glass + brass")]:
    a(f'<rect x="{LX+3}" y="{y-14}" width="18" height="18" fill="none" stroke="{INK}" stroke-width="2"/>')
    a(f'<text x="{LX+32}" y="{y}" font-size="15" fill="{INK}"><tspan font-weight="bold">{sec}</tspan> · {need}</text>')
    y += 26
y += 14
a(f'<text x="{LX}" y="{y}" font-size="18" font-weight="bold" fill="{INK}">Days left</text>')
for i in range(3):
    a(f'<rect x="{LX+110+i*30}" y="{y-16}" width="20" height="20" fill="none" stroke="{INK}" stroke-width="2"/>')
y += 40
a(f'<rect x="{LX+2}" y="{y-10}" width="9" height="9" fill="{INK}" transform="rotate(45 {LX+6} {y-6})"/>')
a(f'<text x="{LX+20}" y="{y}" font-size="15" fill="{INK}">place</text>')
a(f'<circle cx="{LX+100}" cy="{y-5}" r="9" fill="#6f7d4a" stroke="{INK}" stroke-width="1.5"/>')
a(f'<path d="M{LX+96},{y-5} l3,3 l6,-7" fill="none" stroke="#fff8e8" stroke-width="2"/>')
a(f'<text x="{LX+116}" y="{y}" font-size="15" fill="{INK}">done</text>')
a(f'<circle cx="{LX+190}" cy="{y-5}" r="11" fill="{AMBER}" stroke="{INK}" stroke-width="1.5"/>')
a(f'<text x="{LX+190}" y="{y}" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff8e8">1</text>')
a(f'<text x="{LX+208}" y="{y}" font-size="15" fill="{INK}">job for Orya</text>')
y += 44
a(f'<text x="{LX+180}" y="{min(y, 1030)}" text-anchor="middle" font-size="15" font-style="italic" fill="{INK}">"Three levels. Watch all three."</text>')

a(f'<rect width="{W}" height="{H}" fill="url(#vig)" pointer-events="none"/>')
a("</svg>")

svg_path = ROOT / "print" / "varenhold-map.svg"
svg_path.write_text("\n".join(out), encoding="utf-8")
png_path = ROOT / "images" / "varenhold-district-map.png"
subprocess.run(["inkscape", str(svg_path), "--export-type=png", f"--export-filename={png_path}",
                "--export-width=2400"], check=True, capture_output=True)
print(svg_path, png_path)
