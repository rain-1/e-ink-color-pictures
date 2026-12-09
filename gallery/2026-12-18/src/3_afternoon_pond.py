"""Afternoon: a pond of invented fish and invented plants, each one built from a different rule."""
import math, random
from common import *
random.seed(79)
DB = mix(B, K, 0.5); ICE = mix(B, WH, 0.6); OR = mix(Y, R, 0.45); PINK = mix(R, WH, 0.5); LG = mix(G, Y, 0.5)
DG = mix(G, K, 0.45); BUFF = mix(Y, WH, 0.5); TEAL = mix(G, B, 0.5); PLUM = mix(R, B, 0.45); MID = mix(B, WH, 0.25)
c = C(B)
# water: long slow hand-drawn currents, darker toward the bottom
for i in range(70):
    y0 = i * 8.8 + random.uniform(-2, 2); ph = random.uniform(0, 6); col = MID if i < 26 else (DB if i % 2 else mix(B, K, 0.25))
    c.line([(x, y0 + 4 * math.sin(x * 0.03 + ph) + 1.5 * math.sin(x * 0.11 + i)) for x in range(-5, 410, 6)], col, 0.6 if i < 26 else 0.9)
# bed: pebbles like a mosaic
for _ in range(260):
    x = random.uniform(-5, 405); y = 600 - abs(random.gauss(0, 20)) - 2 + 10 * math.sin(x * 0.02)
    r = random.uniform(3, 9)
    c.ell(x, y, r, r * random.uniform(0.5, 0.8), random.uniform(-.3, .3), random.choice([DB, DB, K, PLUM, mix(B, K, 0.3), DG, mix(OR, K, 0.5)]), K, 0.5)
    if random.random() < 0.3: c.line([(x - r * 0.5, y - r * 0.2), (x + r * 0.2, y - r * 0.35)], ICE, 0.5)
# ---- plants
def ribbon(x, h, w, col, rib, ph):
    L = [(x + 9 * math.sin(t * 5 + ph) * t - w * (1 - t ** 2), 600 - h * t) for t in [i / 40 for i in range(41)]]
    Rr = [(x + 9 * math.sin(t * 5 + ph) * t + w * (1 - t ** 2), 600 - h * t) for t in [i / 40 for i in range(41)]]
    c.poly(L + Rr[::-1], col, K, 0.5)
    c.line([((a[0] + b[0]) / 2, a[1]) for a, b in zip(L, Rr)], rib, 0.6)
    for i in range(2, 38, 2):
        m = ((L[i][0] + Rr[i][0]) / 2, L[i][1])
        c.line([L[i + 2], m, Rr[i + 2]], rib, 0.4)
