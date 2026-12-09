"""Night: Geminid maximum over a frozen lake — the sky as it stands at 22:00 on 13 December 2026 from 60.9 N, looking south-east."""
import math, random
from common import *
random.seed(1314)
ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.35); DEEP = mix(B, K, 0.7); OR = mix(Y, R, 0.45); BR = mix(R, K, 0.6)
HZ = 432
c = C(vgrad([(0, K), (0.45, K), (0.62, mix(B, K, 0.8)), (0.7, mix(B, K, 0.4)), (0.722, mix(B, K, 0.15)), (0.735, mix(B, K, 0.8)), (1, K)]))
# ---- where everything is: local sidereal time, then alt-az, then a stereographic view centred south-east
LAT, LON = math.radians(60.85), 14.8
D = 2461387.5 - 2451545.0                                         # 2026-12-13 0h UT
LST = (6.697374558 + 0.06570982441908 * D + 1.00273790935 * 21.0 + LON / 15) % 24
AZ0, ALT0, F = math.radians(121), math.radians(38), 312
def altaz(ra, dec):
    Hh = math.radians((LST - ra) * 15); d = math.radians(dec)
    alt = math.asin(math.sin(LAT) * math.sin(d) + math.cos(LAT) * math.cos(d) * math.cos(Hh))
    az = math.atan2(-math.cos(d) * math.sin(Hh), math.sin(d) * math.cos(LAT) - math.cos(d) * math.cos(Hh) * math.sin(LAT))
    return alt, az
def sky(ra, dec):
    alt, az = altaz(ra, dec)
    v = (math.cos(alt) * math.sin(az), math.cos(alt) * math.cos(az), math.sin(alt))
    cv = (math.cos(ALT0) * math.sin(AZ0), math.cos(ALT0) * math.cos(AZ0), math.sin(ALT0))
    rv = (math.cos(AZ0), -math.sin(AZ0), 0.0); uv = (-math.sin(ALT0) * math.sin(AZ0), -math.sin(ALT0) * math.cos(AZ0), math.cos(ALT0))
    dot = lambda p, q: sum(i * j for i, j in zip(p, q)); k = 2 / (1 + dot(v, cv))
    return (200 + F * k * dot(v, rv), HZ - 215 - F * k * dot(v, uv))
def gal(l, b):                                                    # galactic -> equatorial (hours, degrees)
    l, b = math.radians(l), math.radians(b); dg, ag, ln = math.radians(27.12825), math.radians(192.85948), math.radians(122.93192)
    dec = math.asin(math.sin(b) * math.sin(dg) + math.cos(b) * math.cos(dg) * math.cos(ln - l))
    ra = ag + math.atan2(math.cos(b) * math.sin(ln - l), math.cos(dg) * math.sin(b) - math.sin(dg) * math.cos(b) * math.cos(ln - l))
    return (math.degrees(ra) / 15) % 24, math.degrees(dec)
# ---- the winter Milky Way, placed from the galactic plane itself
for _ in range(9000):
    l = random.uniform(120, 250); b = random.gauss(0, 6.5)
    if abs(b + 1.5 * math.sin(l * 0.11)) < 1.2 and random.random() < 0.7: continue      # dust lane
    x, y = sky(*gal(l, b))
    if 0 <= x <= 400 and 0 <= y < HZ - 8: c.circ(x, y, random.choice([0.3, 0.3, 0.4, 0.55]), random.choice([DIM, DIM, DIM, B, ICE]))
for _ in range(620):
    c.circ(random.uniform(0, 400), random.uniform(0, HZ - 6), random.choice([0.3, 0.4, 0.4, 0.6, 0.9]), random.choice([WH, WH, ICE, B]))
