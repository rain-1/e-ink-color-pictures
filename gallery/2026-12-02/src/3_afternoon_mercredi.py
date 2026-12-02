"""Afternoon — Un mercredi après-midi. A riverside park, cut-paper flat, every area filled
with a mechanical dot screen at its own angle: Seurat's dot after the printers got hold of
it (Ben-Day, 1879). Green in charge."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw
from seurat import *

S = 3
lab = Image.new('L', (W * S, H * S), 0)
d = ImageDraw.Draw(lab)
yy, xx = np.mgrid[0:H, 0:W].astype(float)
REG = [None]

def reg(bg, fg=None, tone=0.0, period=5.0, angle=45.0):
    REG.append((bg, fg or bg, tone, period, angle)); return len(REG) - 1

def P_(pts, r): d.polygon([(x * S, y * S) for x, y in pts], fill=r)
def E_(x0, y0, x1, y1, r): d.ellipse([x0 * S, y0 * S, x1 * S, y1 * S], fill=r)
def C_(x, y, rad, r): E_(x - rad, y - rad, x + rad, y + rad, r)
def L_(pts, r, wd=2.0): d.line([(x * S, y * S) for x, y in pts], fill=r, width=int(wd * S), joint='curve')
def R_(x0, y0, x1, y1, r): d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=r)

# ---- inks --------------------------------------------------------------------
SKY = reg('w', 'b', np.clip(0.42 - yy / 160 * 0.36, 0.05, 1), 5, 45)
CLOUD = reg('w'); CLOUDS = reg('w', 'b', 0.14, 4, 15)
FAR = reg('g', 'b', 0.5, 4, 15); FARL = reg('g', 'y', 0.4, 4, 75)
RIVER = reg('b', 'w', np.clip(0.42 - (yy - 176) / 86 * 0.3, 0.1, 1), 5, 0)
RIPPLE = reg('w')
SAND = reg('y', 'w', 0.3, 4, 30)
LAWN = reg('g', 'y', np.clip(0.52 - (yy - 262) / 338 * 0.26, 0, 1), 6, 30)
SHADE = reg('g', 'k', 0.34, 5, 60)
DEEP = reg('g', 'b', 0.5, 5, 15)
TRUNK = reg('k', 'r', 0.3, 4, 45); TRUNKL = reg('r', 'y', 0.35, 4, 45)
LEAF = reg('g', 'k', 0.2, 5, 75); LEAFD = reg('k', 'g', 0.38, 5, 75); LEAFL = reg('g', 'y', 0.55, 5, 15)
K = reg('k'); WH = reg('w'); RED = reg('r'); YEL = reg('y'); BLU = reg('b')
SKIN = reg('w', 'r', 0.22, 3, 45)
DRESS = reg('b', 'k', 0.3, 4, 30); DRESSL = reg('b', 'w', 0.25, 4, 30)
PARA = reg('r', 'y', 0.25, 4, 0); PARAD = reg('r', 'k', 0.3, 4, 0)
GREY = reg('k', 'w', 0.3, 3, 45)
WDRESS = reg('w', 'b', 0.2, 4, 60)
STRAW = reg('y', 'r', 0.18, 4, 45)
ROOF = reg('r', 'k', 0.2, 3, 45)
BORDER = reg('r', 'y', 0.4, 5, 45)

# ---- sky, clouds, kite ---------------------------------------------------------
R_(0, 0, W, 160, SKY)
for cx, cy, sc in [(250, 95, 1.0), (330, 40, 0.7), (190, 30, 0.55)]:
    for ox, oy, r in [(-30, 4, 13), (-12, -4, 18), (10, -8, 21), (32, 0, 15), (48, 5, 10)]:
        C_(cx + ox * sc, cy + oy * sc + 3, r * sc, CLOUDS)
    for ox, oy, r in [(-30, 4, 13), (-12, -4, 18), (10, -8, 21), (32, 0, 15), (48, 5, 10)]:
        C_(cx + ox * sc - 2, cy + oy * sc - 1, r * sc - 1.5, CLOUD)
    R_(cx - 42 * sc, cy + 8 * sc, cx + 56 * sc, cy + 16 * sc, SKY)
# swallows
for bx, by in [(215, 62), (232, 52), (300, 128), (150, 20)]:
    L_([(bx - 8, by - 3), (bx, by), (bx + 8, by - 4)], K, 2)

# ---- far bank ------------------------------------------------------------------
for k in range(30):
    x = k * 14.5 - 6; hgt = 16 + 9 * math.sin(k * 1.7) + 5 * math.sin(k * 0.6)
    E_(x - 11, 170 - hgt, x + 11, 182, FAR)
    E_(x - 9, 170 - hgt, x + 3, 174, FARL)
for x in (212, 222, 232, 243, 300, 310):                      # poplars
    hgt = 44 + 6 * math.sin(x)
    E_(x - 4.5, 176 - hgt, x + 4.5, 180, FAR); E_(x - 4.5, 176 - hgt, x - 0.5, 178, FARL)
for hx, hw in [(258, 26), (338, 22), (176, 20)]:              # houses
    R_(hx, 158, hx + hw, 177, WH); P_([(hx - 3, 159), (hx + hw / 2, 146), (hx + hw + 3, 159)], ROOF)
    R_(hx + 4, 164, hx + 8, 170, BLU); R_(hx + hw - 9, 164, hx + hw - 5, 170, BLU)
R_(352, 132, 357, 150, ROOF)                                  # a factory chimney, as at Asnières
for k in range(5):
    C_(352 - k * 7, 126 - k * 5, 4 + k, CLOUDS)

# ---- river -----------------------------------------------------------------------
R_(0, 176, W, 264, RIVER)
for k in range(46):
    rx = (k * 97) % 400; ry = 182 + (k * 53) % 78
    L_([(rx, ry), (rx + 10 + (k % 4) * 5, ry)], RIPPLE, 1.7)
def sail(x, y, s, col=WH):
    for k in range(7):
        L_([(x - 8 * s + (k % 2) * 4, y + 6 + k * 4), (x + 10 * s - (k % 2) * 3, y + 6 + k * 4)], RIPPLE, 2)
    P_([(x - 18 * s, y - 3), (x + 20 * s, y - 3), (x + 14 * s, y + 4), (x - 13 * s, y + 4)], K)
    L_([(x, y - 3), (x, y - 50 * s)], K, 2)
    P_([(x + 2, y - 48 * s), (x + 2, y - 6), (x + 24 * s, y - 7)], col)
    P_([(x - 2, y - 44 * s), (x - 2, y - 6), (x - 17 * s, y - 6)], col)
sail(205, 205, 0.8); sail(322, 228, 1.15, WH);
P_([(324, 173), (324, 222), (350, 221)], WH); L_([(324, 180), (345, 221)], RED, 2.5)
# rowing skiff with two rowers
P_([(96, 240), (176, 240), (168, 246), (104, 246)], K)
for rx in (122, 150):
    C_(rx, 224, 4.5, SKIN); P_([(rx - 5, 229), (rx + 5, 229), (rx + 7, 241), (rx - 4, 241)], RED if rx == 122 else WH)
    L_([(rx + 3, 233), (rx + 22, 251)], K, 2); E_(rx - 6, 217, rx + 6, 222, STRAW)
for k in range(5):
    L_([(100 + k * 6, 250 + k * 2.5), (170 - k * 4, 250 + k * 2.5)], RIPPLE, 1.7)
# steam launch, far
P_([(30, 196), (78, 196), (72, 203), (34, 203)], K); R_(50, 184, 55, 196, RED); R_(40, 190, 66, 196, WH)
for k in range(5):
    C_(52 + k * 8, 180 - k * 4, 3 + k * 1.2, CLOUD)

# ---- bank and lawn -----------------------------------------------------------------
P_([(0, 258), (140, 262), (400, 256), (400, 272), (0, 272)], SAND)
P_([(0, 266), (150, 270), (400, 263), (400, 600), (0, 600)], LAWN)
# path curving through the lawn
P_([(400, 330), (300, 352), (210, 400), (190, 460), (240, 600), (300, 600), (240, 470), (262, 412), (330, 372), (400, 358)], SAND)

def shadow(x, y, length, wd):
    P_([(x - wd, y), (x + wd, y - 1), (x + length + wd, y + length * 0.30), (x + length - wd, y + length * 0.30 + 3)], SHADE)

# foreground: the deep shade of a tree we stand beneath
P_([(0, 468), (60, 462), (120, 482), (175, 520), (205, 562), (228, 600), (0, 600)], DEEP)
for k in range(9):
    C_(20 + k * 24, 470 + k * 13 + 8 * math.sin(k * 2.1), 15, DEEP)
for k in range(7):                                             # coins of sunlight in the shade
    E_(18 + k * 27, 518 + 22 * math.sin(k * 1.9) + k * 6, 30 + k * 27, 523 + 22 * math.sin(k * 1.9) + k * 6, LAWN)

# flowers in the grass
rng = np.random.default_rng(12)
for k in range(110):
    fx, fy = rng.uniform(14, 386), rng.uniform(285, 590)
    C_(fx, fy, 1.6 + (fy - 285) / 300, WH if k % 3 else (RED if k % 2 else YEL))
# grass tufts
for k in range(70):
    gx, gy = rng.uniform(14, 386), rng.uniform(290, 590)
    for a in (-0.5, 0, 0.5):
        L_([(gx, gy), (gx + 5 * a * 2, gy - 7)], K if k % 2 else BLU, 1.4)

# ---- far figures --------------------------------------------------------------------
# angler on the bank
shadow(40, 270, 18, 3)
P_([(36, 270), (45, 270), (44, 252), (37, 252)], BLU); C_(40.5, 248, 4, SKIN); E_(34, 242, 47, 246, STRAW)
L_([(43, 256), (86, 228)], K, 1.8); L_([(86, 228), (88, 252)], K, 1.4)
# two walkers, far right
for wx, c in [(372, RED), (383, K)]:
    P_([(wx - 4, 286), (wx + 4, 286), (wx + 2.5, 262), (wx - 2.5, 262)], c); C_(wx, 258, 3.6, SKIN)
R_(379, 250, 387, 255, K)
shadow(378, 286, 20, 6)
# penny-farthing
def wheel(cx, cy, r, n=10):
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], outline=K, width=int(2.2 * S))
    for k in range(n):
        a = k * math.pi * 2 / n
        L_([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))], K, 1.3)
    C_(cx, cy, 2.4, K)
shadow(150, 318, 44, 8)
wheel(140, 296, 21); wheel(172, 310, 7, 6)
L_([(140, 275), (150, 270), (166, 290), (172, 310)], K, 2.4)
L_([(140, 275), (135, 268)], K, 2); L_([(130, 268), (141, 266)], K, 2.4)
P_([(146, 272), (155, 270), (152, 248), (144, 250)], RED)       # rider
C_(149, 243, 4.6, SKIN); E_(143, 237, 157, 241, K); R_(145, 233, 153, 240, K)
L_([(148, 254), (137, 267)], RED, 2.6); L_([(150, 270), (143, 284), (140, 296)], GREY, 3)
# child with a kite
shadow(250, 322, 26, 4)
P_([(244, 322), (257, 322), (253, 300), (248, 300)], WDRESS); C_(250.5, 295, 4.6, SKIN); E_(244, 289, 257, 293, STRAW)
L_([(246, 322), (246, 328)], K, 2); L_([(255, 322), (256, 328)], K, 2)
L_([(253, 304), (262, 292)], SKIN, 2.4)
L_([(262, 292), (285, 180), (305, 70)], K, 1.5)
P_([(305, 42), (322, 66), (305, 96), (290, 66)], RED); P_([(305, 42), (322, 66), (305, 66)], YEL)
L_([(305, 96), (300, 108), (308, 118), (301, 130)], K, 1.6)
for bx, by in [(300, 108), (308, 118), (301, 130)]:
    P_([(bx - 4, by - 3), (bx + 4, by + 3), (bx + 4, by - 3), (bx - 4, by + 3)], RED)

# ---- trees ----------------------------------------------------------------------------
def tree(bx, by, tw, top, lobes, sh):
    shadow(bx, by, sh, tw * 0.7)
    # shadow of the crown, an ellipse laid on the grass
    E_(bx + sh * 0.75, by + sh * 0.2, bx + sh * 1.9, by + sh * 0.52, SHADE)
    P_([(bx - tw * 0.75, by), (bx + tw * 0.75, by), (bx + tw * 0.4 + 5, top), (bx - tw * 0.3 + 5, top)], TRUNK)
    P_([(bx - tw * 0.75, by), (bx - tw * 0.2, by), (bx + 5, top), (bx - tw * 0.3 + 5, top)], TRUNKL)
    for (lx, ly, lr) in lobes:
        C_(lx + lr * 0.22, ly + lr * 0.25, lr, LEAFD)
    for (lx, ly, lr) in lobes:
        C_(lx, ly, lr * 0.93, LEAF)
    for (lx, ly, lr) in lobes:
        C_(lx - lr * 0.28, ly - lr * 0.3, lr * 0.58, LEAFL)

tree(346, 304, 8, 205, [(348, 165, 30), (322, 180, 20), (372, 182, 22), (350, 140, 22), (330, 155, 18)], 70)
tree(76, 352, 17, 150, [(84, 96, 52), (30, 110, 44), (140, 108, 40), (60, 50, 46), (118, 52, 44), (96, 140, 30), (20, 60, 36), (160, 70, 26)], 120)
P_([(80, 230), (86, 222), (128, 178), (122, 174)], TRUNK)       # a limb
# a bench under the tree, and someone's bicycle-less afternoon: a hat left on it
R_(96, 334, 150, 338, K); R_(100, 338, 103, 350, K); R_(143, 338, 146, 350, K); R_(96, 322, 150, 325, K); R_(96, 322, 99, 336, K); R_(147, 322, 150, 336, K)
E_(112, 328, 132, 334, STRAW); E_(117, 322, 127, 332, STRAW)

# ---- seated reader ---------------------------------------------------------------------
sx, sy = 112, 452
shadow(sx + 10, sy, 46, 22)
P_([(sx - 52, sy + 2), (sx + 40, sy + 2), (sx + 34, sy - 18), (sx + 8, sy - 34), (sx - 14, sy - 28), (sx - 40, sy - 12)], WDRESS)
P_([(sx - 2, sy - 28), (sx + 16, sy - 30), (sx + 14, sy - 66), (sx + 1, sy - 66)], RED)
L_([(sx + 6, sy - 58), (sx - 12, sy - 40), (sx - 22, sy - 44)], RED, 5)
P_([(sx - 30, sy - 52), (sx - 16, sy - 48), (sx - 18, sy - 36), (sx - 32, sy - 40)], WH); L_([(sx - 24, sy - 50), (sx - 25, sy - 38)], K, 1.4)
C_(sx + 7, sy - 74, 8, SKIN)
E_(sx - 9, sy - 86, sx + 24, sy - 78, STRAW); E_(sx - 1, sy - 92, sx + 15, sy - 80, STRAW); L_([(sx, sy - 82), (sx + 15, sy - 82)], BLU, 2.5)
# her basket, a bottle, a closed parasol
P_([(sx + 50, sy - 14), (sx + 80, sy - 14), (sx + 76, sy + 4), (sx + 54, sy + 4)], STRAW)
d.arc([(sx + 53) * S, (sy - 30) * S, (sx + 77) * S, (sy - 2) * S], 180, 360, fill=K, width=int(2 * S))
for k in range(4):
    L_([(sx + 56 + k * 6, sy - 13), (sx + 57 + k * 6, sy + 3)], K, 1.3)
R_(sx + 86, sy - 20, sx + 92, sy + 4, K); R_(sx + 87.5, sy - 28, sx + 90.5, sy - 20, K)
L_([(sx - 60, sy + 14), (sx + 30, sy + 22)], BLU, 4); L_([(sx + 30, sy + 22), (sx + 42, sy + 23)], K, 2)

# ---- child with a hoop -------------------------------------------------------------------
hx, hy = 222, 446
shadow(hx, hy, 34, 7)
d.ellipse([(hx - 52) * S, (hy - 34) * S, (hx - 18) * S, (hy + 0) * S], outline=K, width=int(2.4 * S))
P_([(hx - 9, hy - 14), (hx + 12, hy - 14), (hx + 5, hy - 40), (hx - 3, hy - 40)], WH)
L_([(hx - 8, hy - 30), (hx + 9, hy - 30)], RED, 4)
C_(hx + 1, hy - 46, 6.5, SKIN); E_(hx - 9, hy - 55, hx + 11, hy - 49, STRAW); L_([(hx + 6, hy - 50), (hx + 14, hy - 42)], RED, 2.2)
L_([(hx - 2, hy - 14), (hx - 9, hy)], K, 2.6); L_([(hx + 5, hy - 14), (hx + 13, hy - 3), (hx + 19, hy - 5)], K, 2.6)
L_([(hx - 2, hy - 36), (hx - 16, hy - 26)], SKIN, 2.6); L_([(hx - 16, hy - 26), (hx - 26, hy - 12)], K, 1.8)

# ---- the couple ----------------------------------------------------------------------------
def man(x, y, u):
    q = lambda px, py: (x + px * u, y - py * u)
    shadow(x, y, 60 * u, 9 * u)
    P_([q(-7, 0), q(-1, 0), q(1, 46), q(-6, 46)], GREY); P_([q(2, 0), q(9, 0), q(7, 46), q(1, 46)], GREY)
    E_(*q(-12, 3), *q(0, -1), K); E_(*q(-2, 3), *q(10, -1), K)
    P_([q(-9, 34), (x - 10 * u, y - 60 * u), q(-8, 84), q(9, 84), q(11, 60), q(11, 34), q(3, 36)], K)
    P_([q(-3, 84), q(1, 72), q(4, 84)], WH)
    C_(*q(0.5, 91), 6.3 * u, SKIN)
    P_([q(-4, 88), q(-7, 84), q(1, 83)], K)                         # beard
    R_(*q(-6, 113), *q(7, 96), K); E_(*q(-11, 99), *q(12, 94), K)
    L_([q(-5, 80), q(-12, 60), q(-15, 50)], K, 4.2 * u); C_(*q(-15, 50), 2.6 * u, SKIN)
    L_([q(-15, 50), q(-19, 0)], K, 1.6 * u)

def woman(x, y, u):
    q = lambda px, py: (x + px * u, y - py * u)
    shadow(x + 8 * u, y, 62 * u, 16 * u)
    P_([q(-5, 58), q(6, 58), q(18, 56), q(27, 46), q(28, 30), q(32, 0), q(-15, 0), q(-10, 30)], DRESS)
    P_([q(-5, 58), q(0, 58), q(-4, 30), q(-8, 0), q(-15, 0), q(-10, 30)], DRESSL)
    for k in range(4):                                              # flounces
        L_([q(-14 + k, 4 + k * 9), q(31 - k * 0.6, 4 + k * 9)], K, 1.5)
    P_([q(-6, 58), q(6, 58), q(9, 80), q(1, 83), q(-8, 80), q(-10, 72)], K)
    L_([q(-4, 58), q(6, 58)], RED, 3)
    C_(*q(-0.5, 89), 6 * u, SKIN)
    C_(*q(4, 90), 5 * u, K)                                         # chignon
    E_(*q(-13, 99), *q(10, 93), K); E_(*q(-6, 103), *q(6, 94), K); C_(*q(5, 99), 2.6 * u, RED); C_(*q(1, 101), 1.8 * u, YEL)
    L_([q(0, 78), q(-10, 68), q(-17, 64)], K, 4 * u); C_(*q(-17, 64), 2.4 * u, SKIN)
    L_([q(-17, 62), q(-10, 118)], K, 1.5 * u)
    cx, cy = q(-10, 108); r = 27 * u
    d.pieslice([(cx - r) * S, (cy - r * 0.8) * S, (cx + r) * S, (cy + r * 0.8) * S], 180, 360, fill=PARA)
    d.pieslice([(cx - r) * S, (cy - r * 0.8) * S, (cx + r) * S, (cy + r * 0.8) * S], 290, 360, fill=PARAD)
    for k in range(6):                                              # scallops and ribs
        ex = cx - r + (k + 0.5) * r / 3
        C_(ex, cy + 1, r / 6.4, LAWN if False else PARA)
        a = math.radians(180 + k * 36)
        L_([(cx, cy - r * 0.8), (cx + r * math.cos(a), cy)], K, 1.2)
    L_([(cx, cy - r * 0.8 - 5 * u), (cx, cy - r * 0.8)], K, 1.8 * u)

man(338, 556, 1.85)
woman(288, 566, 1.85)
# dog, trotting ahead
gx, gy = 196, 560
shadow(gx + 10, gy, 30, 12)
E_(gx - 4, gy - 30, gx + 34, gy - 13, K); C_(gx - 8, gy - 30, 8, K); P_([(gx - 15, gy - 30), (gx - 24, gy - 26), (gx - 14, gy - 23)], K)
P_([(gx - 6, gy - 37), (gx - 1, gy - 44), (gx + 1, gy - 34)], K)
for lx, ex in [(gx, -5), (gx + 6, 3), (gx + 26, -4), (gx + 31, 5)]:
    L_([(lx, gy - 16), (lx + ex, gy)], K, 3)
L_([(gx + 33, gy - 25), (gx + 43, gy - 38), (gx + 47, gy - 36)], K, 2.6)
L_([(gx - 3, gy - 24), (gx + 4, gy - 24)], RED, 2.5)

# ---- resolve regions into dots -------------------------------------------------------------
ids = down_mode(np.asarray(lab), S, nvals=len(REG))
out = np.zeros((H, W), int)
for i, spec in enumerate(REG):
    if spec is None: continue
    bg, fg, tone, period, angle = spec
    m = ids == i
    if not m.any(): continue
    if fg == bg or (np.isscalar(tone) and tone == 0):
        out[m] = IDX[bg]
    else:
        dots = screen(tone if not np.isscalar(tone) else np.full((H, W), tone), period, angle)
        out[m] = np.where(dots[m], IDX[fg], IDX[bg])
# painted border: red with yellow dots — the complement of all that green
bw = 11
band = (xx < bw) | (xx >= W - bw) | (yy < bw) | (yy >= H - bw)
dots = screen(np.full((H, W), 0.4), 5, 45)
out[band] = np.where(dots[band], IDX['y'], IDX['r'])
line = ((xx >= bw) & (xx < bw + 2) | (xx >= W - bw - 2) & (xx < W - bw) | (yy >= bw) & (yy < bw + 2) | (yy >= H - bw - 2) & (yy < H - bw)) & ~band
out[line] = IDX['k']
save(idx_to_rgb(out))
