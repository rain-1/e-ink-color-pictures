"""cliff — the lighthouse on the cliff top, seen close; steps down to the cove."""
import math
import numpy as np
from shore_util import *

rng = np.random.default_rng(23)
a = new_art([(0, mix(B, WH, .32)), (150, mix(B, WH, .66)), (235, (250, 250, 250)), (262, (250, 250, 250)), (300, mix(WH, Y, .22))], seed=8)
c = a.c
HOR = 300

cloud(c, 620, 70, 1.3); cloud(c, 90, 120, 1.0); cloud(c, 720, 190, .8, 5); cloud(c, 520, 236, .55, 5)
for (x, y, s) in ((560, 150, 1.2), (596, 128, .9), (700, 120, .8), (86, 60, 1.0), (120, 40, .7), (490, 60, .8), (760, 250, .7)):
    gull(c, x, y, s)

# ---- sea to the horizon
poly(c, [(0, HOR), (W, HOR), (W, H), (0, H)], mix(B, WH, .35))
poly(c, [(0, HOR + 40), (W, HOR + 40), (W, H), (0, H)], mix(B, WH, .12))
poly(c, [(0, HOR + 110), (W, HOR + 110), (W, H), (0, H)], B)
line(c, [(0, HOR), (W, HOR)], K, 1.0)
sea_lines(c, rng, 260, 0, W, HOR + 3, 600, WH, wmin=6, wmax=30)
# far island + sail
isl = [(690, HOR), (706, HOR - 9), (726, HOR - 13), (752, HOR - 8), (776, HOR - 11), (800, HOR - 5), (800, HOR)]
poly(c, isl, mix(G, WH, .45), K, .9)
poly(c, [(612, HOR + 12), (612, HOR - 16), (630, HOR + 10)], WH, K, .9); poly(c, [(609, HOR + 11), (609, HOR - 8), (598, HOR + 10)], WH, K, .9)
poly(c, [(594, HOR + 12), (634, HOR + 12), (628, HOR + 18), (600, HOR + 18)], R, K, .9)

# ---- cliff top: grass plateau ending in an edge on the right
en = fbm(5, 50, 3, W, 4)[0]
def top_y(x):                 # back edge of the plateau (far side, against sea/sky)
    return 428 + 12 * math.sin(x / 130) + 7 * (en[int(x) % W] - .5) - max(0, x - 380) * .05
EDGE = [(640, top_y(640)), (664, 452), (650, 478), (690, 500), (676, 528), (720, 548), (742, 600)]
plateau = [(x, top_y(x)) for x in range(0, 644, 4)] + EDGE + [(0, 600)]
# cliff face below the edge (right side)
face = EDGE + [(800, 600), (800, 520), (770, 470), (744, 452), (700, 440), (668, 432)]
poly(c, face, mix(Y, WH, .5))
poly(c, [(700, 440), (744, 452), (770, 470), (800, 520), (800, 600), (770, 600), (752, 520), (722, 470)], mix(Y, K, .28))
line(c, [(640, top_y(640)), (668, 432), (700, 440), (744, 452), (770, 470), (800, 520)], K, 1.2)
for k in range(16):
    x = 672 + k * 8; y = 446 + k * 6 + rng.uniform(-4, 4)
    line(c, [(x, y), (x + rng.uniform(8, 18), y + rng.uniform(8, 20))], K, .9)
poly(c, plateau, mix(G, Y, .3))
poly(c, [(0, 520)] + [(x, 520 - 16 * math.sin(x / 100) + 8 * (en[(x * 2) % W] - .5)) for x in range(0, 700, 6)] + [(742, 600), (0, 600)], G)
line(c, [(x, top_y(x)) for x in range(0, 644, 4)] + EDGE, K, 1.4)

# path back to the house (lower left) and round to the steps
pth = bez((-10, 584), (120, 520), (250, 548), (330, 520), 24)
pl = [(x, y - 13 - (0 if x > 0 else 0)) for x, y in pth]; pr = [(x, y + 17) for x, y in pth]
poly(c, pl + pr[::-1], mix(WH, Y, .35)); line(c, pl, K, 1.1); line(c, pr, K, 1.1)
pth2 = bez((330, 522), (430, 500), (560, 556), (650, 512), 24)
pl2 = [(x, y - 9) for x, y in pth2]; pr2 = [(x, y + 12) for x, y in pth2]
poly(c, pl2 + pr2[::-1], mix(WH, Y, .35)); line(c, pl2, K, 1.1); line(c, pr2, K, 1.1)
for i in range(60):
    x = rng.uniform(0, 640); y = rng.uniform(500, 570)
    ell(c, x, y, 2.4, 1.3, WH, K, .9) if 0 else None
