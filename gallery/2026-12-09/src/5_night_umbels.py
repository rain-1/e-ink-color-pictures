"""Night: hogweed skeletons under a moonless sky — Orion, the Twins, two early Geminids."""
import math, random
from common import *
random.seed(1213)
ICE = mix(B, WH, 0.55); DIM = mix(B, K, 0.35); DEEP = mix(B, K, 0.72)
c = C(vgrad([(0, K), (0.55, K), (0.86, mix(B, K, 0.78)), (1, mix(B, K, 0.6))]))
# Milky Way: a soft river of dust running down through Auriga and Gemini
for _ in range(5200):
    t = random.random()
    mx = 236 - 150 * t + 55 * t * t; my = -10 + 470 * t
    x, y = random.gauss(mx, 30 + 12 * math.sin(t * 7)), my + random.gauss(0, 14)
    if abs(x - mx + 6 * math.sin(y * 0.08)) < 7 and random.random() < 0.75: continue      # dark lane
    c.circ(x, y, random.choice([0.3, 0.3, 0.4, 0.55]), random.choice([DIM, DIM, B, ICE, WH]))
for _ in range(650):
    c.circ(random.uniform(0, 400), random.uniform(0, 500), random.choice([0.3, 0.4, 0.4, 0.6, 0.9]), random.choice([WH, WH, ICE, B]))
# real stars, east to the left: (RA h, Dec deg, mag, colour)
def sky(ra, dec): return (200 - (ra - 5.9) * 15 * math.cos(math.radians(dec)) * 6.0, 232 - (dec - 13) * 6.0)
STARS = [(5.92, 7.4, 0.5, mix(R, Y, 0.35)), (5.24, -8.2, 0.1, WH), (5.42, 6.35, 1.6, WH), (5.80, -9.67, 2.1, WH),
         (5.68, -1.94, 1.8, WH), (5.60, -1.20, 1.7, WH), (5.53, -0.30, 2.2, WH), (5.59, 9.93, 3.4, WH),
         (4.60, 16.5, 0.9, mix(Y, R, 0.3)), (5.44, 28.6, 1.7, WH), (7.58, 31.9, 1.6, WH), (7.76, 28.0, 1.2, mix(Y, WH, 0.4)),
         (6.63, 16.4, 1.9, WH), (7.65, 5.2, 0.4, WH), (6.75, -16.7, -1.5, WH), (5.28, 46.0, 0.1, mix(Y, WH, 0.5)),
         (6.73, 25.1, 3.0, WH), (6.38, 22.5, 2.9, WH), (7.33, 22.0, 3.5, WH), (6.25, 22.5, 3.3, WH), (7.07, 20.6, 3.8, WH),
         (5.99, 44.9, 1.9, WH), (5.03, 43.8, 3.0, WH), (4.95, 33.2, 2.7, WH), (5.11, 41.2, 3.2, WH),
         (4.48, 19.2, 3.5, WH), (4.33, 15.6, 3.6, WH), (4.38, 17.5, 3.8, WH), (5.63, 21.1, 3.0, WH),
         (5.59, -5.9, 2.8, WH), (5.13, -5.1, 2.8, WH), (6.38, -17.95, 2.0, WH), (7.14, -26.4, 1.8, WH), (6.98, -28.97, 1.5, WH), (7.45, 8.3, 2.9, WH)]
for ra, dec, m, col in STARS:
    x, y = sky(ra, dec); r = max(0.7, 3.3 - 0.75 * m) * 0.8
    if m < 1.3:
        L = r * 4.2
        c.line([(x - L, y), (x + L, y)], col, 0.4); c.line([(x, y - L), (x, y + L)], col, 0.4)
        c.circ(x, y, r + 1.4, DIM)
    c.circ(x, y, r, col)
px, py = sky(3.79, 24.1)                                      # Pleiades
for dx, dy in ((0, 0), (3, -2), (-3, 1.5), (1.5, 3), (5, 1.5), (-1.5, -3), (7.5, 3.5)): c.circ(px + dx, py + dy, 0.9, ICE)
ox, oy = sky(5.59, -5.4)                                      # the nebula in the sword
for _ in range(40): c.circ(random.gauss(ox, 2.5), random.gauss(oy, 3), 0.35, mix(R, WH, 0.5))
# Geminids, a few nights early, radiating from beside Castor
rx, ry = sky(7.47, 32.5)
for a, d0, L in ((0.42, 60, 96), (1.25, 95, 60), (-0.25, 150, 44)):
    x0, y0 = rx + d0 * math.cos(a), ry + d0 * math.sin(a)
    for i in range(40):
        t = i / 39
        c.circ(x0 + L * t * math.cos(a), y0 + L * t * math.sin(a), 0.25 + 1.0 * t ** 2, mix(B, WH, t) if t < 0.85 else mix(WH, Y, 0.3))

