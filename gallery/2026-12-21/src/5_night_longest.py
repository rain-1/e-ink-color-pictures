"""Night: midnight on the longest night, looking south from 52 N — the winter stars where they really stand."""
import math, random
from common import *
rnd = random.Random(600)
ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.35); DEEP = mix(B, K, 0.72); OR = mix(Y, R, 0.5); F = "DejaVuSans-Bold.ttf"
LAT = math.radians(52.0); LST = 6.0; A0 = math.radians(40); SC = 300; CY = 262
c = C(vgrad([(0, K), (0.42, K), (0.78, mix(B, K, 0.5)), (1, mix(B, K, 0.5))]))
def sky(ra, dec):
    H = math.radians((LST - ra) * 15); d = math.radians(dec)
    alt = math.asin(math.sin(LAT) * math.sin(d) + math.cos(LAT) * math.cos(d) * math.cos(H))
    az = math.atan2(math.sin(H), math.cos(H) * math.sin(LAT) - math.tan(d) * math.cos(LAT))
    k = 2 / (1 + math.sin(A0) * math.sin(alt) + math.cos(A0) * math.cos(alt) * math.cos(az))
    return (200 + SC * k * math.cos(alt) * math.sin(az), CY - SC * k * (math.cos(A0) * math.sin(alt) - math.sin(A0) * math.cos(alt) * math.cos(az)))
# the Milky Way runs down the meridian tonight, between the Twins and the Hunter
for _ in range(11000):
    t = rnd.random(); ra = 5.2 + 2.1 * t + rnd.gauss(0, 0.28); dec = 46 - 78 * t + rnd.gauss(0, 3.5)
    x, y = sky(ra, dec)
    if y > 468 or abs(rnd.gauss(0, 1)) > 1.7: continue
    c.circ(x, y, rnd.choice([0.3, 0.3, 0.4, 0.55]), rnd.choice([DIM, DIM, B, B, ICE, WH]))
for _ in range(1000): c.circ(rnd.uniform(0, 400), rnd.uniform(0, 470), rnd.choice([0.3, 0.4, 0.4, 0.6]), rnd.choice([WH, ICE, B, DIM]))
# grid of altitude circles the old atlas way: faint dashes every 15 degrees of declination
for dec in (-30, -15, 0, 15, 30, 45, 60):
    pts = [sky(ra / 10, dec) for ra in range(20, 101, 1)]
    for i in range(0, len(pts) - 1, 3): c.line([pts[i], pts[i + 1]], DEEP if dec else DIM, 0.5)
ST = {  # name: (RA h, Dec deg, mag, colour)
 "bet": (5.92, 7.41, 0.5, mix(R, Y, 0.35)), "rig": (5.24, -8.2, 0.1, WH), "bel": (5.42, 6.35, 1.6, WH), "sai": (5.80, -9.67, 2.1, WH),
 "alk": (5.68, -1.94, 1.8, WH), "aln": (5.60, -1.20, 1.7, WH), "min": (5.53, -0.30, 2.2, WH), "mei": (5.59, 9.93, 3.4, WH),
 "ald": (4.60, 16.5, 0.9, mix(Y, R, 0.3)), "eln": (5.44, 28.6, 1.7, WH), "zta": (5.63, 21.1, 3.0, WH), "eps": (4.48, 19.2, 3.5, WH), "gam": (4.33, 15.6, 3.6, WH), "dlt": (4.38, 17.5, 3.8, WH),
 "cas": (7.58, 31.9, 1.6, WH), "pol": (7.76, 28.0, 1.2, mix(Y, WH, 0.4)), "alh": (6.63, 16.4, 1.9, WH), "meb": (6.73, 25.1, 3.0, WH), "mu": (6.38, 22.5, 2.9, WH), "eta": (6.25, 22.5, 3.3, WH),
 "was": (7.33, 22.0, 3.5, WH), "zge": (7.07, 20.6, 3.8, WH), "cap": (5.28, 46.0, 0.1, mix(Y, WH, 0.5)), "men": (5.99, 44.9, 1.9, WH), "tha": (6.00, 37.2, 2.6, WH), "iot": (4.95, 33.2, 2.7, WH), "epa": (5.03, 43.8, 3.0, WH),
 "sir": (6.75, -16.7, -1.5, WH), "mir": (6.38, -17.95, 2.0, WH), "wez": (7.14, -26.4, 1.8, WH), "adh": (6.98, -28.97, 1.5, WH), "alu": (7.40, -29.3, 2.4, WH),
 "pro": (7.65, 5.2, 0.4, WH), "gom": (7.45, 8.3, 2.9, WH), "arn": (5.55, -17.8, 2.6, WH), "nih": (5.47, -20.8, 2.8, WH), "cur": (5.13, -5.1, 2.8, WH),
 "alm": (3.41, 49.9, 1.8, WH), "alg": (3.14, 40.96, 2.1, WH), "ham": (2.12, 23.5, 2.0, mix(Y, WH, 0.4)), "men2": (3.04, 4.1, 2.5, mix(Y, R, 0.3)), "alp": (9.46, -8.66, 2.0, mix(Y, R, 0.3)), "reg": (10.14, 11.97, 1.4, WH)}
