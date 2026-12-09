"""Afternoon: the Mysterium model — five Platonic solids nested between six planetary spheres, projected with numpy."""
import math, random, itertools
import numpy as np
from common import *
c = C(Y)
PHI = (1 + 5 ** 0.5) / 2
def solid(name):
    if name == "cube": V = list(itertools.product((-1, 1), repeat=3))
    elif name == "tetra": V = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    elif name == "octa": V = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    elif name == "icosa": V = [p for a in (-1, 1) for b in (-PHI, PHI) for p in ((0, a, b), (a, b, 0), (b, 0, a))]
    else: V = list(itertools.product((-1, 1), repeat=3)) + [p for a in (-1 / PHI, 1 / PHI) for b in (-PHI, PHI) for p in ((0, a, b), (a, b, 0), (b, 0, a))]
    V = np.array(V, float); V /= np.linalg.norm(V[0])
    D = np.linalg.norm(V[:, None] - V[None], axis=2); m = D[D > 1e-6].min()
    return V, [(i, j) for i in range(len(V)) for j in range(i + 1, len(V)) if D[i, j] < m * 1.01]
INR = {"cube": 3 ** -0.5, "tetra": 1 / 3, "dodeca": 0.7947, "icosa": 0.7947, "octa": 3 ** -0.5}
ORDER = ["cube", "tetra", "dodeca", "icosa", "octa"]
RAD = [1.0]
for n in ORDER: RAD.append(RAD[-1] * INR[n])                          # Saturn, Jupiter, Mars, Earth, Venus, Mercury
def rot(yaw, pitch):
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    return np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
M = rot(0.52, 0.42)
def view(cx, cy, sc):
    def pr(p):
        q = M @ np.asarray(p, float); f = 3.6 / (3.6 - q[2] / 1.0 * 0.5)
        return (cx + q[0] * sc * f, cy - q[1] * sc * f, q[2])
    return pr
def beams(pr, name, rad, col, w, items):
    V, Ed = solid(name)
    for i, j in Ed:
        a, b = pr(V[i] * rad), pr(V[j] * rad); items.append(((a[2] + b[2]) / 2, "beam", (a, b, col, w)))
    for v in V:
        p = pr(v * rad); items.append((p[2] + 0.01 * rad, "node", (p, col, w)))
def sphere(pr, rad, col, items, nm=12, lats=(-60, -30, 0, 30, 60), w=0.6):
    for k in range(nm):
        lon = k * math.pi / nm
        pts = [pr((rad * math.cos(t) * math.cos(lon), rad * math.sin(t), rad * math.cos(t) * math.sin(lon))) for t in [i * 6.2832 / 72 for i in range(73)]]
        for i in range(72): items.append(((pts[i][2] + pts[i + 1][2]) / 2, "wire", (pts[i], pts[i + 1], col, w if k % 3 else w * 1.6)))
    for la in lats:
        t = math.radians(la)
        pts = [pr((rad * math.cos(t) * math.cos(a), rad * math.sin(t), rad * math.cos(t) * math.sin(a))) for a in [i * 6.2832 / 72 for i in range(73)]]
        for i in range(72): items.append(((pts[i][2] + pts[i + 1][2]) / 2, "wire", (pts[i], pts[i + 1], col, w * (2.6 if la == 0 else 1))))
def paint(items, zref):
    for z, kind, d in sorted(items, key=lambda t: t[0]):
        front = z > 0
        if kind == "wire":
            a, b, col, w = d
            if front: c.line([a[:2], b[:2]], col, w)
            elif int((a[0] + a[1]) * 0.9) % 3 == 0: c.line([a[:2], b[:2]], mix(col, Y, 0.35), w * 0.8)      # far side: dotted
        elif kind == "beam":
            a, b, col, w = d; ww = w * (1.0 if front else 0.62)
            c.line([a[:2], b[:2]], K, ww + 1.3); c.line([a[:2], b[:2]], col if front else mix(col, K, 0.45), ww)
            if front and ww > 2: c.line([(a[0] - ww * 0.22, a[1] - ww * 0.22), (b[0] - ww * 0.22, b[1] - ww * 0.22)], mix(col, WH, 0.6), ww * 0.25)
        else:
            p, col, w = d; r = w * (0.95 if front else 0.6)
            c.circ(p[0], p[1], r + 0.7, K); c.circ(p[0], p[1], r, WH if front else GREY); c.circ(p[0], p[1], r * 0.4, col)
def ball(x, y, r, col):
    c.circ(x, y, r + 1, K)
    for i in range(10): t = i / 9; c.circ(x - r * 0.3 * t, y - r * 0.3 * t, r * (1 - 0.75 * t), mix(mix(col, K, 0.4), mix(col, WH, 0.75), t))
# ---- the tiled floor and the turned brass stand
for i in range(-14, 15):
    c.line([(162 + i * 14, 500), (162 + i * 62, 600)], K, 0.6)
for j in range(8):
    yy = 500 + 100 * (j / 7) ** 1.6; c.line([(0, yy), (400, yy)], K, 0.6 + j * 0.1)
