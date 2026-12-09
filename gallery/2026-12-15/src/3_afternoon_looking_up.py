"""Afternoon: standing under the tower and looking straight up through four legs and three platforms."""
import math, random
from common import *
random.seed(300)
ICE = mix(B, WH, 0.6); BR = mix(R, K, 0.62); RUST = mix(R, K, 0.35); OR = mix(Y, R, 0.5); DK = mix(K, B, 0.2)
c = C(B)
CX, CY, F, Z0, ROT = 204, 296, 345, 60, 0.21
ca, sa = math.cos(ROT), math.sin(ROT)
def P(x, y, z):
    k = F / (z + Z0); return (CX + (x * ca - y * sa) * k, CY + (x * sa + y * ca) * k)
def lw(z, w): return max(0.4, w * 95 / (z + Z0))
# sky: afternoon cumulus drifting behind the iron, a flock of pigeons
for cxx, cyy, sc in ((70, 120, 1.3), (300, 70, 1.0), (330, 420, 1.5), (60, 480, 1.1), (210, 560, 0.9), (200, 20, 0.8)):
    for i in range(22):
        a = random.uniform(0, 6.28); d = random.uniform(0, 30) * sc
        c.ell(cxx + d * math.cos(a) * 1.7, cyy + d * math.sin(a) * 0.6, random.uniform(9, 20) * sc, random.uniform(6, 12) * sc, 0, WH if i % 4 else ICE)
for _ in range(26):
    x, y = random.gauss(300, 50), random.gauss(210, 40); s = random.uniform(2.5, 4.5); a = random.uniform(-0.5, 0.5)
    c.line([(x - s, y - s * 0.5 + a), (x, y), (x + s, y - s * 0.5 - a)], K, 0.9)
# ---- the tower, top first
def ring(z, hw, col, w): c.line([P(hw, hw, z), P(-hw, hw, z), P(-hw, -hw, z), P(hw, -hw, z), P(hw, hw, z)], col, lw(z, w))
def shaft(z0, z1, step):                                    # upper tower: one square tube, cross-braced on all four faces
    zs = []; z = z0
    while z < z1: zs.append(z); z += step
    zs.append(z1)
    for za, zb in zip(zs[::-1][1:], zs[::-1][:-1]):         # far (high) panels first
        a, b = tw(za), tw(zb)
        for (sx, sy), (tx, ty) in (((1, 1), (-1, 1)), ((-1, 1), (-1, -1)), ((-1, -1), (1, -1)), ((1, -1), (1, 1))):
            lit = (sx + tx) > 0 or (sy + ty) < 0
            col = RUST if lit else K
            c.line([P(sx * a, sy * a, za), P(tx * b, ty * b, zb)], col, lw(za, 0.5)); c.line([P(tx * a, ty * a, za), P(sx * b, sy * b, zb)], col, lw(za, 0.5))
        for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)): c.line([P(sx * a, sy * a, za), P(sx * b, sy * b, zb)], K, lw(za, 1.1))
        ring(za, a, K, 0.7)
def platform(z, outer, inner, n):
    lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
    d.polygon([(x * S, y * S) for x, y in [P(outer, outer, z), P(-outer, outer, z), P(-outer, -outer, z), P(outer, -outer, z)]], fill=255)
    d.polygon([(x * S, y * S) for x, y in [P(inner, inner, z), P(-inner, inner, z), P(-inner, -inner, z), P(inner, -inner, z)]], fill=0)
    tex = C(K)
    for i in range(n + 1):                                  # joists and bridging under the deck
        u = -outer + 2 * outer * i / n
        tex.line([P(u, -outer, z), P(u, outer, z)], RUST if i % 4 else OR, lw(z, 0.8)); tex.line([P(-outer, u, z), P(outer, u, z)], BR if i % 2 else RUST, lw(z, 0.6))
    c.im.paste(tex.im, (0, 0), lay)
    ring(z, outer, K, 2.2); ring(z, outer - 1.2, OR, 0.5); ring(z, inner, K, 1.8); ring(z, inner + 0.8, Y, 0.5)
