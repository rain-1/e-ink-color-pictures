"""Morning: a robin in the holly and the ivy, first thing, with the snow still on every leaf."""
import math, random
from common import *
random.seed(25)
ICE = mix(B, WH, 0.8); SH = mix(B, WH, 0.5); DB = mix(B, K, 0.4); DG = mix(G, K, 0.55); MG = mix(G, K, 0.25); LG = mix(G, Y, 0.45)
OL = mix(G, Y, 0.25); BRN = mix(mix(R, Y, 0.4), K, 0.55); DBR = mix(R, K, 0.65); OR = mix(R, Y, 0.32); BUF = mix(Y, WH, 0.5); DR = mix(R, K, 0.35)
c = C(B)
# far twigs, pale against the blue, and a low sun's worth of light
for k in range(26):
    x, y = random.uniform(-20, 420), random.uniform(-20, 620); a = random.uniform(0, 6.28)
    for j in range(3):
        pts = [(x + t * 90 * math.cos(a + j * 0.5) + 8 * math.sin(t * 5 + k), y + t * 90 * math.sin(a + j * 0.5)) for t in [i / 8 for i in range(9)]]
        c.taper(pts, 1.6, 0.4, DB if k % 2 else mix(B, WH, 0.25))
def branch(pts, w0, w1):
    c.taper(pts, w0 + 1.2, w1 + 1, K); c.taper(pts, w0, w1, BRN)
    c.taper([(x - w0 * 0.2, y - w0 * 0.25) for x, y in pts], w0 * 0.3, w1 * 0.3, mix(BRN, BUF, 0.5))
    for i in range(0, len(pts) - 1, 2): c.line([(pts[i][0], pts[i][1] + w0 * 0.2), (pts[i][0] + 3, pts[i][1] + w0 * 0.35)], K, 0.4)
def snowcap(pts, w):
    """snow lying along the top of a run of points"""
    top = [(x, y - w * 0.5 - (2.4 + 1.6 * math.sin(i * 1.3)) * w * 0.3) for i, (x, y) in enumerate(pts)]
    c.poly(top + [(x, y - w * 0.15) for x, y in reversed(pts)], WH, K, 0.4)
    c.line([(x, y - w * 0.28) for x, y in pts[1:-1]], SH, 0.5)
def holly(x, y, L, ang, snow=False):
    ca, sa = math.cos(ang), math.sin(ang); P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    n = 4; edge = []
    for side in (1, -1):
        seq = []
        for k in range(n):
            t0, t1 = k / n, (k + 1) / n; wv = L * 0.3 * math.sin(math.pi * (t0 + t1) / 2) ** 0.6
            for i in range(6):                                # concave scallop between two spines
                t = t0 + (t1 - t0) * i / 6; seq.append(P(L * (0.04 + 0.92 * t), side * wv * (0.5 + 0.5 * abs(1 - 2 * i / 6) ** 1.6)))
            seq.append(P(L * (0.04 + 0.92 * t1) + (0 if k == n - 1 else L * 0.02), side * (0 if k == n - 1 else L * 0.3 * math.sin(math.pi * t1) ** 0.6 * 1.25)))
        edge += seq if side == 1 else seq[::-1]
    dark = random.random() < 0.5
    c.poly(edge, DG if dark else MG, K, 0.6)
    c.poly([P(L * 0.1, 0)] + [P(L * (0.04 + 0.92 * (k + 0.5) / n), -L * 0.17) for k in range(n)] + [P(L * 0.95, 0)], G if dark else mix(G, LG, 0.4))      # the lit half
    c.line([P(0, 0), P(L, 0)], LG, 0.9)
    for k in range(1, n):
        for s_ in (1, -1): c.line([P(L * (k / n - 0.1), 0), P(L * (0.04 + 0.92 * k / n), s_ * L * 0.3 * math.sin(math.pi * k / n) ** 0.6 * 1.1)], LG, 0.5)
    c.line([P(L * 0.2, -L * 0.1), P(L * 0.45, -L * 0.14), P(L * 0.7, -L * 0.1)], WH, 0.8)                    # gloss
    if snow: snowcap([P(L * t, -L * 0.05 * math.sin(math.pi * t)) for t in [0.15 + i * 0.7 / 6 for i in range(7)]] if abs(math.sin(ang)) < 0.75 else [P(L * 0.3, 0), P(L * 0.5, 0)], L * 0.16)