# ---- stars: name -> (RA h, Dec deg, mag, colour)
ST = {"Cas": (7.577, 31.89, 1.6, WH), "Pol": (7.755, 28.03, 1.15, mix(Y, WH, 0.4)), "Alh": (6.629, 16.40, 1.9, WH), "epsG": (6.732, 25.13, 3.0, WH), "muG": (6.383, 22.51, 2.9, mix(R, WH, 0.5)),
      "etaG": (6.248, 22.51, 3.3, WH), "delG": (7.335, 21.98, 3.5, WH), "zetG": (7.068, 20.57, 3.8, WH), "kapG": (7.741, 24.40, 3.6, WH), "lamG": (7.301, 16.54, 3.6, WH), "xiG": (6.755, 12.90, 3.4, WH),
      "theG": (6.880, 33.96, 3.6, WH), "tauG": (7.186, 30.25, 4.4, WH), "iotG": (7.429, 27.80, 3.8, WH), "upsG": (7.599, 26.90, 4.1, WH), "nuG": (6.483, 20.21, 4.1, WH),
      "Bet": (5.919, 7.41, 0.5, mix(R, Y, 0.35)), "Rig": (5.242, -8.20, 0.1, ICE), "Bel": (5.419, 6.35, 1.6, WH), "Sai": (5.796, -9.67, 2.1, WH), "Atk": (5.679, -1.94, 1.8, WH), "Anm": (5.604, -1.20, 1.7, WH),
      "Min": (5.533, -0.30, 2.2, WH), "Mei": (5.585, 9.93, 3.4, WH), "iotO": (5.590, -5.91, 2.8, WH), "pi3": (4.831, 6.96, 3.2, WH),
      "Ald": (4.599, 16.51, 0.9, mix(Y, R, 0.3)), "Eln": (5.438, 28.61, 1.65, WH), "zetT": (5.627, 21.14, 3.0, WH), "gamT": (4.330, 15.63, 3.6, WH), "delT": (4.382, 17.54, 3.8, WH), "epsT": (4.477, 19.18, 3.5, WH), "theT": (4.478, 15.87, 3.4, WH),
      "Cap": (5.278, 46.00, 0.1, mix(Y, WH, 0.5)), "Men": (5.992, 44.95, 1.9, WH), "theA": (5.995, 37.21, 2.6, WH), "iotA": (4.950, 33.17, 2.7, WH), "epsA": (5.033, 43.82, 3.0, WH), "etaA": (5.109, 41.23, 3.2, WH),
      "Pro": (7.655, 5.22, 0.4, WH), "Gom": (7.453, 8.29, 2.9, WH), "Sir": (6.752, -16.72, -1.46, WH), "Mir": (6.378, -17.96, 2.0, WH),
      "Mfk": (3.405, 49.86, 1.8, WH), "Alg": (3.136, 40.96, 2.1, WH), "zetP": (3.902, 31.88, 2.9, WH), "epsP": (3.964, 40.01, 2.9, WH), "delP": (3.715, 47.79, 3.0, WH),
      "betCn": (8.275, 9.19, 3.5, WH), "alpLy": (9.351, 34.39, 3.1, WH), "epsH": (8.780, 6.42, 3.4, WH), "zetH": (8.923, 5.95, 3.1, WH), "gamMo": (6.247, -6.27, 4.0, WH), "betMo": (6.480, -7.03, 3.8, WH)}
LINES = ["Cas-tauG-epsG-muG-etaG", "tauG-theG", "Pol-upsG-delG-zetG-Alh", "Cas-Pol", "delG-lamG-xiG", "Pol-kapG", "epsG-nuG", "tauG-iotG-upsG",
         "Bet-Bel-Min-Rig", "Bet-Atk-Sai-Rig", "Atk-Anm-Min", "Bet-Mei-Bel", "Bel-pi3", "Ald-epsT", "Ald-theT-gamT-delT-epsT", "Ald-zetT", "epsT-Eln",
         "Cap-Men-theA-Eln-iotA-etaA-Cap", "Cap-epsA", "Pro-Gom", "Sir-Mir", "Mfk-delP-epsP-zetP", "Mfk-Alg"]
for ln in LINES:
    pts = [sky(*ST[n][:2]) for n in ln.split("-")]; c.line(pts, B, 0.55)
