"""Night: the translator at her desk, one candle, the Notes growing longer than the paper they annotate."""
import math, random
from common import *
random.seed(1852)
OR = mix(Y, R, 0.45); BR = mix(mix(R, Y, 0.4), K, 0.45); BUFF = mix(mix(Y, R, 0.2), WH, 0.6); DGR = mix(G, K, 0.35); NB = mix(B, K, 0.55)
c = C(mix(G, K, 0.25))
LX, LY_ = 252, 318                                            # the flame
# wallpaper: a small trellis with sprigs
for i in range(-20, 40):
    c.line([(i * 22, 0), (i * 22 + 380, 380)], DGR, 0.8); c.line([(i * 22, 0), (i * 22 - 380, 380)], DGR, 0.8)
for j in range(18):
    for i in range(20):
        x, y = i * 22 + (11 if j % 2 else 0), j * 22 + 11
        for a in range(4): c.ell(x + 3.2 * math.cos(a * 1.571), y + 3.2 * math.sin(a * 1.571), 2.6, 1.5, a * 1.571, Y if (i + j) % 3 else WH)
        c.circ(x, y, 1.3, R)
# bookcase
c.poly([(236, 0), (400, 0), (400, 372), (236, 372)], BR, K, 1.0)
for s in range(6):
    y1 = 58 + s * 60; x = 244
    c.poly([(242, y1 - 54), (400, y1 - 54), (400, y1), (242, y1)], mix(BR, K, 0.7))
    while x < 400:
        w = random.uniform(7, 15); h = random.uniform(36, 51); col = random.choice([R, B, G, OR, BUFF, mix(R, K, 0.4), mix(B, WH, 0.4), Y])
        lean = 0
        if random.random() < 0.08: lean = 5
        pts = [(x + lean, y1 - h), (x + w + lean, y1 - h), (x + w, y1), (x, y1)]
        c.poly(pts, col, K, 0.6)
        for f in (0.16, 0.24, 0.8): c.line([(x + lean * (1 - f) + 0.6, y1 - h * (1 - f)), (x + w + lean * (1 - f) - 0.6, y1 - h * (1 - f))], Y if col != Y else K, 0.8)
        if w > 11: c.poly([(x + lean * 0.6 + 2, y1 - h * 0.62), (x + w + lean * 0.6 - 2, y1 - h * 0.62), (x + w + lean * 0.5 - 2, y1 - h * 0.45), (x + lean * 0.5 + 2, y1 - h * 0.45)], K if col in (BUFF, Y) else BUFF)
        x += w + lean + 0.5
    c.poly([(236, y1), (400, y1), (400, y1 + 6), (236, y1 + 6)], BR, K, 0.6); c.line([(238, y1 + 1.2), (400, y1 + 1.2)], OR, 0.8)
# desk top, seen from a little above
c.poly([(0, 368), (400, 368), (400, 600), (0, 600)], BR)
for k in range(40):
    y = 372 + k * k * 0.16
    c.line([(0, y + 3 * math.sin(k)), (130, y + 2), (270, y - 2 + 3 * math.cos(k)), (400, y + 1)], mix(BR, K, 0.35) if k % 3 else mix(BR, Y, 0.35), 0.6)
c.line([(0, 368), (400, 368)], K, 1.4)
def quad(q, u, v):
    (a, b, cc, d_) = q
    top = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); bot = (d_[0] + (cc[0] - d_[0]) * u, d_[1] + (cc[1] - d_[1]) * u)
    return (top[0] + (bot[0] - top[0]) * v, top[1] + (bot[1] - top[1]) * v)
def sheet(q, table):
    c.poly(list(q), WH, K, 0.6)
    if table:
        for i in range(18):
            v = 0.1 + 0.84 * i / 17
            c.line([quad(q, 0.06, v), quad(q, 0.94, v)], K if i in (0, 1) else NB, 0.9 if i in (0, 1) else 0.45)
            for u in (0.14, 0.22, 0.34):
                if i > 1 and random.random() < 0.8: c.circ(*quad(q, u + random.uniform(-.02, .02), v - 0.022), 1.0, K)
            if i > 1:
                u0 = random.choice([0.42, 0.5, 0.58, 0.66]); u1 = u0 + random.choice([0.12, 0.2, 0.28])
                c.line([quad(q, u0, v - 0.022), quad(q, min(u1, 0.9), v - 0.022)], R if i % 4 == 0 else K, 1.1)
        for u in (0.06, 0.1, 0.28, 0.4, 0.94): c.line([quad(q, u, 0.1), quad(q, u, 0.94)], NB, 0.45)
    else:
        for i in range(22):
            v = 0.08 + 0.86 * i / 21
            c.line([quad(q, 0.08, v), quad(q, random.uniform(0.6, 0.93), v)], K, 0.6)
