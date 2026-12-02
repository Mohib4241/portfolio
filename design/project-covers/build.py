#!/usr/bin/env python3
"""Generates the Work-section cover images (1200x675) as SVG, then exports WebP
into public/images/projects/. Requires rsvg-convert and cwebp (brew install librsvg webp).

Run from the repo root:  python3 design/project-covers/build.py
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = Path(__file__).resolve().parent / "svg"
OUT = ROOT / "public" / "images" / "projects"
SRC.mkdir(exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

ACC = "#c2a4ff"   # site accent
PUR = "#aa42ff"
PINK = "#f2c0ff"
WARM = "#ffb86b"
UP = "#7cf5c0"
DOWN = "#ff7aa8"
FONT = "Helvetica, Arial, sans-serif"


def frame(label, body, tag):
    """Shared background, corner brackets and caption."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675">
<defs>
  <radialGradient id="glow" cx="68%" cy="42%" r="70%">
    <stop offset="0" stop-color="#3a1b66" stop-opacity="0.95"/>
    <stop offset="0.55" stop-color="#1a0f2e" stop-opacity="0.9"/>
    <stop offset="1" stop-color="#0b080c"/>
  </radialGradient>
  <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#2a1f3f"/><stop offset="1" stop-color="#17101f"/>
  </linearGradient>
  <linearGradient id="accent" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{ACC}"/><stop offset="1" stop-color="{PUR}"/>
  </linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
  <pattern id="dots" width="30" height="30" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1.3" fill="#ffffff" fill-opacity="0.07"/>
  </pattern>
</defs>
<rect width="1200" height="675" fill="url(#glow)"/>
<rect width="1200" height="675" fill="url(#dots)"/>
{body}
<g stroke="#ffffff" stroke-opacity="0.55" stroke-width="3" fill="none" stroke-linecap="square">
  <path d="M34 70V34H70"/><path d="M1130 34H1166V70"/><path d="M34 605V641H70"/><path d="M1130 641H1166V605"/>
</g>
<g font-family="{FONT}">
  <text x="86" y="631" fill="#ffffff" fill-opacity="0.85" font-size="22" font-weight="600" letter-spacing="5">{label}</text>
  <text x="1114" y="631" fill="{ACC}" font-size="18" letter-spacing="4" text-anchor="end">{tag}</text>
</g>
</svg>"""


def rr(x, y, w, h, r=14, fill="url(#panel)", stroke=ACC, sw=2, so=0.5, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-opacity="{so}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, c="#ffffff", o=0.5, w=2, dash=""):
    d = f'stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-opacity="{o}" stroke-width="{w}" stroke-linecap="round" {d}/>'


# ---------------------------------------------------------------- SnapTap
def snaptap():
    icons = {
        "bolt": f'<path d="M14 -22 L-10 4 H2 L-4 24 L18 -6 H6 Z" fill="{WARM}"/>',
        "drop": f'<path d="M0 -24 C14 -4 18 4 18 10 A18 18 0 0 1 -18 10 C-18 4 -14 -4 0 -24Z" fill="#6ecbff"/>',
        "snow": '<g stroke="#bfe9ff" stroke-width="4" stroke-linecap="round"><path d="M0 -22V22M-19 -11L19 11M-19 11L19 -11"/></g>',
        "leaf": f'<path d="M-18 16 C-18 -10 0 -22 20 -20 C20 2 8 20 -18 16Z" fill="{UP}"/><path d="M-16 16 L8 -8" stroke="#0b080c" stroke-width="3"/>',
        "wrench": f'<g fill="none" stroke="{PINK}" stroke-width="6" stroke-linecap="round"><path d="M-14 16L6 -4"/><circle cx="12" cy="-10" r="10"/></g>',
        "cam": f'<rect x="-20" y="-12" width="30" height="22" rx="5" fill="{ACC}"/><path d="M12 -4L22 -10V12L12 6Z" fill="{ACC}"/>',
    }
    pos = [(150, 190, "bolt"), (310, 130, "drop"), (130, 345, "snow"), (320, 320, "leaf"), (170, 495, "wrench"), (330, 505, "cam")]
    out = []
    for x, y, k in pos:
        out.append(line(x, y, 760, 340, ACC, 0.28, 2, "6 8"))
    for x, y, k in pos:
        out.append(f'<g transform="translate({x} {y})"><circle r="46" fill="url(#panel)" stroke="{ACC}" stroke-opacity="0.55" stroke-width="2"/>{icons[k]}</g>')
    phone = f"""
