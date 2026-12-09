"""Morning: the whole year laid out as a wheel — 365 day-marks, months, daylight, moons — with only the last mark left."""
import math, random, datetime
from common import *
from PIL import Image, ImageDraw, ImageFont
rnd = random.Random(365)
OR = mix(Y, R, 0.5); INK = mix(B, K, 0.5); ICE = mix(B, WH, 0.6); DG = mix(G, K, 0.4); LG = mix(G, Y, 0.45); BR = mix(OR, K, 0.5); PK = mix(R, WH, 0.5); PALE = mix(Y, WH, 0.55)
c = C(WH)
CX, CY = 200, 266
def A(d): return -math.pi / 2 + 2 * math.pi * d / 365
def season(d):                                   # day of year (0-based) -> 0 winter, 1 spring, 2 summer, 3 autumn
    return 1 if 78 <= d < 171 else 2 if 171 <= d < 265 else 3 if 265 <= d < 354 else 0
SCOL = [B, G, OR, R]
def rtext(x, y, t, size, col, deg):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", int(size * S))
    im = Image.new("L", (int(size * S * len(t)), int(size * S * 1.6)), 0)
    ImageDraw.Draw(im).text((im.width / 2, im.height / 2), t, font=f, fill=255, anchor="mm")
    im = im.rotate(deg, expand=True, resample=Image.BICUBIC)
    c.im.paste(Image.new("RGB", im.size, col), (int(x * S - im.width / 2), int(y * S - im.height / 2)), im)
# ---- frame and ground pattern: a faint lattice of hours
c.poly([(5, 5), (395, 5), (395, 595), (5, 595)], None, K, 1.2); c.poly([(9, 9), (391, 9), (391, 591), (9, 591)], None, K, 0.5)
# ---- ring 1: 365 day marks, coloured by season, Sundays longer with a bead, month starts ruled through
c.circ(CX, CY, 188, WH, K, 0.9)
jan1 = datetime.date(2026, 1, 1)
for d in range(365):
    date = jan1 + datetime.timedelta(d); a0, a1 = A(d + 0.14), A(d + 0.86); col = SCOL[season(d)]
    sun = date.weekday() == 6
    c.poly(ring_seg(CX, CY, 168 if not sun else 164, 184, a0, a1, 2), col if d < 364 else WH, K if d == 364 else None, 0.5)
    if sun: c.circ(*polar(CX, CY, 160.5, A(d + 0.5)), 1.1, K)
c.circ(CX, CY, 157, None, K, 0.7)
# ---- ring 2: months
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
d0 = 0
for m in range(12):
    n = (datetime.date(2026 + (m == 11), (m + 1) % 12 + 1, 1) - datetime.date(2026, m + 1, 1)).days
    c.poly(ring_seg(CX, CY, 138, 156, A(d0 + 0.3), A(d0 + n - 0.3), 12), PALE if m % 2 else WH, K, 0.6)
    c.line([polar(CX, CY, 138, A(d0)), polar(CX, CY, 188, A(d0))], K, 0.8)
    am = A(d0 + n / 2); x, y = polar(CX, CY, 147, am)
    deg = -math.degrees(am) - 90
    if math.sin(am) > 0: deg += 180
    rtext(x, y, MONTHS[m], 10, K, deg)
    d0 += n
# ---- ring 3: daylight at 50 degrees north, one bar a day, on a ring of night
c.circ(CX, CY, 135, INK, K, 0.7)
for d in range(365):
    decl = math.radians(-23.44 * math.cos(2 * math.pi * (d + 10) / 365))
    hours = 24 / math.pi * math.acos(-math.tan(math.radians(50)) * math.tan(decl))
    L = 30 * (hours - 6) / 12
    c.poly(ring_seg(CX, CY, 102, 102 + L, A(d), A(d + 1.05), 1), Y if d % 7 else mix(Y, WH, 0.5))
for h in (8, 12, 16):
    r = 102 + 30 * (h - 6) / 12; c.circ(CX, CY, r, None, OR if h == 12 else INK, 0.5)
for _ in range(150):
    a = rnd.uniform(0, 6.283); c.circ(*polar(CX, CY, rnd.uniform(124, 134), a), rnd.choice([0.35, 0.5, 0.7]), WH)
c.circ(CX, CY, 101, WH, K, 0.7)
# ---- ring 4: every new and full moon of the year
for d in range(365):
    ph = lambda dd: (((jan1 + datetime.timedelta(dd) - datetime.date(2000, 1, 6)).days + 0.5 - 0.76) / 29.530588) % 1.0
    p0, p1 = ph(d), ph(d + 1)
    if p1 < p0: c.circ(*polar(CX, CY, 92, A(d + 0.5)), 4.0, K)                                   # new
    if p0 < 0.5 <= p1: c.circ(*polar(CX, CY, 92, A(d + 0.5)), 4.2, WH, K, 0.8); c.circ(*polar(CX, CY, 92, A(d + 0.5)), 1.5, PALE)   # full
for d in (78, 171, 265, 354):                                                                     # equinoxes and solstices
    x, y = polar(CX, CY, 92, A(d + 3.5))
    for i in range(8): c.line([(x, y), polar(x, y, 6.5, i * math.pi / 4)], OR, 0.8)
    c.circ(x, y, 3.2, Y, K, 0.5)