# ---- hogweed
def umbel(cx, cy, L, tilt, n=19, elev=0.62, seedcol=WH):
    items = []
    for i in range(n):
        az = 2 * math.pi * i / n + 0.2; e = elev + random.uniform(-.06, .06); LL = L * random.uniform(0.88, 1.06)
        X, Yv, Z = LL * math.cos(e) * math.cos(az), LL * math.sin(e), LL * math.cos(e) * math.sin(az)
        items.append((Z, X, Yv, az))
    for Z, X, Yv, az in sorted(items, reverse=True):          # far rays first
        far = Z > 0
        ex, ey = cx + X, cy - Yv * math.cos(tilt) + Z * math.sin(tilt)
        mid = (cx + X * 0.5, cy - (Yv * 0.42) * math.cos(tilt) + Z * 0.5 * math.sin(tilt))
        c.line([(cx, cy), mid, (ex, ey)], DIM if far else ICE, 0.75 if far else 0.9)
        m = 13; sub = L * 0.27
        for j in range(m):
            a2 = 2 * math.pi * j / m + az; e2 = 0.75
            x2 = ex + sub * math.cos(e2) * math.cos(a2)
            y2 = ey - sub * math.sin(e2) * math.cos(tilt) + sub * math.cos(e2) * math.sin(a2) * math.sin(tilt)
            back = math.sin(a2) > 0
            c.line([(ex, ey), (x2, y2)], DIM if (far or back) else ICE, 0.4)
            col = (B if back else ICE) if far else (ICE if back else seedcol)
            c.ell(x2, y2 - 1.2, 1.25, 1.9, 0.3 * math.cos(a2), col)         # flat papery seeds
            if not far and not back and random.random() < 0.5: c.circ(x2 - 0.4, y2 - 2.4, 0.45, WH)
        c.circ(ex, ey, 0.9, ICE)
    c.circ(cx, cy, 1.6, WH)

def stem(pts, w):
    c.taper(pts, w + 1.4, w * 0.5 + 1.2, ICE)
    c.taper(pts, w, w * 0.5, DEEP)
    for off in (-0.3, 0.05, 0.32):                             # ribs
        c.taper([(p[0] + off * w, p[1]) for p in pts], 0.4, 0.3, B if off > 0 else ICE)
    for p in pts[::2]:                                         # frost bristles
        c.line([(p[0] - w * 0.5, p[1]), (p[0] - w * 0.5 - 2, p[1] - 1.5)], ICE, 0.35)

def plant(x0, top, L, tilt, lean, w, sides=()):
    pts = [(x0 + lean * t * t * (600 - top), 600 - (600 - top) * t) for t in [i / 40 for i in range(41)]]
    for frac, sgn, sl, sL in sides:
        nx, ny = pts[int(frac * 40)]
        sp = [(nx + sgn * sl * 0.55 * math.sin(t * 1.4), ny - sl * t) for t in [i / 20 for i in range(21)]]
        # sheath at the node
        c.poly([(nx - sgn * 2, ny + 10), (nx + sgn * w * 1.5, ny - 6), (nx + sgn * w * 0.4, ny - 16), (nx - sgn * 1, ny - 2)], DEEP, ICE, 0.5)
        stem(sp, w * 0.5)
        umbel(sp[-1][0], sp[-1][1], sL, tilt + 0.1, n=15, seedcol=ICE)
    stem(pts, w)
    umbel(pts[-1][0], pts[-1][1], L, tilt)

plant(352, 392, 44, 0.5, -0.05, 4, ((0.55, -1, 60, 24),))
plant(38, 420, 50, 0.42, 0.08, 4.5, ((0.5, 1, 70, 26),))
plant(262, 300, 78, 0.38, 0.1, 7, ((0.42, 1, 105, 36), (0.6, -1, 90, 30)))
plant(128, 232, 104, 0.34, -0.08, 9, ((0.38, -1, 120, 40), (0.56, 1, 100, 34)))
# frosted grasses
for _ in range(260):
    x = random.uniform(-10, 410); h = random.uniform(14, 62); b = random.uniform(-0.5, 0.5)
    pts = [(x + b * h * t * t, 600 - h * t) for t in [i / 8 for i in range(9)]]
    c.taper(pts, 0.8, 0.3, random.choice([DIM, DIM, B, ICE]))
    if random.random() < 0.3: c.circ(pts[-1][0], pts[-1][1], 0.6, WH)
c.pappus(318, 196, 25, WH, Y, 0.3)
c.save()