for ra, dec, m, col in ST.values():
    x, y = sky(ra, dec); r = max(0.7, 3.3 - 0.75 * m) * 0.85
    if y > HZ - 4: continue
    if m < 1.3:
        L = r * 4.2; c.line([(x - L, y), (x + L, y)], col, 0.4); c.line([(x, y - L), (x, y + L)], col, 0.4); c.circ(x, y, r + 1.4, DIM)
    c.circ(x, y, r, col)
px, py = sky(3.79, 24.1)
for dx, dy in ((0, 0), (3, -2), (-3, 1.5), (1.5, 3), (5, 1.5), (-1.5, -3), (7.5, 3.5)): c.circ(px + dx, py + dy, 0.9, ICE)       # Pleiades
ox, oy = sky(5.59, -5.4)
for _ in range(40): c.circ(random.gauss(ox, 2.5), random.gauss(oy, 3), 0.35, mix(R, WH, 0.5))                              # Orion nebula
bx, by = sky(8.67, 19.7)
for _ in range(14): c.circ(random.gauss(bx, 3), random.gauss(by, 3), 0.4, ICE)                                            # the Beehive
# ---- Geminids, streaming out of the radiant beside Castor
RX, RY = sky(7.47, 32.5)
c.arc(RX, RY, 5, 0, 2 * math.pi, DIM, 0.5); mets = []
def meteor(a, d0, L, w, head=WH, refl=False):
    x0, y0 = RX + d0 * math.cos(a), RY + d0 * math.sin(a)
    n = int(L / 1.2) + 2
    for i in range(n):
        t = i / (n - 1); x, y = x0 + L * t * math.cos(a), y0 + L * t * math.sin(a)
        if y > HZ - 6: break
        c.circ(x, y, 0.25 + w * t ** 1.8, mix(B, WH, t) if t < 0.85 else head)
        if refl and i % 3 == 0: c.circ(x, 2 * HZ - y + 12, 0.5, DIM)
    if w > 1.2: c.glow(x, y, w * 5, head, 0.6)
for k in range(34):
    a = k * 2 * math.pi / 34 + random.uniform(-0.08, 0.08); d0 = random.uniform(24, 300); L = (14 + 0.2 * d0) * random.uniform(0.7, 1.3)
    meteor(a, d0, L, random.choice([0.7, 0.9, 1.0, 1.3]), random.choice([WH, WH, mix(Y, WH, 0.5)]))
meteor(0.62, 96, 150, 2.4, mix(Y, WH, 0.35), True)                                                                       # one fireball
meteor(2.5, 40, 46, 1.5, WH); meteor(-1.2, 60, 70, 1.6, mix(Y, WH, 0.5))
# ---- far shore: spruce, snow line, two lit cabins
for x in range(-6, 410, 4):
    h = 13 + 10 * abs(math.sin(x * 0.045)) + random.uniform(0, 9) + 14 * math.exp(-((x - 60) / 50) ** 2)
    c.poly([(x - 3.4, HZ + 2), (x, HZ - h), (x + 3.4, HZ + 2)], K)
c.rect(0, HZ + 1, 400, HZ + 5, K); c.line([(0, HZ + 5.5), (400, HZ + 5.5)], ICE, 1.1)
for x in (118, 302, 316):
    c.rect(x - 1.6, HZ - 3, x + 1.6, HZ + 0.6, Y); c.glow(x, HZ - 1, 7, Y, 0.7)
    for k in range(9): yy = HZ + 9 + k * 4.5; w = 2.2 - k * 0.15; c.line([(x - w + random.uniform(-1, 1), yy), (x + w + random.uniform(-1, 1), yy)], Y if k < 4 else OR, 0.8)
# ---- the ice
for _ in range(420):                                                                                                    # wind-scoured sheen
    y = HZ + 8 + (600 - HZ - 8) * random.random() ** 1.2; x = random.uniform(-10, 410); f = (y - HZ) / 168; L = 4 + 30 * f
    c.line([(x, y), (x + L, y + random.uniform(-0.4, 0.4))], random.choice([DEEP, DEEP, DIM, B]), 0.45 + 0.4 * f)