a.hot("back", 0, 505, 170, 600)

# ---- stone steps going down over the edge (lower right)
sx0, sy0 = 650, 508
steps = []
for k in range(8):
    x = sx0 + k * 15; y = sy0 + k * 12
    w_ = 46 + k * 5
    tread = [(x, y), (x + w_, y - 5), (x + w_ + 15, y + 6), (x + 15, y + 12)]
    riser = [(x + 15, y + 12), (x + w_ + 15, y + 6), (x + w_ + 15, y + 18), (x + 15, y + 24)]
    steps.append((tread, riser))
for tread, riser in steps:
    poly(c, riser, mix(WH, K, .45), K, 1.1)
    poly(c, tread, mix(WH, K, .12), K, 1.1)
    line(c, [(tread[0][0] + 10, tread[0][1] + 3), (tread[0][0] + 24, tread[0][1] + 2)], K, .9)
# rope handrail on posts
hp_ = []
for k in (0, 3, 6):
    x = sx0 + k * 15 - 4; y = sy0 + k * 12 + 6
    poly(c, [(x - 3, y), (x - 3, y - 34), (x + 3, y - 34), (x + 3, y)], mix(Y, K, .4), K, 1.2)
    disc(c, x, y - 36, 4, mix(Y, K, .2), K, 1.2)
    hp_.append((x, y - 30))
for (x0, y0), (x1, y1) in zip(hp_[:-1], hp_[1:]):
    sag = bez((x0, y0), (x0 + 12, y0 + 22), (x1 - 14, y1 + 12), (x1, y1), 12)
    line(c, sag, K, 3.2); line(c, sag, mix(Y, WH, .35), 1.6)
a.hot("steps_down", 640, 470, 800, 600)

# ---- grass texture, thrift along the edge, daisies
for i in range(520):
    x = rng.uniform(0, 740); y = rng.uniform(436, 598)
    if y < top_y(min(x, 640)) + 6: continue
    if x > 640 + (y - 440) * .62: continue
    tuft(c, x, y, rng.uniform(4, 9), rng, K, 3)
for i in range(46):
    t = rng.random()
    if t < .5:
        x = rng.uniform(380, 640); y = top_y(x) + rng.uniform(2, 14)
    else:
        j = int(rng.integers(len(EDGE) - 1)); f = rng.random()
        x = EDGE[j][0] * (1 - f) + EDGE[j + 1][0] * f - rng.uniform(6, 26); y = EDGE[j][1] * (1 - f) + EDGE[j + 1][1] * f + rng.uniform(-2, 8)
    h = rng.uniform(8, 15)
    line(c, [(x, y), (x + rng.uniform(-2, 2), y - h)], K, 1.0)
    disc(c, x, y - h, 4.2, K); disc(c, x, y - h, 3.3, mix(R, WH, .5)); disc(c, x - 1, y - h - 1, 1.0, WH)
for i in range(60):
    x = rng.uniform(0, 620); y = rng.uniform(450, 596)
    if abs(y - 540) < 30 and x < 340: continue
    flower(c, x, y, 2.4, [WH, WH, Y][int(rng.integers(3))], rng, 6)

# ---- the lighthouse
TX, TB, TT = 330, 512, 132           # axis x, base y, top-of-tower y
RB, RT = 96, 60                      # half-widths at base and top
def half(y): return RT + (RB - RT) * (y - TT) / (TB - TT)
NB = 6
def band_edge(y, sag=None):          # elliptical arc across the tower at height y
    r = half(y); s_ = r * .16
    return [(TX + r * math.cos(t), y + s_ * math.sin(t)) for t in np.linspace(math.pi, 0, 30)]