def ivy(x, y, r, ang):
    ca, sa = math.cos(ang), math.sin(ang); P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    prof = [(-.2, 0), (-.45, .5), (-.1, .95), (.3, .55), (.55, .8), (.6, .4), (1.15, 0), (.6, -.4), (.55, -.8), (.3, -.55), (-.1, -.95), (-.45, -.5)]
    c.poly([P(u * r, v * r) for u, v in prof], OL, K, 0.55)
    for u, v in ((1.1, 0), (.5, .7), (.5, -.7), (-.1, .85), (-.1, -.85)): c.line([P(-.15 * r, 0), P(u * r * .92, v * r * .92)], WH, 0.55)
    c.line([P(-.2 * r, 0), P(-.75 * r, 0)], BRN, 0.9)
def berries(x, y, n, r=4.6):
    for k in range(n):
        a = k * 2.4; d = r * 1.05 * math.sqrt(k); bx, by = x + d * math.cos(a), y + d * math.sin(a) * 0.9
        c.circ(bx, by, r, R, K, 0.55); c.circ(bx + r * 0.3, by + r * 0.3, r * 0.5, DR); c.circ(bx - r * 0.3, by - r * 0.35, r * 0.26, WH); c.circ(bx + r * 0.5, by + r * 0.55, 0.6, K)
# three holly boughs crossing the frame, ivy climbing the left edge
BOUGHS = [([(-10, 96), (60, 110), (130, 96), (200, 112), (270, 92), (340, 104), (410, 84)], 6.5, 4),
          ([(410, 452), (340, 440), (270, 452), (200, 436), (130, 448), (60, 428), (-10, 440)], 8, 5),
          ([(-10, 318), (40, 306), (90, 312), (150, 296), (210, 304), (272, 286), (330, 292), (410, 262)], 9.5, 6)]
def smooth(p, n=6):
    out = []
    for i in range(len(p) - 1):
        a, b = p[i], p[i + 1]; m0 = p[i - 1] if i else a; m1 = p[i + 2] if i + 2 < len(p) else b
        for j in range(n):
            t = j / n; out.append((0.5 * (2 * a[0] + (b[0] - m0[0]) * t + (2 * m0[0] - 5 * a[0] + 4 * b[0] - m1[0]) * t * t + (3 * a[0] - m0[0] - 3 * b[0] + m1[0]) * t ** 3),
                                   0.5 * (2 * a[1] + (b[1] - m0[1]) * t + (2 * m0[1] - 5 * a[1] + 4 * b[1] - m1[1]) * t * t + (3 * a[1] - m0[1] - 3 * b[1] + m1[1]) * t ** 3)))
    return out + [p[-1]]