sheet(((300, 392), (392, 398), (400, 470), (296, 452)), False)
sheet(((20, 380), (120, 376), (112, 440), (0, 446)), False)
sheet(((150, 420), (318, 410), (352, 548), (132, 566)), True)                       # the big table
# a stack of punched cards, the top one the day's motif
for k in range(7): c.poly([(318 - k, 506 - k * 2.2), (396 - k, 498 - k * 2.2), (402 - k, 530 - k * 2.2), (324 - k, 540 - k * 2.2)], BUFF, K, 0.6)
card(c, 354, 503, 76, -0.1, WH, K, K, R)
# brass model: two wheels on a stand
for gx, gy, gr, n in ((196, 348, 24, 20), (164, 326, 14, 12)):
    pts = []
    for k in range(n * 2):
        a = k * math.pi / n; rr = gr + (2.2 if k % 2 else -1.2)
        pts += [(gx + rr * math.cos(a - 0.06), gy + rr * math.sin(a - 0.06)), (gx + rr * math.cos(a + math.pi / n - 0.2), gy + rr * math.sin(a + math.pi / n - 0.2))]
    c.poly(pts, Y, K, 0.6); c.circ(gx, gy, gr * 0.7, OR, K, 0.5); c.circ(gx, gy, gr * 0.52, Y)
    for k in range(5): c.line([(gx, gy), (gx + gr * 0.7 * math.cos(k * 1.2566), gy + gr * 0.7 * math.sin(k * 1.2566))], K, 1.3)
    c.circ(gx, gy, 3, K)
c.poly([(150, 380), (222, 380), (214, 368), (200, 366), (196, 348), (192, 366), (158, 368)], mix(BR, K, 0.5), K, 0.6)
# inkwell, cup, books
c.poly([(324, 368), (350, 368), (346, 390), (328, 390)], NB, K, 0.7); c.ell(337, 368, 13, 4, 0, K); c.line([(328, 373), (330, 387)], WH, 1.0)
c.poly([(52, 452), (86, 452), (82, 478), (56, 478)], WH, K, 0.7); c.ell(69, 452, 17, 5, 0, mix(R, K, 0.6), K, 0.6); c.ell(69, 480, 25, 6, 0, WH, K, 0.6)
for k in range(5): c.line([(56 + k * 6, 460), (58 + k * 6, 474)], B, 0.9)
# candle and chamberstick
c.ell(252, 398, 30, 8, 0, OR, K, 0.7); c.ell(252, 395, 22, 5.5, 0, Y, K, 0.5)
c.poly([(244, 394), (260, 394), (259, 336), (245, 336)], WH, K, 0.6); c.line([(256, 392), (256, 340)], BUFF, 2.5)
c.poly([(245, 336), (247, 352), (249, 338)], WH, K, 0.4); c.line([(252, 336), (252, 329)], K, 0.9)
# ---- light: everything so far is lit by the flame alone
a = np.asarray(c.im, np.float32)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / S
dist = np.hypot(xx - LX, (yy - LY_) * 1.12)
L = np.clip(0.035 + 1.3 / (1 + (dist / 70) ** 2.3), 0, 1.0)
L = np.where(yy < 368, L * 0.75, np.clip(0.04 + 1.5 / (1 + (dist / 118) ** 2.2), 0, 1))    # the desk catches more than the wall
glow = np.exp(-(dist / 26) ** 2)[..., None] * np.array(Y, np.float32) * 0.9
c.im = Image.fromarray(np.clip(a * L[..., None] + glow, 0, 255).astype(np.uint8)); c.d = ImageDraw.Draw(c.im)
# ---- window: its own light
WX0, WY0, WX1, WY1 = 34, 36, 196, 286
c.poly([(WX0 - 8, WY0 - 8), (WX1 + 8, WY0 - 8), (WX1 + 8, WY1 + 10), (WX0 - 8, WY1 + 10)], K)
for i in range(60):
    y = WY0 + (WY1 - WY0) * i / 60
    c.poly([(WX0, y), (WX1, y), (WX1, y + 4.4), (WX0, y + 4.4)], mix(mix(B, K, 0.72), mix(B, K, 0.2), (i / 60) ** 2))