def legs(z0, z1, step):                                     # four legs, each a tapering square tube of four chords
    zs = []; z = z0
    while z < z1: zs.append(z); z += step * (0.5 + z / 90)
    zs.append(z1)
    for za, zb in zip(zs[::-1][1:], zs[::-1][:-1]):
        for qx, qy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
            def corner(z, i, j): return P(qx * (tw(z) - i * tl(z)), qy * (tw(z) - j * tl(z)), z)
            faces = (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0)))
            for (i0, j0), (i1, j1) in faces:
                inner = (i0 + i1 + j0 + j1) >= 3
                col = (RUST if (qx > 0) != inner else BR) if not inner else K
                c.line([corner(za, i0, j0), corner(zb, i1, j1)], col, lw(za, 0.75)); c.line([corner(za, i1, j1), corner(zb, i0, j0)], col, lw(za, 0.75))
                c.line([corner(za, i0, j0), corner(za, i1, j1)], K, lw(za, 1.0))
            for i, j in ((0, 0), (1, 0), (1, 1), (0, 1)):
                c.line([corner(za, i, j), corner(zb, i, j)], K, lw(za, 2.0))
                c.line([corner(za, i, j), corner(zb, i, j)], OR if qx > 0 else RUST, lw(za, 0.55))
shaft(120, 276, 9)
c.poly([P(4, 4, 276), P(-4, 4, 276), P(-4, -4, 276), P(4, -4, 276)], K); c.circ(*P(0, 0, 276), 1.6, Y)
legs(115, 135, 7)
platform(115, tw(115) + 4, ti(115) + 1, 12)
legs(57, 115, 7)
c.poly([P(-2.2, -2.2, 100), P(2.2, -2.2, 100), P(2.2, 2.2, 100), P(-2.2, 2.2, 100)], Y, K, 0.5)        # a lift cabin in the well
c.line([P(0, 0, 100), P(0, 0, 270)], K, 0.5)
platform(57, tw(57) + 6, ti(57) + 5, 22)
for i in range(4):                                            # lamps under the first platform
    for t in (-0.6, -0.2, 0.2, 0.6):
        u, v = (t * 30, 36) if i % 2 == 0 else (36, t * 30); sg = 1 if i < 2 else -1
        x, y = P(sg * u, sg * v, 57); c.circ(x, y, 2.6, WH, K, 0.5); c.circ(x, y, 1.1, Y)
# the four great arches, seen edge-on from underneath, with their ties
for face in range(4):
    for off, col, wd in ((0, K, 2.4), (3.5, RUST, 1.2)):
        pts = []
        for t in [i / 30 - 1 for i in range(61)]:
            z = 12 + 40 * math.sqrt(max(0, 1 - t * t)) - off; u = t * ti(z); v = tw(z) - 1
            x, y = (u, v) if face % 2 == 0 else (v, u); sg = 1 if face < 2 else -1
            pts.append(P(sg * x, sg * y, z))
        c.line(pts, col, wd)
legs(2, 57, 5)
# lift rails and a red cabin climbing the east leg; two flags at the gallery; a painter's cradle
for z in range(6, 56, 2): c.circ(*P(tw(z) - tl(z) * 0.5, tw(z) - tl(z) * 0.5, z), lw(z, 0.6), Y)
x, y = P(tw(30) - tl(30) * 0.5, tw(30) - tl(30) * 0.5, 30)
c.poly([(x - 9, y - 7), (x + 9, y - 7), (x + 9, y + 7), (x - 9, y + 7)], R, K, 0.8); c.line([(x - 9, y), (x + 9, y)], K, 0.6)
for wx in (-5.5, 0, 5.5): c.poly([(x + wx - 2, y - 5), (x + wx + 2, y - 5), (x + wx + 2, y - 1.5), (x + wx - 2, y - 1.5)], Y)
x, y = P(-tw(40) + 4, tw(40) - 18, 40)
c.line([(x - 12, y - 30), (x - 10, y)], K, 0.6); c.line([(x + 12, y - 30), (x + 10, y)], K, 0.6); c.poly([(x - 12, y), (x + 12, y), (x + 10, y + 6), (x - 10, y + 6)], OR, K, 0.6)
c.circ(x - 3, y - 6, 3, K); c.line([(x - 3, y - 3), (x - 3, y + 1)], K, 3); c.line([(x - 2, y - 3), (x + 6, y - 9)], K, 1.4)
c.balloon(176, 470, 11, R, K, WH)
c.save()
