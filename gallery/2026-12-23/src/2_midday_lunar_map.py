"""Midday: a map of the near side — seas, craters, rays, graticule — as a plate from an old atlas."""
import math, random
from common import *
random.seed(2312)
SEA = mix(mix(B, K, 0.45), WH, 0.42); GREY = mix(K, WH, 0.55); OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6); DB = mix(B, K, 0.5)
c = C(Y)
CX, CY, RM = 200, 268, 188
# ground: fine engraved rays behind the disc, corner ornaments
for k in range(180):
    a = 2 * math.pi * k / 180
    c.line([(CX + (RM + 5) * math.cos(a), CY + (RM + 5) * math.sin(a)), (CX + (RM + (14 if k % 5 else 24)) * math.cos(a), CY + (RM + (14 if k % 5 else 24)) * math.sin(a))], BR, 0.5)
c.circ(CX, CY, RM + 4, K)
moon(c, CX, CY, RM, WH, SEA)
# highland texture: a few hundred small craters, thicker in the south
n = 0
while n < 900:
    lo, la = random.uniform(-85, 85), math.degrees(math.asin(random.uniform(-1, 1)))
    if la > 0 and random.random() < 0.55: continue
    x, y = moon_xy(lo, la, CX, CY, RM)
    if c.im.getpixel((int(x * S), int(y * S))) != WH: continue
    n += 1; r = random.choice([1.2, 1.5, 1.8, 2.2, 2.8, 3.6]) * math.cos(math.radians(lo)) ** 0.5
    c.ell(x, y, r * max(0.35, math.cos(math.radians(lo))), r, 0, None, mix(K, WH, 0.25), 0.5)
    c.line([(x - r * 0.5, y - r * 0.6), (x - r * 0.7, y), (x - r * 0.5, y + r * 0.6)], K, 0.8)
# wrinkle ridges and ghost craters inside the seas
for _ in range(160):
    lo, la = random.uniform(-70, 65), random.uniform(-30, 55)
    x, y = moon_xy(lo, la, CX, CY, RM)
    if c.im.getpixel((int(x * S), int(y * S))) != SEA: continue
    if random.random() < 0.55:
        a = random.uniform(0, 3.14); L = random.uniform(4, 11)
        c.line([(x + L * t * math.cos(a) + 1.2 * math.sin(t * 9), y + L * t * math.sin(a)) for t in [i / 6 for i in range(7)]], mix(SEA, K, 0.35), 0.45)
    else:
        r = random.uniform(0.8, 1.8); c.circ(x, y, r, WH, DB, 0.4)
# rays and named craters (drawn over the seas)
for (lo, la, L, nr) in RAYS:
    x0, y0 = moon_xy(lo, la, CX, CY, RM)
    for k in range(nr * 2):
        a = 2 * math.pi * k / (nr * 2) + lo; LL = math.radians(L) * RM * (0.35 + 0.65 * abs(math.sin(k * 2.7 + la)))
        pts = [(x0 + LL * t * math.cos(a), y0 + LL * t * math.sin(a)) for t in (0.08, 1)]
        if (pts[1][0] - CX) ** 2 + (pts[1][1] - CY) ** 2 < (RM * 0.97) ** 2: c.line(pts, WH, 0.9 if k % 2 else 0.5)
for (lo, la, rd, name) in CRATERS:
    pts = moon_circle(lo, la, rd, CX, CY, RM, n=22)
    c.poly(pts, SEA if name in ("Plato",) else WH, K, 0.6)
    x, y = moon_xy(lo, la, CX, CY, RM); rr = rd * RM / 57.3
    c.line(pts[5:12], K, 1.1)                                       # shadowed wall
    if rr > 4: c.circ(x, y, 0.9, K); c.circ(x + 0.8, y - 0.6, 0.5, GREY)
# graticule every 30 degrees
for lo in range(-60, 61, 30):
    c.line([moon_xy(lo, la, CX, CY, RM) for la in range(-90, 91, 5)], R, 0.4)
for la in range(-60, 61, 30):
    c.line([moon_xy(lo, la, CX, CY, RM) for lo in range(-90, 91, 5)], R, 0.4)
# labels: seas in serif capitals on the map; craters by leader line
def lab(lo, la, t, size=9.5, col=K, dy=0):
    x, y = moon_xy(lo, la, CX, CY, RM); c.text(x, y + dy, t, size, col, font="DejaVuSerif-Bold.ttf")