c.circ(CX, CY, 83, None, K, 0.6)
# ---- hub: one tree branching all the way round, dressed for whatever month it points at
def leafat(x, y, ang):
    d = ((ang + math.pi / 2) % (2 * math.pi)) / (2 * math.pi) * 365; s = season(int(d))
    if s == 0:
        c.circ(x, y, 1.5, ICE, B, 0.4)
        if rnd.random() < 0.4: [c.line([polar(x, y, -3, k * math.pi / 3), polar(x, y, 3, k * math.pi / 3)], B, 0.4) for k in range(3)]
    elif s == 1: c.ell(x, y, 2.6, 1.4, ang, LG if rnd.random() < 0.6 else G, DG, 0.3); (rnd.random() < 0.45) and c.circ(x + 1.5, y - 1, 1.5, PK, R, 0.3)
    elif s == 2: c.ell(x, y, 3.4, 1.9, ang + rnd.uniform(-0.6, 0.6), G if rnd.random() < 0.7 else DG, K, 0.3); (rnd.random() < 0.12) and c.circ(x, y, 1.7, R, K, 0.3)
    else: c.ell(x, y, 3.0, 1.7, ang + rnd.uniform(-0.8, 0.8), rnd.choice([R, OR, Y, BR]), BR, 0.3)
def branch(x, y, ang, L, w, depth):
    pts = [(x + L * t * math.cos(ang + 0.25 * math.sin(t * 2 + depth)), y + L * t * math.sin(ang + 0.25 * math.sin(t * 2 + depth))) for t in [i / 6 for i in range(7)]]
    c.taper(pts, w, w * 0.6, BR if depth > 1 else K)
    ex, ey = pts[-1]
    if depth == 0 or math.hypot(ex - CX, ey - CY) > 72:
        leafat(ex, ey, math.atan2(ey - CY, ex - CX)); return
    for da in ((-0.5, 0.45) if depth % 2 else (-0.38, 0.1, 0.55)):
        branch(ex, ey, ang + da + rnd.uniform(-0.12, 0.12), L * rnd.uniform(0.62, 0.8), w * 0.62, depth - 1)
        leafat(*pts[rnd.randint(3, 5)], math.atan2(ey - CY, ex - CX))
for i in range(9): branch(CX, CY, 2 * math.pi * i / 9 + 0.2, 25, 3.4, 4)
c.circ(CX, CY, 7.5, BR, K, 0.7); c.circ(CX, CY, 4.5, None, K, 0.4); c.circ(CX, CY, 2, K)
# ---- today: a red hand to the one mark still empty
a = A(364.5); c.line([polar(CX, CY, 186, a), polar(CX, CY, 204, a - 0.02)], R, 1.6)
c.poly([polar(CX, CY, 186, a), polar(CX, CY, 195, a - 0.05), polar(CX, CY, 196, a + 0.015)], R)
# ---- head: the year in numerals, sun and moon either side
c.text(200, 44, "2026", 46, K, font="DejaVuSerif-Bold.ttf", spacing=5)
c.text(203, 47, "", 1, K)
for i in range(16): c.line([polar(46, 44, 15, i * math.pi / 8), polar(46, 44, 24 if i % 2 else 29, i * math.pi / 8)], OR, 1.3)
c.circ(46, 44, 13, Y, K, 0.8); c.circ(354, 44, 15, INK, K, 0.8); c.circ(360, 40, 13, WH)
for dx, dy in ((-22, -18), (16, 22), (-14, 20), (24, -20)): c.circ(354 + dx, 44 + dy, 0.9, INK)
# ---- foot: the same year as a wall of 53 weeks, last brick still white
X0, Y0, CELL = 31, 494, 6.4
for d in range(365):
    wk, wd = (d + 3) // 7, (d + 3) % 7
    x, y = X0 + wk * CELL, Y0 + wd * CELL
    c.poly([(x + 0.6, y + 0.6), (x + CELL - 0.4, y + 0.6), (x + CELL - 0.4, y + CELL - 0.4), (x + 0.6, y + CELL - 0.4)], WH if d == 364 else SCOL[season(d)] if wd < 5 else mix(SCOL[season(d)], K, 0.45), R if d == 364 else None, 0.7)
c.text(200, 552, "365 DAYS  ·  53 WEEKS  ·  ONE LEFT", 9.5, K, font="DejaVuSerif-Bold.ttf", spacing=1.6)
c.hourglass(200, 574, 20, K, WH, R)
# ---- corners: small emblems of the quarter they sit beside
def flake(x, y, r):
    for k in range(6):
        a = k * math.pi / 3; c.line([(x, y), polar(x, y, r, a)], B, 0.7)
        for s in (-1, 1): c.line([polar(x, y, r * 0.6, a), polar(*polar(x, y, r * 0.6, a), r * 0.35, a + s * 0.9)], B, 0.5)
def sprig(x, y, r, col, fl=None):
    c.line([(x, y + r), (x, y - r)], DG, 0.7)
    for k in range(4):
        yy = y + r - k * r * 0.5
        for s in (-1, 1): c.ell(x + s * r * 0.4, yy - 2, r * 0.42, r * 0.2, s * 0.6, col, DG, 0.3)
    if fl: c.circ(x, y - r - 2, r * 0.35, fl, K, 0.4)
for x, y, r in ((24, 96, 8), (52, 118, 5), (22, 140, 5), (84, 88, 5), (376, 96, 8), (348, 118, 5), (378, 140, 5), (316, 88, 5)): flake(x, y, r)
for x, y, r in ((378, 400, 9), (352, 432, 8), (380, 452, 7), (324, 456, 7), (366, 474, 5)): sprig(x, y, r, LG, rnd.choice([PK, Y, R]))
for x, y, r in ((22, 400, 9), (48, 432, 8), (20, 452, 7), (76, 456, 7), (34, 474, 5)): sprig(x, y, r, rnd.choice([OR, R]), None)
c.save()