for _ in range(46):                                                                                                     # drifted snow
    y = HZ + 10 + 160 * random.random() ** 1.4; x = random.uniform(-20, 420); f = (y - HZ) / 168; w = 8 + 50 * f * random.uniform(0.4, 1.2)
    c.ell(x, y, w, 1.2 + 4 * f, 0, random.choice([DIM, B, ICE]))
    c.ell(x - w * 0.1, y - 0.6 - 1 * f, w * 0.8, 0.6 + 2.2 * f, 0, ICE if f > 0.35 else B)
def crack(x, y, a, L, w, depth=0):
    pts = [(x, y)]
    for i in range(int(L / 6)):
        a += random.uniform(-0.35, 0.35); f = max(0.08, (pts[-1][1] - HZ) / 168)
        nx, ny = pts[-1][0] + 6 * f * 2.2 * math.cos(a), pts[-1][1] + 6 * f * 0.9 * math.sin(a)
        if ny < HZ + 8 or ny > 604: break
        pts.append((nx, ny))
        if depth < 3 and random.random() < 0.16: crack(nx, ny, a + random.choice([-1, 1]) * random.uniform(0.6, 1.3), L * 0.55, w * 0.7, depth + 1)
    for p, q in zip(pts, pts[1:]):
        f = max(0.1, (p[1] - HZ) / 168); c.line([p, q], WH if f > 0.45 and depth < 2 else B, max(0.45, w * f))
for x, y, a in ((60, 600, -1.1), (210, 600, -1.7), (350, 600, -2.0), (0, 520, 0.2), (400, 500, 3.0), (150, 470, 0.4), (280, 560, -0.6)): crack(x, y, a, 240, 1.5)
for cx, cy, rx in ((150, 540, 70), (190, 536, 54), (120, 500, 40), (236, 488, 30)):                                       # skaters' loops
    c.arc(cx, cy, rx, 0, 2 * math.pi, WH, 0.5, ry=rx * 0.2, n=60); c.arc(cx + 2, cy + 0.6, rx * 0.97, 0.3, 4.6, B, 0.5, ry=rx * 0.19, n=50)
for (ra, dec) in (ST["Cap"][:2], ST["Bet"][:2], ST["Pro"][:2], ST["Pol"][:2], ST["Ald"][:2], ST["Rig"][:2]):                # bright stars in the black ice
    x, y = sky(ra, dec); yy = HZ + 10 + (HZ - y) * 0.36
    for k in range(4): c.line([(x - 1.6, yy + k * 3), (x + 1.6, yy + k * 3)], ICE if k < 2 else DIM, 0.7)