<g transform="translate(760 340)">
  <rect x="-130" y="-250" width="260" height="500" rx="38" fill="#0b080c" stroke="{ACC}" stroke-opacity="0.8" stroke-width="3"/>
  <rect x="-116" y="-236" width="232" height="472" rx="28" fill="url(#panel)"/>
  <rect x="-34" y="-228" width="68" height="14" rx="7" fill="#0b080c"/>
  <rect x="-96" y="-190" width="192" height="40" rx="20" fill="#ffffff" fill-opacity="0.08"/>
  <circle cx="-72" cy="-170" r="8" fill="none" stroke="{ACC}" stroke-width="3"/>
  <rect x="-54" y="-175" width="90" height="10" rx="5" fill="#ffffff" fill-opacity="0.25"/>
  {"".join(f'''
  <g transform="translate(0 {-120 + i*88})">
    <rect x="-96" y="0" width="192" height="76" rx="16" fill="#ffffff" fill-opacity="0.07" stroke="{ACC}" stroke-opacity="0.25"/>
    <circle cx="-62" cy="38" r="20" fill="url(#accent)"/>
    <rect x="-30" y="20" width="96" height="11" rx="5" fill="#ffffff" fill-opacity="0.55"/>
    <rect x="-30" y="42" width="64" height="9" rx="4.5" fill="#ffffff" fill-opacity="0.25"/>
    <path d="M70 52 l5 -11 5 11 -12 -7 h14z" fill="{WARM}"/>
  </g>''' for i in range(3))}
  <rect x="-96" y="206" width="192" height="30" rx="15" fill="url(#accent)"/>