# ground shadow
ell(c, TX + 30, TB + 12, 130, 20, mix(G, K, .45))
for k in range(NB):
    y1 = TB - (TB - TT) * k / NB; y0 = TB - (TB - TT) * (k + 1) / NB
    lower = band_edge(y1); upper = band_edge(y0)
    pg = upper + lower[::-1]
    red = (k % 2 == 1)
    poly(c, pg, R if red else WH)
    # shaded right third
    sh = [p for p in upper if p[0] > TX + half(y0) * .38] + [p for p in lower[::-1] if p[0] > TX + half(y1) * .38]
    sh = [(TX + half(y0) * .38, y0 + half(y0) * .16 * .92)] + sh + [(TX + half(y1) * .38, y1 + half(y1) * .16 * .92)]
    poly(c, sh, mix(R, K, .38) if red else mix(WH, B, .28))
    # masonry: short course marks
    for j in range(7):
        yy = y0 + (y1 - y0) * (j + .5) / 7
        for m in range(5):
            t = rng.uniform(.08, .92); r = half(yy)
            x = TX - r + 2 * r * t
            yc = yy + r * .16 * math.sin(math.acos(max(-1, min(1, (x - TX) / r))))
            line(c, [(x, yc), (x + rng.uniform(5, 11), yc + (0.5 if x > TX else -.5))], K if not red else K, .9)
    line(c, lower, K, 1.2)
line(c, [(TX - RB, TB), (TX - RT, TT)], K, 1.8); line(c, [(TX + RB, TB), (TX + RT, TT)], K, 1.8)
line(c, band_edge(TB), K, 1.8)
# plinth
pl_ = band_edge(TB + 2)
poly(c, [(TX - RB - 8, TB)] + [(x + (8 if x > TX else -8) * abs(x - TX) / RB, y + 8) for x, y in pl_] + [(TX + RB + 8, TB)] + band_edge(TB)[::-1], mix(WH, K, .4), K, 1.3)

# windows, staggered up the tower
def window(x, y, w_, h_):
    pts = [(x - w_, y + h_), (x - w_, y - h_ * .3)] + [(x + w_ * math.cos(t), y - h_ * .3 - w_ * math.sin(t)) for t in np.linspace(math.pi, 0, 10)] + [(x + w_, y + h_)]
    poly(c, [(px + (px - x) * .35, py + (py - y) * .22 - 1) for px, py in pts], mix(WH, K, .3), K, 1.1)
    poly(c, pts, mix(B, K, .55), K, 1.2)
    line(c, [(x, y - h_ * .3 - w_), (x, y + h_)], WH, 1.0); line(c, [(x - w_, y + h_ * .25), (x + w_, y + h_ * .25)], WH, 1.0)
    poly(c, [(x - w_ - 4, y + h_), (x + w_ + 4, y + h_), (x + w_ + 4, y + h_ + 4), (x - w_ - 4, y + h_ + 4)], WH, K, 1.0)
window(TX - 30, 360, 9, 15); window(TX + 22, 268, 8, 13); window(TX - 16, 190, 7, 11)

# door
DX, DW, DH = TX - 4, 27, 86
door = [(DX - DW, TB + 10), (DX - DW, TB + 10 - DH + DW)] + [(DX + DW * math.cos(t), TB + 10 - DH + DW - DW * math.sin(t)) for t in np.linspace(math.pi, 0, 16)] + [(DX + DW, TB + 10)]
poly(c, [(px + (px - DX) * .26, py + (py - (TB + 10)) * .1) for px, py in door], mix(WH, K, .3), K, 1.3)   # stone surround
for t in np.linspace(math.pi, 0, 9):
    line(c, [(DX + DW * math.cos(t), TB + 10 - DH + DW - DW * math.sin(t)), (DX + DW * 1.26 * math.cos(t), TB + 10 - DH + DW - DW * 1.2 * math.sin(t))], K, .9)
poly(c, door, G, K, 1.6)
for k in range(1, 5):
    x = DX - DW + k * 2 * DW / 5
    line(c, [(x, TB + 10), (x, TB + 10 - DH + DW + 2 - math.sqrt(max(0, DW ** 2 - (x - DX) ** 2)))], K, 1.0)
for y in (TB - 10, TB - 48):
    poly(c, [(DX - DW + 2, y), (DX + DW - 2, y), (DX + DW - 2, y + 6), (DX - DW + 2, y + 6)], K)   # iron straps
disc(c, DX + DW - 9, TB - 26, 4, Y, K, 1.3)                                                          # brass knob
c.rectangle([(DX + DW - 10.5) * S, (TB - 16) * S, (DX + DW - 7.5) * S, (TB - 10) * S], fill=K)
# two steps up to the door
for k in range(2):
    poly(c, [(DX - DW - 16 - k * 10, TB + 10 + k * 8), (DX + DW + 16 + k * 10, TB + 10 + k * 8), (DX + DW + 18 + k * 10, TB + 18 + k * 8), (DX - DW - 18 - k * 10, TB + 18 + k * 8)], mix(WH, K, .15), K, 1.2)