# ---- ice-fishing hut, its sled and hole
hx, hy = 64, 492
c.glow(hx + 8, hy - 10, 40, Y, 0.5)
c.rect(hx - 22, hy - 30, hx + 22, hy, mix(R, K, 0.3), K, 0.7); c.poly([(hx - 26, hy - 30), (hx - 6, hy - 44), (hx + 26, hy - 30)], K); c.poly([(hx - 25, hy - 31.5), (hx - 6, hy - 45.5), (hx + 25, hy - 31.5), (hx + 14, hy - 33), (hx - 6, hy - 41)], WH)
for k in range(1, 8): c.line([(hx - 22 + k * 5.5, hy - 30), (hx - 22 + k * 5.5, hy)], mix(R, K, 0.6), 0.45)
c.rect(hx + 2, hy - 22, hx + 15, hy - 10, Y, K, 0.6); c.line([(hx + 8.5, hy - 22), (hx + 8.5, hy - 10)], BR, 0.7); c.rect(hx - 16, hy - 20, hx - 6, hy, BR, K, 0.5)
c.rect(hx + 13, hy - 50, hx + 17, hy - 36, K, ICE, 0.4)
for i in range(22): t = i / 21; c.circ(hx + 15 + 16 * t + random.gauss(0, 1 + 2 * t), hy - 52 - 34 * t ** 0.7, 1.2 + 3 * t, random.choice([DEEP, DIM, DEEP]))
for k in range(8): yy = hy + 4 + k * 3.4; w = 6 - k * 0.5; c.line([(hx + 8 - w, yy), (hx + 8 + w, yy)], Y if k < 4 else OR, 0.9)
c.ell(hx + 46, hy + 8, 9, 2.6, 0, K, ICE, 0.7); c.line([(hx + 46, hy + 8), (hx + 52, hy - 12)], ICE, 0.8); c.poly([(hx + 52, hy - 12), (hx + 60, hy - 9), (hx + 52, hy - 6)], R)        # tip-up flag
# ---- two watchers, a kick-sled, and the day's lantern on the ice
LX, LY = 262, 540
c.glow(LX, LY + 2, 70, Y, 0.42); c.ell(LX, LY + 4, 46, 8, 0, mix(Y, K, 0.45)); c.ell(LX, LY + 3, 26, 4.4, 0, mix(Y, WH, 0.2))
def watcher(x, y, h, coat, hat):
    c.ell(x - h * 0.5, y + 2, h * 0.55, 3, 0, K)                                                                           # shadow thrown away from the lantern
    c.taper([(x - h * 0.08, y), (x - h * 0.05, y - h * 0.45)], h * 0.11, h * 0.13, K); c.taper([(x + h * 0.1, y), (x + h * 0.05, y - h * 0.45)], h * 0.11, h * 0.13, K)
    c.poly([(x - h * 0.2, y - h * 0.32), (x + h * 0.2, y - h * 0.32), (x + h * 0.15, y - h * 0.8), (x - h * 0.15, y - h * 0.8)], coat, K, 0.5)
    c.line([(x + h * 0.19, y - h * 0.34), (x + h * 0.14, y - h * 0.78)], OR, 1.0)                                             # lantern light on one side
    c.circ(x - h * 0.03, y - h * 0.9, h * 0.09, mix(R, WH, 0.5), K, 0.4); c.arc(x - h * 0.03, y - h * 0.91, h * 0.1, math.pi * 0.9, math.pi * 2.0, hat, h * 0.07)
    c.circ(x - h * 0.03, y - h * 1.02, h * 0.04, WH)
    c.taper([(x - h * 0.13, y - h * 0.74), (x - h * 0.3, y - h * 0.98)], h * 0.09, h * 0.07, coat); c.circ(x - h * 0.31, y - h * 1.0, h * 0.04, WH)   # pointing up
watcher(300, 546, 62, mix(R, K, 0.2), R); watcher(330, 550, 44, mix(B, K, 0.15), Y)
kx, ky = 366, 556
c.line([(kx - 30, ky + 4), (kx + 24, ky + 4), (kx + 30, ky)], ICE, 1.2); c.line([(kx + 6, ky + 4), (kx + 4, ky - 34)], ICE, 1.6); c.line([(kx - 4, ky - 32), (kx + 12, ky - 34)], ICE, 1.6)
c.rect(kx + 4, ky - 16, kx + 22, ky - 12, BR, ICE, 0.5); c.line([(kx + 20, ky - 12), (kx + 22, ky + 4)], ICE, 1.2)
c.lantern(LX, LY, 20, K)
# ---- frosted reeds in the near corners
for _ in range(120):
    x = random.choice([random.gauss(20, 22), random.gauss(392, 14)]); h = random.uniform(20, 78); b = random.uniform(-0.5, 0.5)
    pts = [(x + b * h * t * t, 604 - h * t) for t in [i / 8 for i in range(9)]]
    c.taper(pts, 1.0, 0.35, random.choice([DIM, B, ICE, ICE]))
    if random.random() < 0.4: c.ell(pts[-1][0], pts[-1][1] + 3, 1.3, 4.5, b, random.choice([WH, ICE, mix(Y, K, 0.3)]))
c.save()