LINES = ["bet bel min aln alk sai rig min", "bet alk", "bet mei bel", "rig cur", "ald eps", "ald gam dlt eps", "ald zta", "eps eln",
         "cas meb mu eta", "pol was zge alh", "cas pol", "cap men tha eln iot cap", "cap epa", "mir sir wez adh", "wez alu", "pro gom", "arn nih"]
P = {k: sky(v[0], v[1]) for k, v in ST.items()}
HEX = ["cap", "ald", "rig", "sir", "pro", "pol", "cap"]                     # the winter hexagon, dotted
for a, b in zip(HEX, HEX[1:]):
    (x0, y0), (x1, y1) = P[a], P[b]; n = int(math.hypot(x1 - x0, y1 - y0) / 6)
    for i in range(2, n - 1): c.circ(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, 0.55, B)
for ln in LINES:
    ks = ln.split()
    for a, b in zip(ks, ks[1:]): c.line([P[a], P[b]], mix(B, WH, 0.3), 1.1)
for k, (ra, dec, m, col) in ST.items():
    x, y = P[k]; r = max(1.0, 3.4 - 0.72 * m) * 1.1
    if m < 1.3:
        L = r * 4.4
        c.line([(x - L, y), (x + L, y)], col, 0.45); c.line([(x, y - L), (x, y + L)], col, 0.45)
        for a in (0.785, 2.356): c.line([(x - L * 0.5 * math.cos(a), y - L * 0.5 * math.sin(a)), (x + L * 0.5 * math.cos(a), y + L * 0.5 * math.sin(a))], ICE, 0.35)
        c.circ(x, y, r + 1.5, DIM)
    c.circ(x, y, r, col)
px, py = sky(3.79, 24.1)                                                     # the Pleiades, and the nebula in the sword
for dx, dy in ((0, 0), (3, -2), (-3, 1.5), (1.5, 3), (5, 1.5), (-1.5, -3), (7.5, 3.5)): c.circ(px + dx, py + dy, 0.9, ICE)
ox, oy = sky(5.59, -5.4)
for _ in range(34): c.circ(rnd.gauss(ox, 2.2), rnd.gauss(oy, 2.8), 0.35, mix(R, WH, 0.45))
for name, ra, dec in (("ORION", 5.05, -1.5), ("TAURUS", 4.25, 11.5), ("GEMINI", 7.3, 16.5), ("AURIGA", 5.7, 39.5), ("CANIS MAJOR", 7.3, -21.5), ("PROCYON", 7.9, 1.5), ("SIRIUS", 6.35, -13.2), ("CAPELLA", 4.75, 49), ("PLEIADES", 3.9, 28)):
    x, y = sky(ra, dec); c.text(x, y, name, 9.5, ICE if name in ("ORION", "TAURUS", "GEMINI", "AURIGA", "CANIS MAJOR") else mix(B, WH, 0.4), F, spacing=1.2 if len(name) < 8 else 0.6)