for _ in range(150):
    x, y = random.uniform(WX0, WX1), random.uniform(WY0, WY1 - 60)
    c.circ(x, y, random.choice([0.4, 0.5, 0.5, 0.8, 1.1]), random.choice([WH, WH, mix(B, WH, 0.6)]))
c.circ(150, 92, 17, WH); c.circ(158, 87, 15.5, mix(B, K, 0.7))                              # a waning crescent
rf = [(WX0, 262), (58, 240), (80, 258), (80, 232), (88, 232), (88, 250), (112, 226), (140, 252), (150, 252), (150, 228), (158, 228), (158, 246), (176, 236), (WX1, 254), (WX1, WY1), (WX0, WY1)]
c.poly(rf, K)
for x, y in ((66, 262), (118, 250), (124, 250), (170, 262)): c.poly([(x, y), (x + 4, y), (x + 4, y + 6), (x, y + 6)], Y)
for (x, y) in ((84, 232), (154, 228)):
    for k in range(9): c.circ(x + 2 * k + 3 * math.sin(k), y - 5 - k * 5, 1.5 + k * 0.4, mix(B, K, 0.35))
for k in range(1, 3): c.line([(WX0 + (WX1 - WX0) * k / 3, WY0), (WX0 + (WX1 - WX0) * k / 3, WY1)], K, 4.5); c.line([(WX0 + (WX1 - WX0) * k / 3 + 1.6, WY0), (WX0 + (WX1 - WX0) * k / 3 + 1.6, WY1)], NB, 0.9)
for k in range(1, 4): c.line([(WX0, WY0 + (WY1 - WY0) * k / 4), (WX1, WY0 + (WY1 - WY0) * k / 4)], K, 4.5); c.line([(WX0, WY0 + (WY1 - WY0) * k / 4 + 1.8), (WX1, WY0 + (WY1 - WY0) * k / 4 + 1.8)], NB, 0.9)
c.line([(WX1 + 7, WY0 - 6), (WX1 + 7, WY1 + 8)], OR, 1.2); c.line([(WX0 - 8, WY1 + 9), (WX1 + 8, WY1 + 9)], BR, 1.6)
# ---- the flame
c.poly([(252, 300), (257, 316), (256, 326), (252, 330), (248, 326), (247, 316)], Y); c.poly([(252, 308), (255, 319), (252, 328), (249, 319)], WH)
c.ell(252, 327, 2.2, 3, 0, B)
# ---- the writer, from behind: dark against the page, rim-lit on the candle side
T = [i / 20 for i in range(21)]
body = [(-10, 600), (-6, 540), (30, 512), (64, 505), (78, 488), (72, 470)] + [(100 + 36 * math.cos(a), 440 + 40 * math.sin(a)) for a in [2.6 + 4.6 * t for t in T]] + [(124, 488), (128, 505), (168, 516), (198, 540), (226, 520), (246, 500), (254, 506), (240, 530), (214, 566), (196, 580), (180, 600)]
c.poly(body, K)
for k in range(4): c.circ(64 - k * 1.5, 452 + k * 9, 9 - k, K)                          # ringlets
c.circ(96, 398, 15, K); c.line([(84, 404), (108, 404)], R, 1.4)                         # the knot of hair, a ribbon
rim = [(100 + 36 * math.cos(a), 440 + 40 * math.sin(a)) for a in [-1.1 + 1.9 * t for t in T]]
c.line(rim, OR, 1.3); c.line([(128, 505), (168, 516), (198, 540), (226, 520), (246, 500)], OR, 1.3)
c.line([(106, 398 - 14), (110, 393), (111, 400)], OR, 1.0)
for k in range(7): c.line([(140 + k * 9, 524 + k * 5), (132 + k * 9, 600)], mix(B, K, 0.5), 0.8)          # folds of the sleeve
# the quill
c.line([(250, 503), (300, 440)], WH, 1.0)
c.poly([(262, 488), (276, 462), (300, 440), (292, 468), (272, 492)], WH, K, 0.4)
for k in range(7): c.line([(266 + k * 4.5, 486 - k * 6), (272 + k * 4.5, 474 - k * 6.6)], K, 0.4)
c.line([(250, 503), (247, 509)], K, 1.2)
c.save()