# little lamp over the door
line(c, [(DX, TB + 10 - DH - 6), (DX, TB + 10 - DH - 16)], K, 1.4)
poly(c, [(DX - 6, TB - DH - 20), (DX + 6, TB - DH - 20), (DX + 4, TB - DH - 6), (DX - 4, TB - DH - 6)], Y, K, 1.2)
poly(c, [(DX - 8, TB - DH - 20), (DX, TB - DH - 28), (DX + 8, TB - DH - 20)], K)
a.hot("door", DX - DW - 6, TB + 10 - DH - 6, DX + DW + 6, TB + 22)

# gallery, lamp housing, dome
GY = TT
gal = [(TX - RT - 22, GY), (TX + RT + 22, GY), (TX + RT + 14, GY + 12), (TX - RT - 14, GY + 12)]
poly(c, gal, K)
for k in range(7):                                       # corbels
    x = TX - RT - 6 + k * (2 * RT + 12) / 6
    poly(c, [(x - 4, GY + 12), (x + 4, GY + 12), (x + 2, GY + 22), (x - 2, GY + 22)], mix(WH, K, .4), K, 1.0)
poly(c, [(TX - RT - 22, GY - 5), (TX + RT + 22, GY - 5), (TX + RT + 22, GY), (TX - RT - 22, GY)], mix(WH, K, .3), K, 1.1)
# lamp room glass
LW, LT = 44, 56
glass = [(TX - LW, GY - 5), (TX - LW, LT), (TX + LW, LT), (TX + LW, GY - 5)]
poly(c, glass, mix(WH, Y, .35))
poly(c, [(TX + LW * .4, GY - 5), (TX + LW * .4, LT), (TX + LW, LT), (TX + LW, GY - 5)], mix(WH, B, .35))
# the lens inside, dark and unlit
ell(c, TX, (GY + LT) / 2 - 2, 15, 24, mix(B, WH, .55), K, 1.2)
for r in (10, 5):
    ell(c, TX, (GY + LT) / 2 - 2, r, r * 1.6, None, K, .9)
for k in range(-3, 4):                                   # diamond glazing bars
    x = TX + k * LW / 3
    for dx in (LW / 3, -LW / 3):
        seg = [(x + dx * t, GY - 5 + (LT - GY + 5) * t) for t in np.linspace(0, 1, 12)]
        seg = [p for p in seg if TX - LW <= p[0] <= TX + LW]
        if len(seg) > 1: line(c, seg, K, 1.0)
poly(c, [(TX - LW - 30, GY - 5), (TX - LW, GY - 5), (TX - LW, LT), (TX - LW - 30, LT)], (0, 0, 0)) if False else None
line(c, glass + [glass[0]], K, 1.6)
# clean the bars that spill outside the glass
for sd in (-1, 1):
    pass
# railing
for k in range(15):
    x = TX - RT - 20 + k * (2 * RT + 40) / 14
    line(c, [(x, GY - 5), (x, GY - 30)], K, 1.2)
line(c, [(TX - RT - 22, GY - 30), (TX + RT + 22, GY - 30)], K, 1.8); line(c, [(TX - RT - 22, GY - 18), (TX + RT + 22, GY - 18)], K, 1.0)
# dome
dome = [(TX - LW - 7, LT)] + [(TX + (LW + 2) * math.cos(t), LT - 34 * math.sin(t)) for t in np.linspace(math.pi, 0, 24)] + [(TX + LW + 7, LT)]
poly(c, dome, R, K, 1.6)
poly(c, [(TX + 14, LT)] + [(TX + (LW + 2) * math.cos(t), LT - 34 * math.sin(t)) for t in np.linspace(1.15, 0, 10)] + [(TX + LW + 7, LT)], mix(R, K, .38))
for t in (.55, .95, math.pi / 2, math.pi - .95, math.pi - .55):
    line(c, [(TX + (LW + 2) * math.cos(t), LT - 34 * math.sin(t)), (TX + 6 * math.cos(t), LT - 34)], K, .9)
line(c, dome, K, 1.6)
disc(c, TX, LT - 37, 5, Y, K, 1.3); line(c, [(TX, LT - 42), (TX, LT - 54)], K, 1.5)
line(c, [(TX - 12, LT - 50), (TX + 14, LT - 50)], K, 1.4); poly(c, [(TX + 14, LT - 50), (TX + 6, LT - 54), (TX + 6, LT - 46)], K)
poly(c, [(TX - 12, LT - 50), (TX - 18, LT - 55), (TX - 18, LT - 45)], K)
a.hot("lighthouse", TX - RB, 0, TX + RB, TB - DH - 10)