for j in range(7):
    y0, y1 = 500 + 100 * (j / 7) ** 1.6, 500 + 100 * ((j + 1) / 7) ** 1.6
    for i in range(-14, 14):
        if (i + j) % 2 == 0:
            f0, f1 = 14 + 48 * (y0 - 500) / 100, 14 + 48 * (y1 - 500) / 100
            c.poly([(162 + i * f0, y0), (162 + (i + 1) * f0, y0), (162 + (i + 1) * f1, y1), (162 + i * f1, y1)], K if (i * j) % 3 else R)
c.poly([(0, 492), (400, 492), (400, 500), (0, 500)], K)
prof = [(46, 534), (44, 526), (30, 520), (18, 512), (12, 500), (9, 470), (16, 462), (16, 454), (7, 446), (6, 420), (12, 410), (22, 402), (40, 396), (62, 380), (80, 360)]
c.ell(162, 540, 56, 9, 0, K)
c.poly([(162 - x, y) for x, y in prof] + [(162 + x, y) for x, y in prof[::-1]], ORG, K, 1.0)
c.poly([(162 - x * 0.55 - 1, y) for x, y in prof[:13]] + [(162 - x * 0.2, y) for x, y in prof[12::-1]], mix(Y, WH, 0.55))
c.poly([(162 + x * 0.5, y) for x, y in prof[:13]] + [(162 + x * 0.95, y) for x, y in prof[12::-1]], mix(ORG, BRN, 0.6))
for y in (526, 512, 500, 462, 454, 446, 410, 402): 
    hw = np.interp(-y, [-p[1] for p in prof], [p[0] for p in prof]); c.line([(162 - hw, y), (162 + hw, y)], K, 0.7)
# ---- main model: Saturn's sphere, the cube, Jupiter's sphere, the tetrahedron, and Mars as a red ball
MCX, MCY, MS = 162, 222, 142
pr = view(MCX, MCY, MS); items = []
sphere(pr, RAD[0], K, items); beams(pr, "cube", RAD[0], B, 5.2, items)
sphere(pr, RAD[1], R, items, nm=8, lats=(-45, 0, 45), w=0.7); beams(pr, "tetra", RAD[1], G, 4.2, items)
back = [t for t in items if t[0] <= 0]; front = [t for t in items if t[0] > 0]
c.circ(MCX, MCY, MS * 1.045, None, K, 1.6)
paint(back, 0); mr = MS * RAD[2] * 1.02; ball(MCX, MCY, mr, R); paint(front, 0)
# ---- the magnified heart: Mars sphere, dodecahedron, Earth, icosahedron, Venus, octahedron, Mercury, Sun
ICX, ICY, IR = 316, 404, 74
for s in (-1, 1):
    a = math.atan2(ICY - MCY, ICX - MCX) + s * 1.3
    c.line([(MCX + mr * math.cos(a), MCY + mr * math.sin(a)), (ICX + IR * math.cos(a), ICY + IR * math.sin(a))], K, 0.7)
c.circ(ICX, ICY, IR + 5, K); c.circ(ICX, ICY, IR + 2.5, ORG); c.circ(ICX, ICY, IR, WH, K, 1.0)
pr2 = view(ICX, ICY, IR * 0.9 / RAD[2]); items = []
sphere(pr2, RAD[2], R, items, nm=2, lats=(0,), w=0.6); beams(pr2, "dodeca", RAD[2], B, 3.0, items)
beams(pr2, "icosa", RAD[3], G, 2.2, items)
beams(pr2, "octa", RAD[4], R, 1.8, items)
back = [t for t in items if t[0] <= 0]; front = [t for t in items if t[0] > 0]
paint(back, 0); ball(ICX, ICY, IR * 0.9 * RAD[5] / RAD[2] * 0.6, ORG); c.circ(ICX, ICY, 3, Y, K, 0.6); paint(front, 0)
# ---- lettering: the order of the heavens
c.text(200, 17, "MYSTERIUM COSMOGRAPHICUM", 11.5, K, SERB, spacing=2.2); c.text(200, 32, "Tübingen  ·  1596", 9.5, K, SER)
rows = [("♄", "Saturn", K, None), (None, "cube", B, 1), ("♃", "Jupiter", R, None), (None, "tetrahedron", G, 1), ("♂", "Mars", R, None), (None, "dodecahedron", B, 1),
        ("♁", "Earth", B, None), (None, "icosahedron", G, 1), ("♀", "Venus", R, None), (None, "octahedron", R, 1), ("☿", "Mercury", ORG, None)]
for i, (sym, name, col, sol) in enumerate(rows):
    y = 60 + i * 23.5
    if sol:
        c.line([(315, y), (327, y)], K, 4.6); c.line([(316, y), (326, y)], col, 3.2); c.text(331, y, name, 9, K, SER, anchor="lm")
    else:
        c.circ(321, y, 7.5, WH, col, 1.3); c.text(321, y, sym, 11, K, SAN); c.text(333, y, name, 9.5, K, SERB, anchor="lm")
    if i < 10: c.line([(321, y + 8.5), (321, y + 15)], K, 0.6)
for x, y, r, sd in ((40, 440, 17, 12), (84, 398, 9, 4), (28, 372, 7, 8), (262, 62, 9, 21), (36, 70, 12, 33), (236, 478, 8, 2)): crystal(c, x, y, r, sd, WH, WH, WH)
c.save()