for (lo, la, t) in ((-17, 36, "MARE IMBRIUM"), (19, 27, "SERENITATIS"), (31, 9, "TRANQUILLITATIS"), (62, 17, "CRISIUM"),
                    (-58, 20, "OCEANUS"), (-56, 13, "PROCELLARUM"), (-16, -22, "NUBIUM"), (52, -5, "FECUNDITATIS"), (-41, -25, "HUMORUM"),
                    (36, -15, "NECTARIS"), (-2, 57, "MARE FRIGORIS")):
    lab(lo, la, t, 9.2, K)
def leader(name, tx, ty, anchor):
    lo, la = next((a, b) for a, b, _, n in CRATERS if n == name)
    x, y = moon_xy(lo, la, CX, CY, RM)
    c.line([(x, y), (tx, ty)], K, 0.5); c.circ(x, y, 1.1, R)
    c.text(tx + (2 if anchor == "lm" else -2), ty, name, 9.5, K, font="DejaVuSans-Bold.ttf", anchor=anchor)
leader("Tycho", 118, 470, "rm")
for (name, dx, dy) in (("Copernicus", 0, 9), ("Kepler", -4, 8), ("Aristarchus", 2, -7), ("Plato", 0, -8), ("Clavius", 0, 13), ("Ptolemaeus", 22, 0),
                       ("Langrenus", -4, 10), ("Theophilus", 20, 6), ("Gassendi", 0, -9), ("Posidonius", 10, -8), ("Archimedes", 4, 8)):
    lo, la = next((a, b) for a, b, _, n in CRATERS if n == name)
    x, y = moon_xy(lo, la, CX, CY, RM); c.text(x + dx, y + dy, name, 8.6, K, font="DejaVuSans-Bold.ttf")
x, y = moon_xy(23.5, 0.7, CX, CY, RM)                              # Tranquility Base
c.line([(x, y), (x, y - 9)], K, 0.7); c.poly([(x, y - 9), (x + 7, y - 7), (x, y - 5)], R, K, 0.3); c.text(x + 22, y - 1, "1969", 8.6, R, font="DejaVuSans-Bold.ttf")
# title, compass, phases, scale — and the hare the old stories see in the seas
c.text(200, 22, "THE COLD MOON", 21, K, font="DejaVuSerif-Bold.ttf", spacing=2.5)
c.text(200, 46, "full · 23 December 2026 · near perigee", 10.5, BR, font="DejaVuSerif.ttf")
c.text(26, 96, "N", 12, K, font="DejaVuSerif-Bold.ttf"); c.poly([(26, 104), (30, 124), (26, 119), (22, 124)], K); c.line([(26, 124), (26, 138)], K, 0.8)
c.poly([(0, 486), (400, 486), (400, 600), (0, 600)], WH, K, 0.9); c.line([(0, 490), (400, 490)], R, 0.6)
c.text(200, 503, "A LUNATION", 9.5, K, font="DejaVuSerif-Bold.ttf", spacing=2)
for i in range(9):
    px, py, pr = 30 + i * 42.5, 534, 16.5
    ph = i / 8                                                      # 0 new … 0.5 full … 1 new
    c.circ(px, py, pr, K)
    k = math.cos(2 * math.pi * ph)                                  # terminator
    pts = []
    for j in range(31):
        t = -math.pi / 2 + math.pi * j / 30; pts.append((px + (pr - 1) * math.cos(t) * (1 if ph <= 0.5 else -1), py + (pr - 1) * math.sin(t)))
    for j in range(31):
        t = math.pi / 2 - math.pi * j / 30; pts.append((px + (pr - 1) * math.cos(t) * k * (1 if ph <= 0.5 else -1), py + (pr - 1) * math.sin(t)))
    if 0 < ph < 1: c.poly(pts, WH if i != 4 else Y)
    if i == 4:
        for (lo, la, rd) in MARIA[:12]: c.poly(moon_circle(lo, la, rd, px, py, pr - 1, wob=0.1), SEA)
        c.circ(px, py, pr + 2.5, None, R, 0.8)
    c.text(px, 559, ("new", "", "first qr", "", "FULL", "", "last qr", "", "new")[i], 8.6, K if i != 4 else R, font="DejaVuSans-Bold.ttf")
c.line([(20, 584), (140, 584)], K, 1.0)
for k in range(5): c.line([(20 + k * 30, 580), (20 + k * 30, 588)], K, 0.8)
c.text(190, 584, "diam. 3474 km", 9, K, font="DejaVuSans.ttf")
hare(c, 356, 595, 24, K, None, -1, WH)
c.text(300, 584, "lepus in luna", 9, BR, font="DejaVuSerif.ttf")
c.save()