# ---- keeper's bench against the tower, left
bx0, bx1, by = 112, 226, 500
for x in (bx0 + 8, bx1 - 8):
    poly(c, [(x - 3, by + 20), (x - 3, by - 34), (x + 3, by - 34), (x + 3, by + 20)], mix(Y, K, .45), K, 1.2)
for k in range(3):
    y = by - 30 + k * 10
    poly(c, [(bx0, y), (bx1, y), (bx1, y + 7), (bx0, y + 7)], B if k != 1 else mix(B, WH, .3), K, 1.2)
poly(c, [(bx0 - 6, by), (bx1 + 6, by), (bx1 + 12, by + 10), (bx0 - 12, by + 10)], B, K, 1.3)
poly(c, [(bx0 - 12, by + 10), (bx1 + 12, by + 10), (bx1 + 12, by + 14), (bx0 - 12, by + 14)], mix(B, K, .4), K, 1.1)
for x in (bx0 - 6, bx1 + 6):
    poly(c, [(x - 3, by + 14), (x + 3, by + 14), (x + 3, by + 32), (x - 3, by + 32)], mix(Y, K, .45), K, 1.2)
for k in range(1, 7):
    line(c, [(bx0 + k * 17, by + 1), (bx0 - 6 + k * 18.5, by + 9)], K, .9)
# a mug and a folded paper on the bench, a pair of boots beneath
poly(c, [(150, by + 3), (150, by - 9), (161, by - 9), (161, by + 3)], WH, K, 1.2); c.arc([(159) * S, (by - 7) * S, (167) * S, (by + 1) * S], 270, 90, fill=K, width=int(1.2 * S))
line(c, [(150, by - 4), (161, by - 4)], R, 1.6)
poly(c, [(180, by + 6), (206, by + 2), (210, by + 7), (184, by + 11)], WH, K, 1.1); line(c, [(186, by + 7), (204, by + 4.5)], K, .9)
for x in (136, 152):
    poly(c, [(x, by + 34), (x, by + 18), (x + 8, by + 18), (x + 8, by + 28), (x + 16, by + 30), (x + 16, by + 34)], K)
    line(c, [(x + 1.5, by + 20), (x + 6.5, by + 20)], Y, 1.2)
a.hot("bench", bx0 - 14, by - 38, bx1 + 14, by + 36)

# coil of rope + a lobster-pot float right of the door
for r in (18, 13.5, 9, 4.5):
    ell(c, 462, 536, r * 1.5, r * .6, mix(Y, WH, .35), K, 1.3)
line(c, bez((486, 532), (510, 520), (506, 548), (530, 544), 10), K, 3.0); line(c, bez((486, 532), (510, 520), (506, 548), (530, 544), 10), mix(Y, WH, .35), 1.4)
disc(c, 536, 540, 9, R, K, 1.3); line(c, [(528, 536), (544, 536)], WH, 2.2); disc(c, 536, 540, 9, None, K, 1.3)

# ---- signpost
PX, PB = 566, 506
poly(c, [(PX - 4, PB), (PX - 4, PB - 122), (PX + 4, PB - 122), (PX + 4, PB)], mix(Y, K, .4), K, 1.3)
poly(c, [(PX - 5, PB - 122), (PX, PB - 130), (PX + 5, PB - 122)], mix(Y, K, .4), K, 1.2)
f = font(12, "Bold")
arm_r = [(PX - 8, PB - 114), (PX + 60, PB - 114), (PX + 74, PB - 104), (PX + 60, PB - 94), (PX - 8, PB - 94)]
poly(c, arm_r, WH, K, 1.4); text(c, (PX + 27, PB - 104), "COVE", f, K)
arm_l = [(PX + 8, PB - 86), (PX - 66, PB - 86), (PX - 80, PB - 76), (PX - 66, PB - 66), (PX + 8, PB - 66)]
poly(c, arm_l, WH, K, 1.4); text(c, (PX - 30, PB - 76), "PRESS", f, K)
disc(c, PX, PB - 104, 1.6, K); disc(c, PX, PB - 76, 1.6, K)
for k in range(4):
    tuft(c, PX - 8 + k * 5, PB + 2, 9, rng, K, 3)
a.hot("signpost", PX - 82, PB - 132, PX + 76, PB + 4)

a.finish("cliff")
