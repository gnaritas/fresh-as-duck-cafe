#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Fresh as Duck Cafe (Yardley PA).
Warm cream field with a duck-egg teal radial glow under the wordmark, duck line mark
above, sunrise-gold subline, wave hairlines with a gold sun dot along the bottom.
Shop identity only — no builder tokens. Hard fit assertions."""
import os, math
from PIL import Image, ImageDraw, ImageFont
from build_pages import duck_points

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
CREAM = (247, 242, 231)
CREAM2 = (240, 230, 212)
INK = (31, 58, 49)
TEAL = (47, 125, 108)
TEAL2 = (37, 106, 91)
EGG = (169, 212, 197)
GOLD = (216, 138, 31)

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def SANS(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), CREAM)
dr = ImageDraw.Draw(img)

# vertical cream gradient
for y in range(H):
    t = y / max(1, H - 1)
    r = int(CREAM[0] + (CREAM2[0] - CREAM[0]) * t)
    g = int(CREAM[1] + (CREAM2[1] - CREAM[1]) * t)
    b = int(CREAM[2] + (CREAM2[2] - CREAM[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# duck-egg radial glow centered under the wordmark line
GX, GY, GR = W // 2, 430, 560
for y in range(H):
    dy = y - GY
    if abs(dy) > GR:
        continue
    rowfall = (1 - (dy / GR) ** 2) ** 1.4
    span = int(GR * 1.55 * rowfall)
    xa, xb = max(0, GX - span), min(W, GX + span)
    for x in range(xa, xb):
        dx = (x - GX) / span if span else 1
        f = rowfall * (1 - dx * dx) ** 1.6
        if f <= 0.01:
            continue
        base = img.getpixel((x, y))
        nr = int(max(0, base[0] + (EGG[0] - 255) * f * 0.30))
        ng = int(max(0, base[1] + (EGG[1] - 255) * f * 0.34))
        nb = int(max(0, base[2] + (EGG[2] - 255) * f * 0.32))
        img.putpixel((x, y), (nr, ng, nb))

# duck line mark above the wordmark — same geometry as the on-site SVG mark
# (shared points from build_pages.duck_points), Catmull-Rom flattened to a dense polyline.
def catmull_dense(pts, steps=14):
    p = [(float(x), float(y)) for x, y in pts]
    out = []
    for i in range(len(p) - 1):
        p0 = p[i - 1] if i > 0 else p[i]
        p1, p2 = p[i], p[i + 1]
        p3 = p[i + 2] if i + 2 < len(p) else p2
        for j in range(steps + 1):
            t = j / steps
            tt, ttt = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * tt + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * ttt)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * tt + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * ttt)
            out.append((x, y))
    return out

def duck(cx_unit, cy_off, s):
    """Draw the duck in the 48-unit grid mapped so unit (23.5, 21) lands at
    (cx_unit, cy_off); s = px per unit. cx_unit is card px of the mark's visual center."""
    col = TEAL
    def m(x, y):
        return (cx_unit + (x - 23.5) * s, cy_off + (y - 21.0) * s)
    # head circle
    hx, hy = m(33.5, 10)
    r = 5.4 * s
    dr.ellipse([(hx - r, hy - r), (hx + r, hy + r)], outline=col, width=max(3, int(2.2 * s)))
    # beak
    beak = [m(38.6, 8.2), m(46, 10.6), m(38.9, 13.2), m(38.6, 8.2)]
    dr.line(beak, fill=col, width=max(3, int(2.2 * s)), joint="curve")
    # one-stroke body
    body = [m(x, y) for x, y in catmull_dense(duck_points())]
    dr.line(body, fill=col, width=max(3, int(2.2 * s)), joint="curve")
    # wing hint + water ripple under the body (same motifs as the on-site mark)
    wing = [m(x, y) for x, y in catmull_dense([(11.8, 28.2), (18, 26.2), (26.4, 26.2), (32.6, 28.8)])]
    dr.line(wing, fill=(127, 180, 168), width=max(2, int(1.8 * s)), joint="curve")
    rp = [m(x, 37.6 - 1.9 * math.sin(2 * math.pi * (x - 1.5) / 11.0)) for x in [1.5 + i * 0.7 for i in range(64)]]
    dr.line(rp, fill=(127, 180, 168), width=max(2, int(1.5 * s)), joint="curve")

duck(W // 2, 190, 4.4)

# wordmark — hard fit
WORD = "Fresh as Duck Cafe"
size = 150
while size > 60:
    f = SERIF(size)
    bb = dr.textbbox((0, 0), WORD, font=f)
    tw = bb[2] - bb[0]
    if tw <= W - 160:
        break
    size -= 6
assert tw <= W - 160, f"wordmark {tw}px does not fit"
dr.text(((W - tw) // 2 - bb[0], 310), WORD, font=f, fill=INK)

# subline
SUB = "SCRATCH-MADE  ·  BREAKFAST & LUNCH  ·  YARDLEY, PA"
fs = SANS(34)
bb2 = dr.textbbox((0, 0), SUB, font=fs)
sw = bb2[2] - bb2[0]
assert sw <= W - 200, f"subline {sw}px does not fit"
dr.text(((W - sw) // 2 - bb2[0], 310 + (bb[3] - bb[1]) + 42), SUB, font=fs, fill=TEAL2)

# wave hairlines + gold sun dot along the bottom (echoes the on-site wave band).
# Period 200px sampled every 8px — no aliasing, two clean distinct strokes.
for base_y, wid, col in [(549, 3, TEAL), (561, 2, (127, 180, 168))]:
    pts = []
    x = 130.0
    while x <= W - 130.0:
        pts.append((x, base_y - 5.5 * math.sin(2 * math.pi * (x - 130.0) / 200.0)))
        x += 8.0
    dr.line(pts, fill=col, width=wid, joint="curve")
dr.ellipse([(W // 2 - 8, 505 - 8), (W // 2 + 8, 505 + 8)], fill=GOLD)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