def lollipop(x, h, col, head):
    pts = [(x + 6 * math.sin(t * 3 + x), 600 - h * t) for t in [i / 20 for i in range(21)]]
    c.taper(pts, 1.6, 0.9, col)
    for i in range(4, 20, 3):
        s = 1 if (i // 3) % 2 else -1; px, py = pts[i]; L = h * 0.16
        q = [(px + s * L * u, py - L * 0.9 * u * u) for u in [k / 8 for k in range(9)]]
        c.taper(q, 1.0, 0.6, col); kx, ky = q[-1]
        if head == 0: c.circ(kx, ky, 4.2, R, K, 0.5); c.circ(kx, ky, 1.5, Y)
        elif head == 1: c.poly([(kx - 4, ky + 2), (kx, ky - 6), (kx + 4, ky + 2)], Y, K, 0.5)
        else:
            c.line([(kx + 5 * math.cos(a) * a / 9, ky + 5 * math.sin(a) * a / 9) for a in [k * 0.4 for k in range(24)]], WH, 0.8)
    kx, ky = pts[-1]; c.circ(kx, ky, 6, [R, Y, WH][head], K, 0.6); c.circ(kx, ky, 2.4, K)
def coral(x, y, a, L, d, col):
    if d == 0 or L < 3:
        c.circ(x, y, 1.6, WH if col == R else Y); return
    x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
    c.line([(x, y), (x2, y2)], K, d * 0.9 + 1.4); c.line([(x, y), (x2, y2)], col, d * 0.9 + 0.5)
    for da in (-0.5, 0.45) if d % 2 else (-0.3, 0.6): coral(x2, y2, a + da + random.uniform(-.15, .15), L * 0.74, d - 1, col)
def pads(x, y, r):                                                  # floating leaves seen from below, with a stalk
    c.line([(x + 4 * math.sin(t * 6), y + (600 - y) * t) for t in [i / 30 for i in range(31)]], DG, 1.0)
    c.ell(x, y, r, r * 0.42, 0, G, K, 0.6)
    for k in range(9): c.line([(x, y), (x + r * 0.9 * math.cos(math.pi * k / 8), y - r * 0.36 * math.sin(math.pi * k / 8))], LG, 0.5)
for x, h, w, col, rib in ((22, 330, 9, DG, LG), (70, 210, 7, G, Y), (372, 380, 10, DG, LG), (330, 190, 7, TEAL, ICE), (196, 150, 6, G, LG), (392, 240, 6, G, Y), (-2, 200, 7, TEAL, ICE)):
    ribbon(x, h * 1.1, w * 1.7, col, rib, x * 0.1)
coral(128, 592, -1.45, 46, 6, R); coral(270, 594, -1.7, 40, 6, OR); coral(238, 596, -1.2, 26, 5, PINK)
lollipop(50, 150, LG, 0); lollipop(300, 230, LG, 1); lollipop(160, 108, ICE, 2); lollipop(352, 120, LG, 0)
pads(60, 14, 44); pads(170, 8, 30); pads(310, 20, 52); pads(380, 5, 26)
# ---- fish: one body rule, many skins
def fish(x, y, L, ang, shape, skin, body, mark, fin, flip=1):
    ca, sa = math.cos(ang), math.sin(ang)
    def P(u, v): return (x + flip * u * ca - v * sa, y + flip * u * sa + v * ca)
    hh = L * {"lens": 0.2, "deep": 0.36, "eel": 0.1, "tear": 0.26}[shape]
    def wd(t):
        if shape == "eel": return hh * math.sin(math.pi * (0.12 + 0.8 * t)) ** 0.5 * (1.1 - t * 0.5)
        if shape == "tear": return hh * math.sin(math.pi * t ** 0.5) ** 0.8 * (1 - 0.25 * t)
        return hh * math.sin(math.pi * (0.04 + 0.92 * t) ** 0.72) ** 0.85
    def U(t): return L * (0.5 - t)                                  # t=0 nose, 1 tail root
    def V(t): return (L * 0.07 * math.sin(t * 9) * t if shape == "eel" else 0)
    ts = [i / 40 for i in range(41)]
    top = [P(U(t), V(t) - wd(t)) for t in ts]; bot = [P(U(t), V(t) + wd(t)) for t in ts]
    # tail, fins behind the body
    tl = L * 0.24; tw = max(hh * 0.9, L * 0.1)
    c.poly([P(U(1) + 2, V(1)), P(U(1) - tl, V(1) - tw), P(U(1) - tl * 0.55, V(1)), P(U(1) - tl, V(1) + tw)], fin, K, 0.6)
    for k in range(-3, 4): c.line([P(U(1), V(1)), P(U(1) - tl * 0.85, V(1) + k * tw * 0.25)], K, 0.4)
    if shape != "eel":
        c.poly([P(U(0.3), -wd(0.3) + 1), P(U(0.42), -wd(0.4) - hh * 0.55), P(U(0.72), -wd(0.72) - hh * 0.3), P(U(0.78), -wd(0.78) + 1)], fin, K, 0.6)
        c.poly([P(U(0.5), wd(0.5) - 1), P(U(0.62), wd(0.6) + hh * 0.45), P(U(0.72), wd(0.72) - 1)], fin, K, 0.6)
    c.poly(top + bot[::-1], body, K, 0.8)
    if skin == "bands":
        for i in range(10, 38, 6): c.poly(top[i:i + 4] + bot[i:i + 4][::-1], mark)
    elif skin == "stripes":
        for f in (-0.6, -0.2, 0.2, 0.6): c.line([P(U(t), V(t) + f * wd(t)) for t in ts[9:39]], mark, max(0.8, hh * 0.09))
    elif skin == "scales":
        for i in range(10, 39, 2):
            t = ts[i]; n = max(1, int(wd(t) / 2.6))
            for k in range(-n, n + 1):
                v = (k + (i // 2 % 2) * 0.5) * 2.6
                if abs(v) < wd(t) - 1: c.line([P(U(t) - 2.2, V(t) + v - 1.5), P(U(t), V(t) + v), P(U(t) - 2.2, V(t) + v + 1.5)], mark, 0.6)
    elif skin == "check":
        for i in range(10, 38, 3):
            for kq in range(-3, 3):
                if (i // 3 + kq) % 2 == 0:
                    a0, a1 = kq / 3, (kq + 1) / 3
                    c.poly([P(U(ts[i]), V(ts[i]) + a0 * wd(ts[i])), P(U(ts[i + 3]), V(ts[i + 3]) + a0 * wd(ts[i + 3])), P(U(ts[i + 3]), V(ts[i + 3]) + a1 * wd(ts[i + 3])), P(U(ts[i]), V(ts[i]) + a1 * wd(ts[i]))], mark)
    elif skin == "dots":
        for i in range(11, 38, 3):
            for f in (-0.5, 0, 0.5) if i % 2 else (-0.25, 0.25): c.circ(*P(U(ts[i]), V(ts[i]) + f * wd(ts[i])), max(0.9, hh * 0.09), mark)
    c.line(top + bot[::-1] + [top[0]], K, 0.8)
    g = [P(U(0.2) + hh * 0.5 * math.cos(a), hh * 0.95 * math.sin(a) * wd(0.2) / hh) for a in [-1.3 + 2.6 * i / 10 for i in range(11)]]
    c.line(g, K, 0.7)                                              # gill
    e = max(1.6, hh * 0.22); c.circ(*P(U(0.1), -wd(0.1) * 0.25), e, WH, K, 0.5); c.circ(*P(U(0.1) + e * 0.2, -wd(0.1) * 0.25), e * 0.5, K)
    if L > 40:
        for k in range(3): c.circ(*P(U(0) + 6 + k * 5, -8 - k * 9), 1.5 + k * 0.7, None, ICE, 0.6)      # breath
FISH = [(120, 120, 120, 0.12, "deep", "bands", WH, R, R, 1), (292, 236, 150, -0.1, "lens", "scales", Y, OR, OR, -1),
        (96, 302, 96, 0.2, "tear", "check", ICE, K, WH, -1), (232, 392, 132, 0.05, "eel", "dots", G, Y, LG, 1),
        (318, 112, 64, 0.3, "lens", "stripes", PINK, R, WH, 1), (90, 432, 70, -0.2, "deep", "dots", OR, WH, Y, 1),
        (330, 330, 60, 0.1, "tear", "stripes", WH, B, ICE, 1), (212, 62, 54, -0.15, "lens", "bands", Y, K, Y, -1),
        (176, 222, 46, 0.35, "deep", "check", R, Y, OR, 1), (316, 470, 74, -0.05, "lens", "scales", TEAL, WH, G, -1),
        (56, 212, 40, -0.3, "tear", "dots", Y, R, R, 1), (192, 498, 44, 0.1, "deep", "stripes", PINK, PLUM, WH, -1)]
for f in FISH: fish(*f)
for sx, sy, d in ((250, 300, 1), (44, 520, -1), (150, 370, 1)):     # schools of fry
    for _ in range(16):
        x, y = random.gauss(sx, 22), random.gauss(sy, 9)
        c.ell(x, y, 3.6, 1.3, 0, WH); c.poly([(x - d * 3, y), (x - d * 6, y - 2), (x - d * 6, y + 2)], WH); c.circ(x + d * 2, y, 0.5, K)
for _ in range(60):
    x, y = random.uniform(0, 400), random.uniform(30, 560)
    c.circ(x, y, random.uniform(0.8, 2.4), None, random.choice([ICE, WH]), 0.5)
c.ell(344, 578, 16, 8, 0, mix(B, K, 0.3), K, 0.6); c.snail(342, 571, 8, Y, PINK, K, flip=-1)
c.save()
