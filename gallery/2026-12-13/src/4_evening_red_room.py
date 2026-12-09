"""Evening: a red room after dark — tiled stove, paper star and candle arch in the window, rag rug, the cat, the clock at six."""
import math, random
from common import *
random.seed(1800)
DR = mix(R, K, 0.3); BR = mix(R, K, 0.62); WOOD = mix(mix(Y, R, 0.5), K, 0.35); OR = mix(Y, R, 0.45); ICE = mix(B, WH, 0.55); PALE = mix(B, WH, 0.8)
DB = mix(B, K, 0.5); DG = mix(G, K, 0.5); CREAM = mix(Y, WH, 0.6); BRASS = mix(Y, R, 0.2); SKY = mix(B, K, 0.3)
c = C(R)
FL = 412                                                             # floor line
# ---- wallpaper: a trellis with small flowers
for i in range(-30, 40):
    c.line([(i * 20, 0), (i * 20 + 240, FL)], DR, 0.6); c.line([(i * 20, 0), (i * 20 - 240, FL)], DR, 0.6)
for j in range(0, 25):
    for i in range(0, 22):
        x, y = i * 20 + (10 if j % 2 else 0), j * 17.2
        if j % 2 == 0:
            for a in range(5): c.circ(x + 2.6 * math.cos(a * 1.257), y + 2.6 * math.sin(a * 1.257), 1.3, CREAM)
            c.circ(x, y, 1.1, Y)
        else: c.ell(x - 2.4, y, 2.6, 1.1, 0.6, DG); c.ell(x + 2.4, y, 2.6, 1.1, -0.6, DG)
# ---- ceiling beam with a spruce garland; plate rail
c.rect(0, 0, 400, 16, BR, K, 0.7); c.line([(0, 5), (400, 5)], WOOD, 0.6)
for i in range(6):
    x0, x1 = i * 80 - 20, i * 80 + 60
    for k in range(60):
        t = k / 59; x = x0 + (x1 - x0) * t; y = 16 + 17 * math.sin(math.pi * t); a = random.uniform(0, 6.28)
        c.line([(x, y), (x + 6 * math.cos(a), y + 6 * math.sin(a))], random.choice([G, G, DG, mix(G, Y, 0.3)]), 0.9)
    c.poly([(x0 - 6, 12), (x0, 18), (x0 - 6, 24), (x0, 21), (x0 + 6, 24), (x0, 18), (x0 + 6, 12)], WH, K, 0.4); c.circ(x0 + 40, 35, 2.6, Y, K, 0.4)
# ---- the window: night outside
WX0, WX1, WY0, WY1 = 128, 272, 70, 304
c.rect(WX0, WY0, WX1, WY1, B)
c.poly([(WX0, WY1), (WX0, 246), (170, 236), (220, 244), (WX1, 232), (WX1, WY1)], ICE)
for _ in range(60): c.circ(random.uniform(WX0, WX1), random.uniform(WY0, 236), random.choice([0.5, 0.7, 1.0]), WH)
c.line([(240, 96), (262, 110)], WH, 0.9); c.line([(226, 87), (240, 96)], ICE, 0.5)                                # one Geminid, early
hx = 222; c.rect(hx, 214, hx + 40, 240, DR, K, 0.5); c.poly([(hx - 4, 214), (hx + 20, 198), (hx + 44, 214)], WH, K, 0.5)
for wx in (hx + 6, hx + 24): c.rect(wx, 221, wx + 9, 232, Y, K, 0.4)
for i in range(5):
    yt = 150 + i * 17; w = 8 + i * 5; c.poly([(160, yt - 8), (160 + w, yt + 14), (160 - w, yt + 14)], DG, K, 0.4); c.poly([(160, yt - 8), (160 + w * 0.7, yt + 8), (160 - w * 0.5, yt + 6)], WH)
