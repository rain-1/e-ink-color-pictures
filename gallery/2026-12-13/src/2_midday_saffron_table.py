"""Midday: the Lucia table from straight above — saffron buns, the candle crown, coffee, gingerbread, the third Advent candle lit."""
import math, random
from common import *
random.seed(13)
OR = mix(Y, R, 0.45); SAF = mix(Y, R, 0.16); BR = mix(R, K, 0.6); GING = mix(R, K, 0.45); DG = mix(G, K, 0.5); LG = mix(G, Y, 0.45)
ICE = mix(B, WH, 0.55); DB = mix(B, K, 0.4); WOOD = mix(OR, K, 0.3); CREAM = mix(Y, WH, 0.7); DR = mix(R, K, 0.3)
c = C(Y)
# ---- the cloth: woven diamonds, and a red runner with cross-stitch borders
for j in range(0, 62):
    for i in range(0, 42):
        x, y = i * 10 + (5 if j % 2 else 0), j * 10
        if (i + j // 2) % 2: c.poly([(x, y - 3), (x + 3, y), (x, y + 3), (x - 3, y)], CREAM)
        else: c.line([(x - 2, y), (x + 2, y)], OR, 0.6); c.line([(x, y - 2), (x, y + 2)], OR, 0.6)
RX0, RX1 = 118, 282
c.rect(RX0, 0, RX1, 600, R)
for x in (RX0 + 6, RX1 - 6):
    for y in range(0, 600, 8): c.poly([(x, y), (x + 3.5, y + 4), (x, y + 8), (x - 3.5, y + 4)], WH)
for x in (RX0 + 14, RX1 - 14): c.dash([(x, 0), (x, 600)], WH, 1.0, 3, 3)
for y in range(-4, 600, 40):
    for k, x in enumerate((RX0 + 34, 200, RX1 - 34)):
        if (k + y // 40) % 2:                                                   # stitched hearts
            for (dx, dy) in ((-3, -3), (3, -3), (-5, -1), (-1, -1), (1, -1), (5, -1), (-4, 1), (0, 1), (4, 1), (-2, 3), (2, 3), (0, 5)): c.rect(x + dx - 1, y + dy - 1, x + dx + 1, y + dy + 1, WH)
        else:                                                                   # stitched stars
            for a in range(8): c.line([(x, y), (x + 7 * math.cos(a * math.pi / 4), y + 7 * math.sin(a * math.pi / 4))], WH, 0.9)
def shadow(x, y, rx, ry=None, ang=0): c.ell(x + 4, y + 5, rx, ry or rx, ang, mix(OR, K, 0.35))
# ---- the Lucia crown: lingonberry sprigs, six candles, red ribbons
KX, KY, KR = 108, 96, 58
for a0, L in ((2.2, 110), (2.5, 96)):                                           # ribbons trailing off the table
    pts = [(KX + (KR - 4) * math.cos(a0) + L * t * math.cos(a0 + 0.5 * math.sin(t * 4)), KY + (KR - 4) * math.sin(a0) + L * t * math.sin(a0 + 0.5 * math.sin(t * 4))) for t in [i / 20 for i in range(21)]]
    c.line(pts, K, 9.5); c.line(pts, R, 8); c.line(pts, DR, 1.0)
c.arc(KX + 4, KY + 5, KR, 0, 2 * math.pi, mix(OR, K, 0.35), 20, n=60)
c.arc(KX, KY, KR, 0, 2 * math.pi, DG, 17, n=60)
for i in range(240):
    a = random.uniform(0, 2 * math.pi); r = KR + random.uniform(-10, 10); x, y = KX + r * math.cos(a), KY + r * math.sin(a)
    c.ell(x, y, 5.2, 2.3, a + math.pi / 2 + random.uniform(-0.9, 0.9), random.choice([G, G, LG, DG]), K, 0.35)
for i in range(46):
    a = random.uniform(0, 2 * math.pi); r = KR + random.uniform(-8, 8); x, y = KX + r * math.cos(a), KY + r * math.sin(a)
    c.circ(x, y, 2.1, R, K, 0.4); c.circ(x - 0.6, y - 0.6, 0.6, WH)
for i in range(6):
    a = i * math.pi / 3 + 0.3; x, y = KX + KR * math.cos(a), KY + KR * math.sin(a)
    c.glow(x, y, 26, WH, 0.75); c.circ(x, y, 8.6, BR); c.circ(x, y, 7.2, WH, K, 0.5); c.circ(x, y, 4.6, CREAM); c.ell(x + 0.6, y - 0.6, 2.2, 3.2, 0.5, OR); c.circ(x, y, 1.1, Y); c.circ(x - 0.3, y + 1.8, 0.7, K)
# ---- Advent candles in their box of moss: three lit on the third Sunday
ax, ay, aa = 306, 84, 0.33
def A(u, v): return (ax + u * math.cos(aa) - v * math.sin(aa), ay + u * math.sin(aa) + v * math.cos(aa))
c.poly([(x + 4, y + 5) for x, y in (A(-72, -22), A(72, -22), A(72, 22), A(-72, 22))], mix(OR, K, 0.35))
c.poly([A(-72, -22), A(72, -22), A(72, 22), A(-72, 22)], BR, K, 0.8); c.poly([A(-67, -17), A(67, -17), A(67, 17), A(-67, 17)], DG, K, 0.5)
for _ in range(260):
    u, v = random.uniform(-66, 66), random.uniform(-16, 16); c.circ(*A(u, v), random.uniform(0.8, 1.9), random.choice([G, LG, G, mix(G, WH, 0.4)]))
for i, u in enumerate((-48, -16, 16, 48)):
    x, y = A(u, 0)
    if i < 3: c.glow(x, y, 26, WH, 0.75)
    c.circ(x, y, 10.6, BR); c.circ(x, y, 9.4, WH, K, 0.5); c.circ(x, y, 6, CREAM if i < 3 else WH); c.circ(x, y + 1.4, 0.9, K)
    if i < 3: c.ell(x + 0.6, y - 0.6, 2.6, 3.8, 0.5, OR); c.circ(x, y, 1.3, Y)
    for k in range(3): xx, yy = A(u + 14 * math.cos(k * 2.1 + i), 12 * math.sin(k * 2.1 + i)); c.circ(xx, yy, 2.2, R, K, 0.4)
# ---- board of lussekatter
BX, BY, BA = 200, 306, -0.07
def Bd(u, v): return (BX + u * math.cos(BA) - v * math.sin(BA), BY + u * math.sin(BA) + v * math.cos(BA))
c.poly([(x + 5, y + 6) for x, y in (Bd(-100, -112), Bd(100, -112), Bd(100, 112), Bd(-100, 112))], mix(R, K, 0.55))
c.poly([Bd(-100, -112), Bd(100, -112), Bd(100, 112), Bd(-100, 112)], WOOD, K, 0.9)
for i in range(34):
    u = -98 + i * 5.9; c.line([Bd(u + 2 * math.sin(v * 0.05 + i), v) for v in range(-110, 111, 10)], mix(WOOD, K, 0.35) if i % 3 else mix(WOOD, Y, 0.4), 0.5)
c.poly([Bd(-90, -102), Bd(90, -102), Bd(92, 100), Bd(-88, 104)], WH, ICE, 0.6)                                 # baking paper
for k in range(6): c.line([Bd(-90 + k * 36, -102), Bd(-88 + k * 36, 102)], PALE if False else mix(B, WH, 0.85), 0.5)
def bun(x, y, s, ang):
    d = 11.5 * s; half = []
    for i in range(46):
        f = i / 45 * 2.25 * math.pi; r = d * (1 - 0.74 * f / (2.25 * math.pi)); half.append((d + r * math.cos(math.pi + f), r * math.sin(math.pi + f)))
    pts = [(-px, -py) for px, py in reversed(half)] + half[1:]
    ca, sa = math.cos(ang), math.sin(ang); T = lambda p, ox=0, oy=0: (x + p[0] * ca - p[1] * sa + ox, y + p[0] * sa + p[1] * ca + oy)
    w = 8.6 * s
    c.taper([T(p, 2.5, 3.5) for p in pts], w + 1, w + 1, mix(B, WH, 0.6))                                        # shadow on the paper
    c.taper([T(p) for p in pts], w + 1.8, w + 1.8, BR); c.taper([T(p) for p in pts], w, w, SAF)
    c.taper([T(p, 1.2, 1.4) for p in pts], w * 0.5, w * 0.5, OR); c.taper([T(p, -1.1, -1.2) for p in pts], w * 0.3, w * 0.3, Y)
    c.taper([T(p, -1.6, -1.8) for p in pts[::3]], 0.8, 0.8, CREAM)
    for e in (pts[0], pts[-1]): ex, ey = T(e); c.circ(ex, ey, 3.0 * s, K); c.circ(ex - 0.8, ey - 0.8, 0.9 * s, GING)     # raisins
k = 0
for row in range(4):
    for col in range(3):
        u, v = -58 + col * 59 + (6 if row % 2 else -4), -74 + row * 50
        if (row, col) == (3, 2): continue                                                                     # one already eaten: crumbs
        bun(*Bd(u, v), 1.0, 0.5 + 0.35 * math.sin(k * 2.3) + (math.pi / 2 if (row + col) % 3 == 0 else 0)); k += 1
for _ in range(34): c.circ(*Bd(random.gauss(62, 11), random.gauss(78, 9)), random.uniform(0.5, 1.4), random.choice([SAF, OR, BR]))
c.circ(*Bd(60, 80), 2.6, K)
# ---- coffee, glögg, spoons
def cup(x, y, r, liquid, ring, ha):
    shadow(x, y, r * 1.55); c.circ(x, y, r * 1.55, WH, K, 0.7); c.circ(x, y, r * 1.32, None, ring, 1.6)
    for i in range(16): a = i * math.pi / 8; c.circ(x + r * 1.32 * math.cos(a), y + r * 1.32 * math.sin(a), 1.5, ring)
    hx, hy = x + r * 1.25 * math.cos(ha), y + r * 1.25 * math.sin(ha)
    c.arc(hx, hy, r * 0.42, 0, 2 * math.pi, K, 4.4); c.arc(hx, hy, r * 0.42, 0, 2 * math.pi, WH, 2.8)
    c.circ(x, y, r, WH, K, 0.8); c.circ(x, y, r * 0.84, liquid, K, 0.5)
    c.arc(x, y, r * 0.6, 3.6, 5.0, mix(liquid, WH, 0.55), 1.4)
def spoon(x, y, a, L=44):
    ca, sa = math.cos(a), math.sin(a)
    c.line([(x, y), (x + L * ca, y + L * sa)], K, 3.4); c.line([(x, y), (x + L * ca, y + L * sa)], ICE, 2.0)
    c.ell(x - 7 * ca, y - 7 * sa, 9, 6, a, ICE, K, 0.7); c.ell(x - 8 * ca - 1, y - 8 * sa - 1, 4.5, 2.6, a, WH)
cup(50, 262, 24, K, B, 2.4); spoon(26, 316, -0.25)
cup(352, 352, 24, mix(BR, K, 0.5), B, -0.6); spoon(330, 296, 0.3)
gx, gy = 50, 388
shadow(gx, gy, 20); c.circ(gx, gy, 20, WH, K, 0.8); c.circ(gx, gy, 16.4, mix(R, K, 0.35), K, 0.5); c.arc(gx + 21, gy + 8, 7, 0, 2 * math.pi, K, 4.2); c.arc(gx + 21, gy + 8, 7, 0, 2 * math.pi, WH, 2.6)
for dx, dy, a in ((-6, -4, 0.4), (5, 3, 1.9), (-2, 8, 2.8)): c.ell(gx + dx, gy + dy, 4.2, 2.1, a, CREAM, BR, 0.4)   # almonds
for dx, dy in ((7, -7), (-9, 5), (1, -1)): c.circ(gx + dx, gy + dy, 1.9, K)
# ---- clementines, some peeled
def clem(x, y, r, leaf=True):
    shadow(x, y, r); c.circ(x, y, r, OR, K, 0.8); c.circ(x - r * 0.22, y - r * 0.22, r * 0.7, mix(Y, R, 0.33)); c.circ(x - r * 0.4, y - r * 0.4, r * 0.2, mix(Y, WH, 0.5))
    for _ in range(26): a, rr = random.uniform(0, 6.28), random.uniform(0, r * 0.9); c.circ(x + rr * math.cos(a), y + rr * math.sin(a), 0.4, mix(R, Y, 0.3))
    c.circ(x + r * 0.15, y + r * 0.1, 1.7, DG)
    if leaf: c.ell(x + r * 0.5, y - r * 0.5, r * 0.62, r * 0.25, -0.7, G, K, 0.5); c.line([(x + r * 0.15, y + r * 0.1), (x + r * 0.95, y - r * 0.95)], DG, 0.6)
clem(350, 212, 21); clem(318, 240, 19, False); clem(362, 256, 18)
px, py = 330, 452                                                                 # a peeled one, in segments, on its peel
shadow(px, py, 27)
for i in range(7): a = i * 0.9; c.ell(px + 17 * math.cos(a), py + 17 * math.sin(a), 13, 8, a + 0.5, OR, K, 0.6); c.ell(px + 15 * math.cos(a), py + 15 * math.sin(a), 9, 5, a + 0.5, CREAM)
for i in range(9):
    a = i * 2 * math.pi / 9; x, y = px + 9.5 * math.cos(a), py + 9.5 * math.sin(a)
    c.ell(x, y, 9.5, 4.6, a, mix(Y, R, 0.35), BR, 0.5); c.line([(px + 3 * math.cos(a), py + 3 * math.sin(a)), (px + 17 * math.cos(a), py + 17 * math.sin(a))], CREAM, 0.5)
# ---- plate of pepparkakor
PX, PY, PR = 116, 500, 78
shadow(PX, PY, PR); c.circ(PX, PY, PR, WH, K, 0.9); c.circ(PX, PY, PR - 8, None, B, 1.2); c.circ(PX, PY, PR - 20, None, ICE, 0.6)
for i in range(36):
    a = i * math.pi / 18; x, y = PX + (PR - 13.5) * math.cos(a), PY + (PR - 13.5) * math.sin(a)
    c.ell(x, y, 4, 2, a + math.pi / 2, B if i % 2 else R)
def heart(x, y, s, a):
    pts = []
    for i in range(40):
        t = i / 40 * 2 * math.pi; hx = 16 * math.sin(t) ** 3; hy = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((x + (hx * math.cos(a) - hy * math.sin(a)) * s, y + (hx * math.sin(a) + hy * math.cos(a)) * s))
    return pts
def star(x, y, r, a, n=5, k=0.45): return [(x + (r if i % 2 == 0 else r * k) * math.sin(a + i * math.pi / n), y - (r if i % 2 == 0 else r * k) * math.cos(a + i * math.pi / n)) for i in range(2 * n)]
def cookie(pts, ice):
    c.poly([(x + 2, y + 2.6) for x, y in pts], ICE); c.poly(pts, GING, K, 0.7)
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
    inner = [(cx + (x - cx) * 0.72, cy + (y - cy) * 0.72) for x, y in pts]
    if ice == "line": c.line(inner + [inner[0]], WH, 1.0)
    else:
        for p in inner[::max(1, len(inner) // 10)]: c.circ(p[0], p[1], 1.0, WH)
    c.circ(cx, cy, 1.3, WH)
cookie(heart(PX - 26, PY - 26, 1.25, 0.3), "line"); cookie(star(PX + 30, PY - 24, 22, 0.2), "dot"); cookie(heart(PX + 28, PY + 26, 1.15, -0.5), "dot")
cookie(star(PX - 28, PY + 30, 21, 0.9), "line"); cookie([(PX + 15 * math.cos(i * math.pi / 8), PY + 15 * math.sin(i * math.pi / 8)) for i in range(16)], "line")
cookie(star(PX - 2, PY - 52, 13, 0.5, 6, 0.55), "dot"); cookie(star(PX + 4, PY + 56, 12, 0.1, 5), "dot")
# ---- cinnamon, star anise, cloves, walnuts, sugar
for x, y, a in ((250, 520, 0.5), (262, 534, 0.38), (240, 540, 0.62)):
    ca, sa = math.cos(a), math.sin(a); c.line([(x - 30 * ca + 3, y - 30 * sa + 4), (x + 30 * ca + 3, y + 30 * sa + 4)], mix(R, K, 0.75), 7)
    c.line([(x - 30 * ca, y - 30 * sa), (x + 30 * ca, y + 30 * sa)], K, 8.4); c.line([(x - 30 * ca, y - 30 * sa), (x + 30 * ca, y + 30 * sa)], GING, 6.6)
    c.line([(x - 30 * ca - sa, y - 30 * sa + ca), (x + 30 * ca - sa, y + 30 * sa + ca)], BR, 1.1); c.line([(x - 29 * ca + 2 * sa, y - 29 * sa - 2 * ca), (x + 29 * ca + 2 * sa, y + 29 * sa - 2 * ca)], OR, 0.8)
for x, y, r, a in ((300, 560, 15, 0.2), (352, 528, 12, 0.7), (216, 574, 11, 0.4)):
    for i in range(8):
        aa2 = a + i * math.pi / 4; c.ell(x + r * 0.55 * math.cos(aa2), y + r * 0.55 * math.sin(aa2), r * 0.52, r * 0.2, aa2, GING, K, 0.6); c.circ(x + r * 0.6 * math.cos(aa2), y + r * 0.6 * math.sin(aa2), r * 0.1, OR)
    c.circ(x, y, r * 0.16, K)
for _ in range(11):
    x, y, a = random.uniform(284, 392), random.uniform(566, 596), random.uniform(0, 3.14); c.line([(x, y), (x + 6 * math.cos(a), y + 6 * math.sin(a))], K, 1.3); c.circ(x, y, 1.7, BR, K, 0.4)
for x, y in ((376, 414), (356, 396)):
    shadow(x, y, 12, 10); c.ell(x, y, 12, 10, 0.4, mix(OR, K, 0.25), K, 0.7); c.line([(x - 10, y - 4), (x + 10, y + 4)], BR, 0.9)
    for k in (-1, 1): c.arc(x, y, 7, 0.9 + (0 if k > 0 else math.pi), 2.9 + (0 if k > 0 else math.pi), BR, 0.6, ry=5)
for x, y, a in ((30, 452, 0.3), (44, 440, 0.9), (22, 436, 0.1)):
    pts = [(x + 6.5 * math.cos(a + i * math.pi / 2 + math.pi / 4), y + 6.5 * math.sin(a + i * math.pi / 2 + math.pi / 4)) for i in range(4)]
    c.poly([(u + 2, v + 2.6) for u, v in pts], mix(OR, K, 0.35)); c.poly(pts, WH, K, 0.6)
# ---- a place card, and the day's lantern stitched into the runner
c.poly([(302, 132), (384, 152), (376, 186), (294, 166)], mix(OR, K, 0.35)); c.poly([(298, 128), (380, 148), (372, 182), (290, 162)], WH, K, 0.7)
c.rtext(336, 152, "13", 17, R, -13.7, "DejaVuSerif-Bold.ttf"); c.rtext(333, 168, "LUCIA", 8.5, K, -13.7, "DejaVuSans-Bold.ttf")
c.rect(184, 446, 216, 492, R); c.lantern(200, 486, 34, WH, 0.0)
c.save()