# ---- the valley asleep: snow on every roof, a few windows still lit, the fire on the hill burnt down to embers
hill = [(x, 470 - 22 * math.sin(x * 0.009 + 0.3) - 6 * math.sin(x * 0.04)) for x in range(-5, 410, 5)]
c.poly(hill + [(405, 605), (-5, 605)], mix(B, K, 0.62)); c.line(hill, ICE, 0.8)
for i in range(1, 7): c.line([(x, y + i * 8 + 2 * math.sin(x * 0.05 + i)) for x, y in hill], B, 0.6)
for x, y in hill[::2]:
    if rnd.random() < 0.6: h = rnd.uniform(5, 13); c.line([(x, y), (x, y - h)], K, 1.0); [c.line([(x, y - h * 0.5), (x + s * h * 0.4, y - h)], DIM, 0.5) for s in (-1, 1)]
ex, ey = 86, hill[18][1] - 2
for _ in range(24): c.circ(ex + rnd.gauss(0, 4), ey - abs(rnd.gauss(0, 2)), rnd.uniform(0.5, 1.3), rnd.choice([R, OR, R, Y]))
for i in range(14): c.circ(ex + 3 * math.sin(i) + i * 0.8, ey - 5 - i * 4, 0.5, R if i < 8 else mix(R, K, 0.5))
for sx, sh in ((300, 30), (316, 22), (330, 26)): yy = hill[int((sx + 5) / 5)][1]; c.poly([(sx - 3, yy + 2), (sx - 3, yy - sh * 0.6), (sx, yy - sh), (sx + 3.5, yy - sh * 0.6), (sx + 3.5, yy + 2)], K, DIM, 0.6)   # the stones on the ridge
snow = [(x, 520 + 10 * math.sin(x * 0.015 + 2) + 3 * math.sin(x * 0.06)) for x in range(-5, 410, 5)]
c.poly(snow + [(405, 605), (-5, 605)], mix(B, K, 0.3)); c.line(snow, WH, 1.0)
for i in range(1, 9): c.line([(x, y + i * 10 + 3 * math.sin(x * 0.04 + i * 1.3)) for x, y in snow], ICE if i % 2 else DIM, 0.7)
def house(x, y, w, h, lit=(), chimney=True):
    c.poly([(x, y), (x, y - h), (x + w, y - h), (x + w, y)], K, DIM, 0.6)
    c.poly([(x - 2.5, y - h), (x + w * 0.5, y - h - w * 0.42), (x + w + 2.5, y - h)], K)
    c.line([(x - 2.5, y - h), (x + w * 0.5, y - h - w * 0.42), (x + w + 2.5, y - h)], WH, 2.0); c.line([(x - 2, y - h + 1.8), (x + w * 0.5, y - h - w * 0.42 + 2.2), (x + w + 2, y - h + 1.8)], ICE, 0.8)
    if chimney:
        cx0 = x + w * 0.72; cy0 = y - h - w * 0.3; c.poly([(cx0, cy0 + 4), (cx0, cy0 - 5), (cx0 + 4, cy0 - 5), (cx0 + 4, cy0 + 4)], K, DIM, 0.5); c.line([(cx0 - 0.5, cy0 - 5.5), (cx0 + 4.5, cy0 - 5.5)], WH, 1.2)
        for i in range(12): c.circ(cx0 + 2 + 2.5 * math.sin(i * 0.9) + i * 0.9, cy0 - 9 - i * 4.2, 1.0 + i * 0.16, DIM if i % 2 else DEEP)
    n = max(2, int(w / 9))
    for i in range(n):
        wx = x + 3 + i * (w - 6) / n; wy = y - h * 0.62
        c.poly([(wx, wy), (wx + 4.6, wy), (wx + 4.6, wy + 6), (wx, wy + 6)], Y if i in lit else DEEP, None if i in lit else DIM, 0.4)
        if i in lit: c.line([(wx + 2.3, wy), (wx + 2.3, wy + 6)], K, 0.4); c.poly([(wx - 1, y + 1), (wx + 5.6, y + 1), (wx + 9, y + 8), (wx - 4, y + 8)], mix(Y, B, 0.65))