for _ in range(50): c.circ(random.uniform(WX0, WX1), random.uniform(WY0, WY1), 0.9, WH)                            # snow falling
c.rect(WX0 - 7, WY0 - 7, WX1 + 7, WY1 + 7, None, K, 8.4); c.rect(WX0 - 6, WY0 - 6, WX1 + 6, WY1 + 6, None, WH, 6.2)
c.line([(200, WY0), (200, WY1)], K, 5); c.line([(200, WY0), (200, WY1)], WH, 3.4)
for y in (WY0 + 78, WY0 + 156): c.line([(WX0, y), (WX1, y)], K, 4.4); c.line([(WX0, y), (WX1, y)], WH, 3.0)
# paper star hanging in the window
sx, sy = 200, 128
c.glow(sx, sy, 62, Y, 0.75); c.line([(sx, WY0), (sx, sy - 30)], K, 0.6)
pts = [(sx + (34 if i % 2 == 0 else 15) * math.sin(i * math.pi / 7), sy - (34 if i % 2 == 0 else 15) * math.cos(i * math.pi / 7)) for i in range(14)]
c.poly(pts, CREAM, R, 1.4)
for i in range(7):
    a = i * 2 * math.pi / 7; c.line([(sx, sy), pts[2 * i]], OR, 0.6)
    for r in (12, 19, 25): c.circ(sx + r * math.sin(a), sy - r * math.cos(a), 1.5 - r * 0.025, R)
c.circ(sx, sy, 6, Y, R, 0.8); c.circ(sx, sy, 2.2, WH)
# curtains: valance and tied-back drapes
c.rect(WX0 - 16, WY0 - 18, WX1 + 16, WY0 - 12, BRASS, K, 0.6)
c.poly([(WX0 - 14, WY0 - 12), (WX1 + 14, WY0 - 12), (WX1 + 14, WY0 + 12)] + [(WX1 + 14 - i * 8.6 - 4.3, WY0 + (18 if i % 2 == 0 else 12)) for i in range(20)] + [(WX0 - 14, WY0 + 12)], WH, K, 0.6)
for i in range(21): c.line([(WX0 - 14 + i * 8.6, WY0 - 11), (WX0 - 14 + i * 8.6, WY0 + 12)], ICE, 0.5)
c.line([(WX0 - 14, WY0 + 5), (WX1 + 14, WY0 + 5)], R, 1.6); c.dash([(WX0 - 14, WY0 + 1), (WX1 + 14, WY0 + 1)], R, 0.8, 2, 2)
for sg, x0 in ((1, WX0 - 14), (-1, WX1 + 14)):
    pts = [(x0, WY0 + 12), (x0 + sg * 30, WY0 + 12), (x0 + sg * 26, 180), (x0 + sg * 8, 232), (x0 + sg * 16, 300), (x0, 300)]
    c.poly(pts, WH, K, 0.6)
    for k in range(1, 5): c.line([(x0 + sg * k * 6, WY0 + 14), (x0 + sg * k * 5, 180), (x0 + sg * (2 + k * 1.4), 232), (x0 + sg * k * 3.2, 298)], ICE, 0.6)
    c.line([(x0, 230), (x0 + sg * 9, 233)], R, 3.2); c.circ(x0 + sg * 9, 233, 2.6, R, K, 0.4)
# sill: hyacinth, candle arch, the day's lantern
c.rect(WX0 - 18, WY1 + 6, WX1 + 18, WY1 + 14, WH, K, 0.7)
c.glow(200, 282, 46, Y, 0.7)
for i in range(-3, 4):
    x = 200 + i * 12; top = 286 - (3 - abs(i)) * 7
    c.rect(x - 4, top + 9, x + 4, WY1 + 6, R, K, 0.5); c.rect(x - 1.3, top, x + 1.3, top + 9, WH, K, 0.3)
    c.ell(x, top - 3, 1.5, 3.2, 0, OR); c.ell(x, top - 2.4, 0.8, 1.9, 0, Y)