</g>"""
    glow = f'<ellipse cx="760" cy="340" rx="230" ry="260" fill="{PUR}" opacity="0.35" filter="url(#blur)"/>'
    return frame("SNAPTAP.AE", glow + "".join(out) + phone, "HOME MAINTENANCE")


# ---------------------------------------------------------------- Rebar
def rebar():
    g = []
    # blueprint grid
    for x in range(60, 1160, 60):
        g.append(line(x, 70, x, 600, "#7aa2ff", 0.08, 1))
    for y in range(70, 600, 60):
        g.append(line(60, y, 1140, y, "#7aa2ff", 0.08, 1))
    # drawing sheet
    g.append(rr(120, 110, 960, 420, 10, fill="#0f1730", stroke="#7aa2ff", sw=2, so=0.45, extra='fill-opacity="0.75"'))
    # rebar cage elevation: stirrups + longitudinal bars
    x0, x1 = 210, 990
    for i in range(14):
        x = x0 + i * 60
        g.append(f'<rect x="{x}" y="200" width="22" height="240" rx="6" fill="none" stroke="{ACC}" stroke-width="5" stroke-opacity="0.95"/>')
    for y in (212, 260, 320, 380, 428):
        g.append(f'<rect x="{x0-10}" y="{y-6}" width="{x1-x0+52}" height="12" rx="6" fill="url(#accent)"/>')
        g.append(line(x0, y - 3, x1 + 30, y - 3, "#ffffff", 0.35, 2))
    # detection boxes
    boxes = [(195, 185, 150, 270, "REBAR"), (555, 185, 150, 270, "REBAR"), (855, 185, 150, 270, "REBAR")]
    for x, y, w, h, t in boxes:
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{UP}" fill-opacity="0.07" stroke="{UP}" stroke-width="3" stroke-dasharray="14 8"/>')
        g.append(f'<rect x="{x}" y="{y-30}" width="86" height="26" rx="6" fill="{UP}"/>')
        g.append(f'<text x="{x+43}" y="{y-11}" font-family="{FONT}" font-size="15" font-weight="700" fill="#0b080c" text-anchor="middle" letter-spacing="2">{t}</text>')
    # scan line
    g.append('<rect x="470" y="130" width="6" height="380" fill="url(#accent)" opacity="0.9"/>')
    g.append(f'<rect x="420" y="130" width="56" height="380" fill="{PUR}" opacity="0.14"/>')
    # dimension line
    g.append(line(210, 490, 990, 490, "#7aa2ff", 0.7, 2))
    g.append(line(210, 480, 210, 500, "#7aa2ff", 0.7, 2))
    g.append(line(990, 480, 990, 500, "#7aa2ff", 0.7, 2))
    # AI chip
    g.append(f'<g transform="translate(1010 150)"><rect width="84" height="44" rx="22" fill="url(#accent)"/><text x="42" y="30" font-family="{FONT}" font-size="22" font-weight="800" fill="#0b080c" text-anchor="middle" letter-spacing="3">AI</text></g>')
    return frame("REBAR AI", "".join(g), "DRAWING READER")


# ---------------------------------------------------------------- Robot catalogue
def robot():
    g = []
    cx = 520
    g.append(f'<ellipse cx="{cx}" cy="330" rx="210" ry="270" fill="{PUR}" opacity="0.25" filter="url(#blur)"/>')
    # exploded parts, centered at cx
    # top dome / sensor
    g.append(f'<path d="M{cx-70} 170 A70 70 0 0 1 {cx+70} 170Z" fill="url(#panel)" stroke="{ACC}" stroke-width="3"/>')
    g.append(f'<circle cx="{cx}" cy="140" r="12" fill="{WARM}"/>')
    # cover
    g.append(rr(cx - 170, 190, 340, 70, 30, stroke=PINK, so=0.9, sw=3))
    g.append(line(cx - 120, 225, cx + 120, 225, PINK, 0.5, 4))
    # battery
    g.append(rr(cx - 140, 300, 280, 78, 14, stroke=UP, so=0.9, sw=3))
    for i in range(5):
        g.append(f'<rect x="{cx-120+i*50}" y="316" width="38" height="46" rx="6" fill="{UP}" fill-opacity="{0.9 - i*0.14:.2f}"/>')
    # chassis + wheels
    g.append(rr(cx - 190, 418, 380, 56, 28, stroke=ACC, so=0.95, sw=3))
    for sx in (-1, 1):
        g.append(f'<circle cx="{cx+sx*150}" cy="496" r="38" fill="#0b080c" stroke="{ACC}" stroke-width="5"/><circle cx="{cx+sx*150}" cy="496" r="12" fill="{ACC}"/>')
    # brush roller
    g.append(rr(cx - 100, 540, 200, 34, 17, stroke=WARM, so=0.95, sw=3))
    for i in range(9):
        g.append(line(cx - 84 + i * 21, 546, cx - 84 + i * 21, 568, WARM, 0.8, 4))
    # leaders
    ys = [140, 225, 339, 446, 557]
    for i, y in enumerate(ys):
        g.append(line(cx + 200, y, 760, y, "#ffffff", 0.35, 2, "5 7"))
        g.append(f'<circle cx="760" cy="{y}" r="8" fill="{ACC}"/>')
        g.append(f'<g transform="translate(790 {y-18})"><rect width="220" height="36" rx="18" fill="#ffffff" fill-opacity="0.07" stroke="{ACC}" stroke-opacity="0.45"/><text x="26" y="25" font-family="{FONT}" font-size="18" font-weight="700" fill="{ACC}">0{i+1}</text><rect x="62" y="14" width="{110 - (i%3)*18}" height="9" rx="4.5" fill="#ffffff" fill-opacity="0.4"/></g>')
    return frame("ROBOT CATALOGUE", "".join(g), "3D TEARDOWN")


# ---------------------------------------------------------------- 3D training
def training():
    g = []
    cx, cy = 470, 300
    g.append(f'<ellipse cx="{cx}" cy="{cy+20}" rx="270" ry="210" fill="{PUR}" opacity="0.3" filter="url(#blur)"/>')
    # base plate (isometric-ish)
    g.append(f'<path d="M{cx-250} {cy+150} L{cx} {cy+60} L{cx+250} {cy+150} L{cx} {cy+240}Z" fill="url(#panel)" stroke="{ACC}" stroke-opacity="0.6" stroke-width="2"/>')
    # motor body: rect + end ellipses
    g.append(f'<rect x="{cx-170}" y="{cy-90}" width="290" height="190" fill="url(#panel)" stroke="{ACC}" stroke-opacity="0.8" stroke-width="3"/>')
    for i in range(1, 9):
        g.append(line(cx - 170 + i * 32, cy - 90, cx - 170 + i * 32, cy + 100, ACC, 0.35, 3))
    g.append(f'<ellipse cx="{cx-170}" cy="{cy+5}" rx="40" ry="95" fill="#1d1428" stroke="{ACC}" stroke-opacity="0.8" stroke-width="3"/>')
    g.append(f'<ellipse cx="{cx+120}" cy="{cy+5}" rx="40" ry="95" fill="url(#panel)" stroke="{ACC}" stroke-opacity="0.9" stroke-width="3"/>')
    g.append(f'<ellipse cx="{cx+120}" cy="{cy+5}" rx="16" ry="38" fill="#0b080c" stroke="{PINK}" stroke-width="3"/>')
    g.append(f'<rect x="{cx+150}" y="{cy-6}" width="90" height="22" rx="4" fill="{PINK}" fill-opacity="0.85"/>')
    # terminal box
    g.append(rr(cx - 60, cy - 130, 90, 50, 8, stroke=WARM, so=0.95, sw=3))
    g.append(f'<circle cx="{cx-30}" cy="{cy-105}" r="6" fill="{WARM}"/><circle cx="{cx}" cy="{cy-105}" r="6" fill="{WARM}"/>')
    # voice waves
    for i, r in enumerate((26, 46, 66)):
        g.append(f'<path d="M{cx+270} {cy-150-r} A{r+30} {r+30} 0 0 1 {cx+270} {cy-150+r}" fill="none" stroke="{UP}" stroke-width="5" stroke-linecap="round" stroke-opacity="{0.95 - i*0.28:.2f}"/>')
    g.append(f'<circle cx="{cx+252}" cy="{cy-150}" r="12" fill="{UP}"/>')
    # four steps
    steps = ["EXPLORE", "OPERATE", "PRACTISE", "CHECK"]
    for i, s in enumerate(steps):
        x = 810
        y = 170 + i * 100
        on = i == 1
        g.append(f'<g transform="translate({x} {y})"><rect width="300" height="78" rx="20" fill="{"url(#accent)" if on else "url(#panel)"}" stroke="{ACC}" stroke-opacity="0.6" stroke-width="2"/>'
                 f'<circle cx="44" cy="39" r="20" fill="{"#0b080c" if on else "#ffffff"}" fill-opacity="{1 if on else 0.1}"/>'
                 f'<text x="44" y="46" font-family="{FONT}" font-size="20" font-weight="800" fill="{ACC if on else "#ffffff"}" text-anchor="middle">{i+1}</text>'
                 f'<text x="84" y="46" font-family="{FONT}" font-size="22" font-weight="700" letter-spacing="3" fill="{"#0b080c" if on else "#ffffff"}">{s}</text></g>')
    return frame("3D TRAINING PLATFORM", "".join(g), "SOFT &amp; HARD SERVICES")


# ---------------------------------------------------------------- ZentraX
def zentrax():
    g = []
    g.append(rr(110, 120, 700, 440, 18, stroke=ACC, so=0.45))
    for i in range(5):
        y = 170 + i * 80
        g.append(line(140, y, 780, y, "#ffffff", 0.07, 1))
    import math
    candles = [(0.55, 0.3, 1), (0.5, 0.35, 0), (0.58, 0.28, 1), (0.52, 0.4, 0), (0.62, 0.3, 1), (0.66, 0.34, 1), (0.6, 0.38, 0), (0.7, 0.3, 1),
               (0.74, 0.33, 1), (0.68, 0.42, 0), (0.78, 0.36, 1), (0.82, 0.3, 1), (0.76, 0.4, 0), (0.88, 0.32, 1)]
    pts = []
    for i, (m, h, up) in enumerate(candles):
        x = 160 + i * 45
        mid = 520 - m * 330
        body = h * 80 + 24
        c = UP if up else DOWN
        g.append(line(x + 11, mid - body / 2 - 26, x + 11, mid + body / 2 + 26, c, 0.9, 3))
        g.append(f'<rect x="{x}" y="{mid-body/2:.0f}" width="22" height="{body:.0f}" rx="4" fill="{c}"/>')
        pts.append(f"{x+11},{mid:.0f}")
    g.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{ACC}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" opacity="0.95"/>')
    # coin
    g.append(f'<ellipse cx="960" cy="200" rx="110" ry="110" fill="{PUR}" opacity="0.35" filter="url(#blur)"/>')
    g.append(f'<circle cx="960" cy="200" r="78" fill="url(#panel)" stroke="{WARM}" stroke-width="6"/>')
    g.append(f'<path d="M960 150 L1003 175 V225 L960 250 L917 225 V175Z" fill="none" stroke="{WARM}" stroke-width="7" stroke-linejoin="round"/>')
    g.append(f'<circle cx="960" cy="200" r="12" fill="{WARM}"/>')
    # order book
    g.append(rr(850, 330, 240, 230, 16, stroke=ACC, so=0.45))
    for i in range(7):
        w = 60 + ((i * 37) % 110)
        c = DOWN if i < 3 else UP
        g.append(f'<rect x="{1074-w}" y="{350+i*29}" width="{w}" height="18" rx="4" fill="{c}" fill-opacity="0.8"/>')
        g.append(f'<rect x="868" y="{355+i*29}" width="{50 + (i*13)%30}" height="8" rx="4" fill="#ffffff" fill-opacity="0.3"/>')
    return frame("ZENTRAX EXCHANGE", "".join(g), "CRYPTO EXCHANGE")


# ---------------------------------------------------------------- Playto Pay
def playto():
    g = []
    cx, cy, r = 470, 330, 215
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r+40}" fill="{PUR}" opacity="0.3" filter="url(#blur)"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#panel)" stroke="{ACC}" stroke-opacity="0.7" stroke-width="3"/>')
    for k in (0.35, 0.7):
        g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*k:.0f}" ry="{r}" fill="none" stroke="{ACC}" stroke-opacity="0.3" stroke-width="2"/>')
    for dy in (-130, -65, 0, 65, 130):
        import math
        w = math.sqrt(max(r * r - dy * dy, 0))
        g.append(f'<ellipse cx="{cx}" cy="{cy+dy}" rx="{w:.0f}" ry="{w*0.08:.0f}" fill="none" stroke="{ACC}" stroke-opacity="0.28" stroke-width="2"/>')
    # arcs
    a = (330, 300)
    b = (640, 250)
    c = (570, 440)
    g.append(f'<path d="M{a[0]} {a[1]} Q{(a[0]+b[0])//2} 110 {b[0]} {b[1]}" fill="none" stroke="{UP}" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round"/>')
    g.append(f'<path d="M{a[0]} {a[1]} Q{a[0]+40} 470 {c[0]} {c[1]}" fill="none" stroke="{WARM}" stroke-width="5" stroke-dasharray="3 12" stroke-linecap="round"/>')
    for p, col in ((a, ACC), (b, UP), (c, WARM)):
        g.append(f'<circle cx="{p[0]}" cy="{p[1]}" r="20" fill="{col}" opacity="0.3"/><circle cx="{p[0]}" cy="{p[1]}" r="10" fill="{col}"/>')
    # currency chips
    for x, y, s in ((255, 170, "$"), (700, 150, "€"), (700, 470, "£")):
        g.append(f'<g transform="translate({x} {y})"><circle r="38" fill="url(#panel)" stroke="{ACC}" stroke-opacity="0.7" stroke-width="2"/><text y="14" font-family="{FONT}" font-size="40" font-weight="700" fill="{PINK}" text-anchor="middle">{s}</text></g>')
    # ledger
    g.append(rr(850, 150, 250, 380, 18, stroke=ACC, so=0.5))
    g.append(f'<rect x="870" y="172" width="120" height="14" rx="7" fill="{ACC}" fill-opacity="0.8"/>')
    for i in range(8):
        y = 214 + i * 38
        credit = i % 3 != 1
        g.append(f'<rect x="870" y="{y}" width="{70+(i*23)%50}" height="10" rx="5" fill="#ffffff" fill-opacity="0.3"/>')
        g.append(f'<rect x="{1040-(40+(i*17)%40)}" y="{y-2}" width="{40+(i*17)%40}" height="14" rx="7" fill="{UP if credit else DOWN}" fill-opacity="0.85"/>')
        g.append(line(870, y + 24, 1080, y + 24, "#ffffff", 0.08, 1))
    return frame("PLAYTO PAY", "".join(g), "CROSS-BORDER PAYOUTS")


# ---------------------------------------------------------------- E-commerce backend
def ecommerce():
    g = []
    g.append(f'<ellipse cx="700" cy="330" rx="330" ry="240" fill="{PUR}" opacity="0.28" filter="url(#blur)"/>')
    # cart
    g.append(f'<g transform="translate(150 340)" fill="none" stroke="{PINK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M-70 -70 H-40 L-5 50 H70 L95 -30 H-30"/><circle cx="5" cy="85" r="12" fill="{PINK}"/><circle cx="62" cy="85" r="12" fill="{PINK}"/></g>')
    # request dots flowing + rate limiter gate
    for i in range(5):
        g.append(f'<circle cx="{270+i*28}" cy="340" r="7" fill="{ACC}" fill-opacity="{0.25+i*0.18:.2f}"/>')
    g.append(rr(430, 230, 26, 220, 13, fill=WARM, stroke=WARM, so=1))
    g.append(line(456, 340, 520, 340, ACC, 0.9, 4))
    g.append(f'<path d="M520 328 L540 340 L520 352Z" fill="{ACC}"/>')
    # server stack
    for i in range(3):
        y = 200 + i * 90
        g.append(rr(560, y, 260, 74, 14, stroke=ACC, so=0.7))
        g.append(f'<circle cx="590" cy="{y+37}" r="8" fill="{UP}"/><circle cx="616" cy="{y+37}" r="8" fill="{WARM}"/>')
        g.append(f'<rect x="650" y="{y+26}" width="140" height="10" rx="5" fill="#ffffff" fill-opacity="0.3"/><rect x="650" y="{y+44}" width="90" height="8" rx="4" fill="#ffffff" fill-opacity="0.18"/>')
    # database cylinder
    dx, dy = 990, 410
    g.append(f'<path d="M{dx-80} {dy-70} V{dy+60} A80 28 0 0 0 {dx+80} {dy+60} V{dy-70}" fill="url(#panel)" stroke="{ACC}" stroke-opacity="0.85" stroke-width="3"/>')
    g.append(f'<ellipse cx="{dx}" cy="{dy-70}" rx="80" ry="28" fill="#2a1f3f" stroke="{ACC}" stroke-width="3"/>')
    g.append(f'<path d="M{dx-80} {dy-12} A80 28 0 0 0 {dx+80} {dy-12}" fill="none" stroke="{ACC}" stroke-opacity="0.5" stroke-width="3"/>')
    # cache chip with bolt
    g.append(rr(920, 190, 140, 100, 18, stroke=WARM, so=0.9, sw=3))
    g.append(f'<path d="M1002 208 L962 255 H988 L976 280 L1018 232 H992 Z" fill="{WARM}"/>')
    g.append(line(820, 237, 920, 240, ACC, 0.5, 3, "6 7"))
    g.append(line(820, 327, 930, 400, ACC, 0.5, 3, "6 7"))
    return frame("E-COMMERCE BACKEND", "".join(g), "HIGH CONCURRENCY")


COVERS = {
    "snaptap": snaptap,
    "rebar-ai": rebar,
    "robot-catalogue": robot,
    "training-platform": training,
    "zentrax": zentrax,
    "playto-pay": playto,
    "ecommerce-backend": ecommerce,
}

for name, fn in COVERS.items():
    svg = SRC / f"{name}.svg"
    svg.write_text(fn(), encoding="utf-8")
    png = SRC / f"{name}.png"
    subprocess.run(["rsvg-convert", "-w", "1200", str(svg), "-o", str(png)], check=True)
    subprocess.run(["cwebp", "-q", "88", "-quiet", str(png), "-o", str(OUT / f"{name}.webp")], check=True)
    png.unlink()
    print("built", name)