sy = lambda x: snow[int((x + 5) / 5)][1]
for x, w, h, lit, ch in ((14, 34, 20, (1,), True), (60, 26, 17, (), True), (150, 40, 22, (0, 3), True), (204, 24, 16, (1,), False), (282, 36, 21, (2,), True), (332, 28, 18, (), True), (372, 34, 22, (0,), True)):
    house(x, sy(x + w / 2) + 4, w, h, lit, ch)
tx = 104; ty = sy(tx + 10) + 4                                                # church: tower, snow-capped spire, clock at midnight
c.poly([(tx, ty), (tx, ty - 46), (tx + 20, ty - 46), (tx + 20, ty)], K, DIM, 0.6); c.poly([(tx - 1, ty - 46), (tx + 10, ty - 78), (tx + 21, ty - 46)], K, DIM, 0.6)
c.line([(tx + 3, ty - 58), (tx + 10, ty - 78), (tx + 17, ty - 58)], WH, 1.6); c.line([(tx + 10, ty - 78), (tx + 10, ty - 87)], ICE, 0.8); c.line([(tx + 7, ty - 83), (tx + 13, ty - 83)], ICE, 0.8)
c.circ(tx + 10, ty - 34, 5.5, mix(Y, WH, 0.4), K, 0.5); c.line([(tx + 10, ty - 34), (tx + 10, ty - 38.5)], K, 0.8)
c.poly([(tx + 20, ty), (tx + 20, ty - 22), (tx + 44, ty - 22), (tx + 44, ty)], K, DIM, 0.6); c.poly([(tx + 20, ty - 22), (tx + 20, ty - 32), (tx + 46, ty - 22)], K); c.line([(tx + 20, ty - 32), (tx + 46, ty - 22)], WH, 1.8)
for i in range(3): wx = tx + 24 + i * 7; c.poly([(wx, ty - 6), (wx, ty - 15), (wx + 1.6, ty - 18), (wx + 3.2, ty - 15), (wx + 3.2, ty - 6)], (R, Y, B)[i])
for x in (48, 138, 196, 246, 270, 322, 366):                                  # bare trees with snow in the forks
    y = sy(x) + 3; h = rnd.uniform(26, 42)
    def br(px, py, a, L, w, d):
        qx, qy = px + L * math.cos(a), py + L * math.sin(a); c.line([(px, py), (qx, qy)], K if d > 1 else DIM, w)
        if abs(math.cos(a)) > 0.55 and w > 0.8: c.line([(px, py - w * 0.5), (qx, qy - w * 0.5)], ICE, 0.6)
        if d:
            for k in range(2): br(qx, qy, a + rnd.uniform(-0.7, 0.7), L * 0.72, max(0.5, w * 0.65), d - 1)
    br(x, y, -1.57, h * 0.35, 2.4, 4)
# the last one home, with the lantern, and his tracks behind him
gx, gy = 238, 566
for i in range(26): t = i / 25; c.ell(gx - 14 - t * 150 + (i % 2) * 2.5, gy + 1 + 14 * math.sin(t * 2.6) + t * 16, 1.8, 0.9, 0, ICE if i % 2 else B)
c.ell(gx + 14, gy + 1, 26, 5, 0, mix(Y, B, 0.6))
person(c, gx, gy, 30, K, hat=R, skin=OR, scarf=R, line=DIM); lantern(c, gx + 11, gy - 13, 1.5, glow=mix(Y, K, 0.45), frame=K)
c.line([(gx + 5, gy - 23), (gx + 11, gy - 29)], K, 2.0)
c.text(200, 590, "MIDNIGHT · LOOKING SOUTH", 9.5, ICE, F, spacing=1.5)
c.save()