c.rect(154, WY1 + 2, 246, WY1 + 6, R, K, 0.5)
px = 142
c.poly([(px - 8, WY1 - 6), (px + 8, WY1 - 6), (px + 6, WY1 + 6), (px - 6, WY1 + 6)], OR, K, 0.6)
for a in (-0.5, -0.2, 0.2, 0.5): c.taper([(px, WY1 - 6), (px + 26 * math.sin(a) * 0.6, WY1 - 20), (px + 30 * math.sin(a), WY1 - 34)], 2.4, 0.8, G)
for k in range(12): c.circ(px + 3.6 * math.cos(k * 2.4), WY1 - 30 - k * 1.6, 2.2, mix(R, WH, 0.55), K, 0.3)
c.lantern(258, WY1 + 6, 26, K)
# ---- tiled stove
TX0, TX1 = 12, 98
c.glow(54, 338, 90, Y, 0.55)
c.rect(TX0 - 4, FL - 14, TX1 + 4, FL + 4, PALE, K, 0.8)
c.rect(TX0, 52, TX1, FL - 14, WH, K, 0.8); c.rect(TX1 - 16, 53, TX1 - 0.6, FL - 14, PALE); c.rect(TX0 + 6, 53, TX0 + 10, FL - 14, WH)
for y in range(52, FL - 14, 26):
    c.line([(TX0, y), (TX1, y)], ICE, 0.7)
    for k, x in enumerate(range(TX0 + (11 if (y // 26) % 2 else 0), TX1, 22)): c.line([(x, y), (x, y + 26)], ICE, 0.6)
c.rect(TX0 - 5, 236, TX1 + 5, 246, WH, K, 0.7); c.line([(TX0 - 4, 243), (TX1 + 4, 243)], ICE, 0.8)                 # ledge
c.poly([(TX0 - 6, 52), (TX0 - 2, 38), (TX1 + 2, 38), (TX1 + 6, 52)], WH, K, 0.8)
for i in range(7): c.arc(TX0 + 5 + i * 12.6, 38, 6.3, math.pi, 2 * math.pi, K, 0.7); c.circ(TX0 + 5 + i * 12.6, 34, 1.5, B)
for i in range(6): c.circ(TX0 + 11.3 + i * 12.6, 45, 1.2, B)
c.circ(55, 150, 9, BRASS, K, 0.7); c.circ(55, 150, 5.5, OR, K, 0.4); c.circ(55, 150, 1.6, K)                         # damper
for ty in (92, 196):                                                                                                # painted tiles
    for a in range(6): c.ell(55 + 6 * math.cos(a * 1.047), ty + 6 * math.sin(a * 1.047), 4, 1.8, a * 1.047, B)
    c.circ(55, ty, 2, Y, B, 0.5)
c.rect(30, 296, 80, 368, K); c.rect(33, 299, 77, 365, mix(R, K, 0.8))
for i in range(22):                                                                                                 # the fire
    x = 37 + random.uniform(0, 36); h = random.uniform(16, 50); col = random.choice([Y, Y, OR, R, mix(Y, WH, 0.5)])
    c.poly([(x - 5, 364), (x - 2 + random.uniform(-2, 2), 364 - h * 0.5), (x + random.uniform(-3, 3), 364 - h), (x + 3, 364 - h * 0.4), (x + 5, 364)], col)
for x, a in ((44, 0.2), (58, -0.1), (68, 0.3)): c.line([(x - 10, 362 + a * 6), (x + 10, 362 - a * 6)], K, 4)
c.poly([(80, 296), (96, 290), (96, 374), (80, 368)], BRASS, K, 0.7); c.poly([(30, 296), (22, 288), (22, 372), (30, 368)], BRASS, K, 0.7)   # doors thrown open
for (x, y) in ((92, 332), (25, 330)): c.circ(x, y, 1.8, K)
# ---- Mora clock
kx = 334
c.rect(kx - 27, FL - 70, kx + 27, FL, PALE, K, 0.8); c.rect(kx - 21, FL - 62, kx + 21, FL - 10, None, B, 0.7)
body = [(kx + sg * (13 + 11 * math.sin(math.pi * t) ** 1.2), 210 + (FL - 70 - 210) * t) for sg, ts in ((-1, [i / 14 for i in range(15)]), (1, [i / 14 for i in range(14, -1, -1)])) for t in ts]
c.poly(body, PALE, K, 0.8); c.circ(kx, 290, 9, WH, K, 0.6); c.circ(kx, 290, 5, BRASS, K, 0.5); c.line([(kx, 212), (kx, 285)], K, 0.6)
c.circ(kx, 172, 41, PALE, K, 0.8); c.circ(kx, 172, 31, WH, K, 0.8); c.circ(kx, 172, 28.5, None, B, 0.5)
c.poly([(kx - 16, 136), (kx - 7, 124), (kx, 114), (kx + 7, 124), (kx + 16, 136)], PALE, K, 0.8); c.circ(kx, 116, 4.4, BRASS, K, 0.5)
for i in range(12):
    a = i * math.pi / 6; c.line([(kx + 23 * math.sin(a), 172 - 23 * math.cos(a)), (kx + 27.5 * math.sin(a), 172 - 27.5 * math.cos(a))], K, 1.5 if i % 3 == 0 else 0.7)
c.taper([(kx, 172), (kx, 189)], 2.6, 1.4, K); c.taper([(kx, 172), (kx + 1.5, 149)], 1.8, 0.8, K); c.circ(kx, 172, 2, R, K, 0.4)        # six o'clock
for yy, sc in ((FL - 36, 1.0), (250, 0.6)):                                                                          # painted flowers
    for a in range(6): c.ell(kx + 9 * sc * math.cos(a * 1.047), yy + 9 * sc * math.sin(a * 1.047), 6 * sc, 3 * sc, a * 1.047, R if a % 2 else B, K, 0.3)
    c.circ(kx, yy, 3.2 * sc, Y, K, 0.4)
    for sg in (-1, 1): c.ell(kx + sg * 15 * sc, yy + 9 * sc, 6 * sc, 2.2 * sc, sg * 0.6, G)
# small things on the wall
c.rect(372, 96, 400, 150, WOOD, K, 0.8); c.rect(376, 100, 400, 146, WH); c.poly([(380, 146), (388, 118), (396, 130), (400, 124), (400, 146)], B)
for (x, y) in ((108, 150), (290, 150)):                                                                              # brass sconces
    c.glow(x, y - 16, 26, Y, 0.7); c.poly([(x - 7, y + 4), (x + 7, y + 4), (x + 4, y + 16), (x - 4, y + 16)], BRASS, K, 0.5); c.circ(x, y + 22, 3.6, BRASS, K, 0.5)
    c.rect(x - 1.6, y - 12, x + 1.6, y + 4, WH, K, 0.4); c.ell(x, y - 16, 1.8, 3.8, 0, OR); c.ell(x, y - 15.2, 0.9, 2.2, 0, Y)
# ---- skirting, floor boards running to a vanishing point
c.rect(0, FL - 12, 400, FL, WH, K, 0.6)
c.rect(TX0 - 4, FL - 14, TX1 + 4, FL + 4, PALE, K, 0.8); c.rect(kx - 27, FL - 12, kx + 27, FL, PALE, K, 0.8)
c.rect(0, FL, 400, 600, WOOD)
VX, VY = 200, 250
def fx(xb, y): return VX + (xb - VX) * (y - VY) / (FL - VY)
for xb in range(-200, 601, 22):
    c.line([(xb, FL), (fx(xb, 600), 600)], BR, 0.9)
    for _ in range(3):
        y = random.uniform(FL + 4, 596); c.line([(fx(xb + 6, y), y), (fx(xb + 7, y + 16), y + 16)], mix(WOOD, K, 0.4), 0.45)
    y = random.uniform(FL + 6, 590); c.line([(fx(xb, y), y), (fx(xb + 22, y), y)], BR, 0.7)
c.line([(0, FL), (400, FL)], K, 1.0)
c.poly([(22, FL + 4), (90, FL + 4), (150, FL + 60), (40, FL + 74), (-5, FL + 50)], mix(Y, R, 0.3))                      # firelight on the boards
c.glow(64, FL + 34, 80, Y, 0.5)
# ---- rag rug, striped
N = 26; ys = [436 + 160 * (i / N) ** 1.25 for i in range(N + 1)]
cols = [R, WH, B, WH, Y, K, G, WH, R, R, WH, DB, Y, WH, G, K, R, WH, B, B, WH, Y, R, WH, G, K]
for i in range(N):
    y0, y1 = ys[i], ys[i + 1]
    c.poly([(fx(128, y0), y0), (fx(272, y0), y0), (fx(272, y1), y1), (fx(128, y1), y1)], cols[i])
    if cols[i] == WH:
        for k in range(int((fx(272, y0) - fx(128, y0)) / 5)): c.line([(fx(128, y0) + k * 5, y0), (fx(128, y0) + k * 5 + 2.4, y1)], ICE, 0.5)
c.line([(fx(128, ys[0]), ys[0]), (fx(128, ys[-1]), ys[-1])], K, 0.8); c.line([(fx(272, ys[0]), ys[0]), (fx(272, ys[-1]), ys[-1])], K, 0.8)
for k in range(46): x = fx(128, ys[0]) + k * (fx(272, ys[0]) - fx(128, ys[0])) / 45; c.line([(x, ys[0]), (x + random.uniform(-1, 1), ys[0] - 5)], WH, 0.6)
# ---- the cat, asleep in the warm
cx, cy = 176, 508
c.ell(cx + 4, cy + 12, 50, 12, 0, mix(K, R, 0.3))
c.ell(cx, cy, 46, 22, 0.05, K); c.circ(cx - 34, cy + 2, 17, K)
for sg in (-1, 1): c.poly([(cx - 34 + sg * 6, cy - 12), (cx - 34 + sg * 15, cy - 24), (cx - 34 + sg * 16, cy - 6)], K); c.poly([(cx - 34 + sg * 9, cy - 13), (cx - 34 + sg * 14, cy - 20), (cx - 34 + sg * 14, cy - 10)], mix(R, WH, 0.5))
c.arc(cx + 2, cy + 6, 44, 0.1, 2.9, K, 8, ry=16); c.arc(cx - 20, cy + 16, 12, 1.2, 3.4, WH, 3.0, ry=5)                      # tail wrapped round, white tip
for sg in (-1, 1): c.arc(cx - 34 + sg * 7, cy + 1, 4, 0.3, 2.8, Y, 1.0, ry=2.4)                                          # shut eyes
c.poly([(cx - 36, cy + 7), (cx - 32, cy + 7), (cx - 34, cy + 9.5)], mix(R, WH, 0.5))
for sg in (-1, 1):
    for k in (-1, 0, 1): c.line([(cx - 34 + sg * 5, cy + 9), (cx - 34 + sg * 22, cy + 8 + k * 4)], WH, 0.4)
for a in range(9): c.arc(cx + 4, cy - 2, 14 + a * 3.4, 3.7, 5.3, DB, 0.7, ry=8 + a * 1.4)                                 # sheen on the fur
c.poly([(cx - 8, cy + 14), (cx + 6, cy + 13), (cx + 4, cy + 20), (cx - 8, cy + 20)], WH, K, 0.4)                          # one white paw
# ---- basket of birch logs by the stove
bx, by = 104, 420
for i, (dx, dy) in enumerate(((-12, -26), (2, -28), (14, -24), (-5, -38), (9, -37))):
    c.circ(bx + dx, by + dy, 8, WH, K, 0.6); c.circ(bx + dx, by + dy, 5, CREAM, BR, 0.4); c.circ(bx + dx, by + dy, 2, OR); c.line([(bx + dx - 7, by + dy - 2), (bx + dx - 4, by + dy - 3)], K, 1.0)
c.poly([(bx - 24, by - 22), (bx + 26, by - 22), (bx + 20, by + 8), (bx - 18, by + 8)], mix(OR, K, 0.2), K, 0.7)
for k in range(5): c.line([(bx - 23 + k * 1.2, by - 16 + k * 5.4), (bx + 25 - k * 1.2, by - 16 + k * 5.4)], BR, 0.7)
for k in range(11): c.line([(bx - 22 + k * 4.6, by - 22), (bx - 17 + k * 3.7, by + 8)], BR, 0.5)
# ---- rocking chair with a striped cushion, yarn basket
def Q(u, v): return (312 + u + v * 0.18, 548 - v)
for u0, u1 in ((-44, 52), (-30, 66)):
    pts = [(312 + u0 + (u1 - u0) * t + (14 if u0 == -30 else 0) * 0, 560 + (10 if u0 == -30 else 0) - 16 * math.sin(math.pi * t) * -1 - 14) for t in [i / 16 for i in range(17)]]
    c.line(pts, K, 6); c.line(pts, B, 4)
def bar(p, q, w=5): c.line([p, q], K, w + 1.6); c.line([p, q], B, w); c.line([(p[0] - 1, p[1]), (q[0] - 1, q[1])], ICE, 0.8)
bar(Q(-30, 4), Q(-30, 62)); bar(Q(40, 4), Q(40, 62)); bar(Q(-16, -4), Q(-16, 150)); bar(Q(54, -4), Q(54, 150))
for u in (-2, 12, 26, 40): bar(Q(u, 70), Q(u, 140), 2.6)
bar(Q(-18, 146), Q(56, 146), 9); bar(Q(-18, 104), Q(56, 104), 3)
c.poly([Q(-34, 62), Q(42, 62), Q(58, 74), Q(-14, 74)], B, K, 0.8)
c.poly([Q(-30, 66), Q(40, 66), Q(54, 80), Q(-14, 80)], R, K, 0.7)                                                     # cushion
for k in range(1, 7): c.line([Q(-30 + k * 10, 66), Q(-14 + k * 9.8, 80)], WH if k % 2 else Y, 1.6)
bar(Q(-34, 94), Q(-8, 100), 4); bar(Q(42, 94), Q(62, 100), 4); bar(Q(-32, 62), Q(-32, 94), 3); bar(Q(42, 62), Q(42, 94), 3)
gx, gy = 372, 574
c.poly([(gx - 22, gy - 12), (gx + 24, gy - 12), (gx + 18, gy + 16), (gx - 16, gy + 16)], mix(OR, K, 0.2), K, 0.7)
for k in range(9): c.line([(gx - 20 + k * 5.4, gy - 12), (gx - 15 + k * 4.2, gy + 16)], BR, 0.5)
for dx, dy, col in ((-10, -16, R), (6, -19, WH), (16, -13, G)):
    c.circ(gx + dx, gy + dy, 9, col, K, 0.6)
    for a in range(5): c.arc(gx + dx, gy + dy, 9, a * 0.6, a * 0.6 + 2.4, mix(col, K, 0.35), 0.5, ry=3 + a * 1.2)
c.line([(gx - 10, gy - 22), (gx - 22, gy - 34), (gx - 34, gy - 26)], K, 0.6); c.line([(gx + 2, gy - 30), (gx - 26, gy - 8)], K, 0.8)   # needles
c.line([(gx - 10, gy - 16), (gx - 40, gy + 6), (gx - 70, gy - 2), (gx - 96, gy + 14)], R, 1.2)                             # a strand wandering to the cat
# ---- corner of a table: candle, cup, two buns
c.ell(22, 566, 88, 26, 0, WH, K, 0.8); c.poly([(-5, 566), (110, 566), (98, 610), (-5, 610)], WH); c.line([(110, 568), (98, 610)], K, 0.8)
for k in range(8): c.line([(4 + k * 13, 590), (2 + k * 12.4, 610)], ICE, 0.7)
c.arc(22, 566, 80, 0.1, 3.0, R, 1.4, ry=21)
c.glow(46, 500, 60, Y, 0.7); c.ell(46, 562, 12, 4, 0, BRASS, K, 0.6); c.rect(43.4, 532, 48.6, 562, BRASS, K, 0.5); c.ell(46, 532, 7, 2.6, 0, BRASS, K, 0.5)
c.rect(43.6, 508, 48.4, 531, WH, K, 0.4); c.ell(46, 501, 2.8, 6.4, 0, OR); c.ell(46, 502.6, 1.5, 3.8, 0, Y); c.circ(46, 504.6, 0.8, WH)
c.ell(84, 572, 20, 6.5, 0, WH, B, 0.8)
for x in (76, 91):
    c.arc(x - 2.4, 568, 3.2, 0.5, 5.4, BR, 3.6, ry=2.6); c.arc(x - 2.4, 568, 3.2, 0.5, 5.4, mix(Y, R, 0.2), 2.2, ry=2.6)
    c.arc(x + 2.6, 570.6, 3.2, 3.6, 8.5, BR, 3.6, ry=2.6); c.arc(x + 2.6, 570.6, 3.2, 3.6, 8.5, mix(Y, R, 0.2), 2.2, ry=2.6)
c.poly([(2, 556), (26, 556), (23, 578), (5, 578)], WH, K, 0.7); c.ell(14, 556, 12, 3.4, 0, mix(R, K, 0.4), K, 0.6); c.line([(4, 564), (24, 564)], B, 1.2)
c.save()