vine = smooth([(34, 610), (18, 520), (46, 440), (22, 350), (52, 262), (26, 180), (50, 90), (30, -10)], 8)
c.taper(vine, 4.5, 3, K); c.taper(vine, 3, 1.8, DBR)
for i in range(2, len(vine) - 1, 2):
    x, y = vine[i]; s_ = 1 if (i // 2) % 2 else -1
    c.line([(x, y), (x + s_ * 5, y - 2)], K, 0.5); ivy(x + s_ * 24, y - 6 + random.uniform(-4, 4), random.uniform(13, 18), (0 if s_ > 0 else math.pi) + random.uniform(-.5, .5))
for bi, (ctrl, w0, w1) in enumerate(BOUGHS):
    pts = smooth(ctrl); d = 1 if ctrl[-1][0] > ctrl[0][0] else -1
    for i in range(3, len(pts) - 2, 3):                        # leaves behind the wood: alternate, twisting
        x, y = pts[i]; up = (i // 3) % 2
        for rep in range(2):
            ang = (-1 if up else 1) * random.uniform(0.6, 1.3) + (0 if d > 0 else math.pi) + rep * (1.2 if up else -1.2) * random.choice([-1, 1]) * 0.6
            holly(x, y, random.uniform(48, 66), ang, snow=random.random() < 0.55)
    branch(pts, w0, w1); snowcap(pts[2:-2:1], w0 * 0.9)
    for i in range(5, len(pts) - 3, 7): berries(pts[i][0] + random.uniform(-6, 6), pts[i][1] + 9 + random.uniform(0, 5), random.randint(4, 8))
# the robin, on the middle bough, feathers fluffed against the cold
rx, ry = 218, 296
c.line([(rx - 12, ry - 2), (rx - 14, ry - 22)], K, 2); c.line([(rx + 14, ry - 4), (rx + 12, ry - 24)], K, 2)
for fx in (rx - 12, rx + 14):
    for d in (-7, 0, 7): c.line([(fx, ry - 2), (fx + d, ry + 4)], K, 1.5)
c.poly([(rx - 44, ry - 76), (rx - 104, ry - 44), (rx - 110, ry - 30), (rx - 96, ry - 26), (rx - 36, ry - 46)], BRN, K, 0.7)          # tail
for k in range(4): c.line([(rx - 42 - k * 2, ry - 70 + k * 6), (rx - 104 + k * 2, ry - 40 + k * 4)], DBR, 0.6)
body = [(rx + 2 + 62 * math.cos(t) * (1 + 0.04 * math.sin(9 * t)), ry - 68 + 52 * math.sin(t) * (1 + 0.04 * math.sin(9 * t))) for t in [i * 6.283 / 60 for i in range(60)]]
c.poly(body, BRN, K, 0.8)
c.ell(rx + 8, ry - 44, 46, 26, -0.1, WH)                                                                   # belly
c.ell(rx - 20, ry - 58, 30, 22, 0.2, mix(B, WH, 0.6))                                                      # grey flank
c.ell(rx + 34, ry - 86, 36, 36, 0, OR); c.ell(rx + 22, ry - 66, 34, 26, -0.3, OR)                         # the breast
c.circ(rx + 42, ry - 118, 30, BRN, K, 0.8); c.ell(rx + 50, ry - 106, 24, 24, 0, OR); c.ell(rx + 40, ry - 84, 34, 22, -0.2, OR)
c.line([(rx + 42 + 30 * math.cos(t), ry - 118 + 30 * math.sin(t)) for t in [2.4 + i * 0.2 for i in range(17)]], K, 0.8)
wing = [(rx - 42, ry - 96), (rx + 2, ry - 100), (rx + 14, ry - 80), (rx - 10, ry - 52), (rx - 70, ry - 36), (rx - 60, ry - 66)]
c.poly(smooth(wing + [wing[0]], 5), DBR, K, 0.7)
for k in range(6):
    c.line(bez((rx - 36 + k * 7, ry - 94), (rx - 30 + k * 6, ry - 70), (rx - 64 + k * 9, ry - 40 + k * 1.5), 8), K if k % 2 else BRN, 0.7)
for k in range(5): c.line(bez((rx - 30 + k * 8, ry - 96), (rx - 26 + k * 8, ry - 88), (rx - 32 + k * 8, ry - 82), 4), BUF, 0.7)                   # wing bar
for _ in range(90):                                                                                        # breast and belly feather ticks
    a, r = random.uniform(0, 6.28), random.uniform(0, 1) ** 0.5; fx, fy = rx + 30 + 34 * r * math.cos(a), ry - 78 + 34 * r * math.sin(a)
    c.line([(fx, fy), (fx - 2, fy + 3.5)], mix(R, K, 0.15) if fy < ry - 58 else SH, 0.5)
for _ in range(40): fx, fy = random.uniform(rx - 26, rx + 44), random.uniform(ry - 46, ry - 24); c.line([(fx, fy), (fx - 1.5, fy + 3)], SH, 0.5)
c.poly([(rx + 69, ry - 126), (rx + 92, ry - 117), (rx + 69, ry - 112)], K); c.line([(rx + 70, ry - 119), (rx + 88, ry - 117.5)], SH, 0.5)
c.circ(rx + 54, ry - 126, 5.6, K); c.circ(rx + 54, ry - 126, 6.4, None, BUF, 0.5); c.circ(rx + 55.8, ry - 128, 1.7, WH)
snowcap([(rx - 100 + i * 9, ry - 42 + i * 4.2) for i in range(5)], 5)
# foreground leaves and berries over the bough ends, then the snow still coming down
for x, y, L, a in ((330, 330, 70, 0.5), (60, 470, 72, 2.3), (120, 132, 60, 1.2), (300, 480, 74, 0.9), (370, 130, 62, 1.9), (150, 340, 60, 2.0)): holly(x, y, L, a, snow=True)
berries(322, 336, 9, 5.2); berries(70, 468, 8, 5.2); berries(292, 478, 7, 5); berries(128, 130, 6, 4.6)
for _ in range(330):
    x, y = random.uniform(0, 400), random.uniform(0, 600); r = random.choice([0.7, 1.0, 1.0, 1.4, 2.0])
    c.circ(x, y, r, WH)
    if r > 1.8:
        for a in range(3): c.line([(x - 4 * math.cos(a * 1.047), y - 4 * math.sin(a * 1.047)), (x + 4 * math.cos(a * 1.047), y + 4 * math.sin(a * 1.047))], WH, 0.5)
c.poly([(0, 600)] + [(x, 578 - 10 * math.sin(x * 0.02) - 5 * math.sin(x * 0.07)) for x in range(0, 401, 8)] + [(400, 600)], WH, K, 0.4)
for x in range(6, 400, 9): c.line([(x, 592 - 6 * math.sin(x * 0.02)), (x + 5, 591 - 6 * math.sin(x * 0.02))], SH, 0.5)
c.save()
