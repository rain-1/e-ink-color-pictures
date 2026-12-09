"""Evening: the instrument makers' lane in snow at blue hour — fiddles, brass and pianos in three lit windows."""
import math, random
from common import *
random.seed(1612)
ICE = mix(B, WH, 0.5); PALE = mix(B, WH, 0.8); DEEP = mix(B, K, 0.55); IND = mix(B, K, 0.3)
OR = mix(R, Y, 0.5); BR = mix(R, K, 0.6); WOOD = mix(Y, R, 0.42); LIT = mix(Y, WH, 0.25)
BOLD = "DejaVuSans-Bold.ttf"
c = C(B)
for _ in range(90): c.circ(random.uniform(0, 400), random.uniform(0, 150), random.choice([0.4, 0.5, 0.8]), random.choice([WH, WH, ICE]))
c.circ(218, 34, 13, WH); c.rect(204, 20, 218, 48, B); c.ell(218, 34, 3.5, 13, 0, B)   # half moon, waxing
for cx, cy in ((106, 60), (252, 52), (372, 96)):                       # chimney smoke
    for i in range(26):
        t = i / 25; c.circ(cx + 22 * t + 7 * math.sin(t * 9), cy - 58 * t, 2 + 6 * t, ICE if i % 2 else PALE)

def snowcap(x0, x1, y, h=3.5):
    pts = [(x0 - 2, y)] + [(x0 - 2 + (x1 - x0 + 4) * i / 12, y - h * (0.6 + 0.4 * math.sin(i * 2.1 + x0))) for i in range(13)] + [(x1 + 2, y)]
    c.poly(pts, WH); c.line(pts[:1] + pts[-1:], ICE, 0.6)
def window(x0, y0, x1, y1, lit=None, shut=None, who=None):
    if shut:
        for sx in (x0 - 9, x1 + 1):
            c.rect(sx, y0, sx + 8, y1, shut, K, 0.5)
            for yy in range(int(y0) + 4, int(y1), 5): c.line([(sx + 1.5, yy), (sx + 6.5, yy)], K, 0.4)
    c.rect(x0 - 2, y0 - 2, x1 + 2, y1 + 2, WH, K, 0.5)
    c.rect(x0, y0, x1, y1, lit or K)
    mx, my = (x0 + x1) / 2, y1 - 1
    if lit and who == "fiddler":
        c.circ(mx - 2, y0 + 16, 5, K); c.poly([(mx - 11, y1), (mx - 8, y0 + 22), (mx + 6, y0 + 22), (mx + 9, y1)], K)
        c.line([(mx + 2, y0 + 20), (mx + 15, y0 + 14)], K, 3); c.line([(mx - 4, y0 + 30), (mx + 14, y0 + 10)], K, 0.7)
    elif lit and who == "cat":
        c.ell(mx + 2, my - 6, 8, 6, 0, K); c.circ(mx - 5, my - 14, 4.4, K)
        c.poly([(mx - 9, my - 16), (mx - 8, my - 22), (mx - 5, my - 18)], K); c.poly([(mx - 5, my - 18), (mx - 2, my - 22), (mx - 1, my - 16)], K)
        c.arc(mx + 11, my - 5, 5, 0.3, 2.6, K, 1.6, n=10)
    elif lit and who == "star":
        for i in range(5):
            a = -1.57 + i * 1.2566
            c.poly([(mx, y0 + 18), (mx + 13 * math.cos(a), y0 + 18 + 13 * math.sin(a)), (mx + 5 * math.cos(a + 0.63), y0 + 18 + 5 * math.sin(a + 0.63))], R)
            c.poly([(mx, y0 + 18), (mx + 13 * math.cos(a), y0 + 18 + 13 * math.sin(a)), (mx + 5 * math.cos(a - 0.63), y0 + 18 + 5 * math.sin(a - 0.63))], OR)
        c.line([(mx, y0), (mx, y0 + 6)], K, 0.5)
    elif lit and who == "lamp":
        c.poly([(mx - 7, y0 + 22), (mx + 7, y0 + 22), (mx + 4, y0 + 12), (mx - 4, y0 + 12)], WH, K, 0.5); c.line([(mx, y0 + 22), (mx, y1)], K, 1.2)
        c.poly([(x0, y0), (x0 + 6, y0), (x0 + 3, y1), (x0, y1)], R); c.poly([(x1, y0), (x1 - 6, y0), (x1 - 3, y1), (x1, y1)], R)
    elif not lit:
        c.line([(x0 + 2, y1 - 3), (x1 - 3, y0 + 3)], IND, 2.5); c.line([(x0 + 2, y1 - 12), (x0 + 10, y0 + 3)], B, 1.2)
    c.line([(mx, y0), (mx, y1)], WH, 1.3); c.line([(x0, y0 + (y1 - y0) * 0.36), (x1, y0 + (y1 - y0) * 0.36)], WH, 1.3)
    c.rect(x0 - 4, y1 + 2, x1 + 4, y1 + 5, PALE, K, 0.4); snowcap(x0 - 3, x1 + 3, y1 + 2, 2.6)

# ---- house A: half-timbered, front gable
c.poly([(-8, 150), (62, 50), (132, 150), (132, 545), (-8, 545)], ICE, K, 0.8)
for y in (150, 240, 330): c.line([(-8, y), (132, y)], K, 3.2)
for x in (4, 32, 62, 94, 128): c.line([(x, 150), (x, 345)], K, 2.4)
for x0, x1 in ((4, 32), (94, 128)):
    for y0 in (150, 240): c.line([(x0, y0 + 90), (x1, y0)], K, 2); c.line([(x0, y0), (x1, y0 + 90)], K, 2)
for t in (0.33, 0.66): c.line([(62 - 70 * t, 50 + 100 * t), (62 + 70 * t, 50 + 100 * t)], K, 2.2)
c.line([(62, 50), (62, 150)], K, 2.2); c.line([(27, 150), (62, 84)], K, 1.8); c.line([(97, 150), (62, 84)], K, 1.8)
c.circ(62, 126, 11, WH, K, 0.6); c.circ(62, 126, 9, LIT); c.line([(53, 126), (71, 126)], WH, 1.2); c.line([(62, 117), (62, 135)], WH, 1.2)
for s in (-1, 1):                                                       # snow on the gable
    c.poly([(62, 44), (62 + s * 76, 152), (62 + s * 76, 160), (62, 54)], WH); c.line([(62, 54), (62 + s * 76, 160)], ICE, 1.0)
c.rect(96, 26, 110, 70, DEEP, K, 0.5); snowcap(95, 111, 26)
window(40, 172, 60, 222, LIT, G, "fiddler"); window(72, 172, 92, 222, None, G)
window(40, 262, 60, 312, None, G); window(72, 262, 92, 312, LIT, G, "star")
# ---- house B: brick, roof toward the street with two dormers
c.rect(132, 128, 276, 545, DEEP, K, 0.8)
for row, y in enumerate(range(132, 350, 5)):
    c.line([(133, y), (275, y)], IND, 0.5)
    for x in range(136 + (row % 2) * 6, 276, 12): c.line([(x, y), (x, y + 5)], IND, 0.5)
c.poly([(128, 130), (140, 66), (268, 66), (280, 130)], WH, K, 0.6)
for y in range(74, 130, 9):
    for x in range(136, 276, 9): c.arc(x + (y % 2) * 4, y, 4.5, 0.2, 2.9, ICE, 0.6, n=6)
for dx in (168, 240):
    c.poly([(dx - 16, 122), (dx - 16, 96), (dx, 80), (dx + 16, 96), (dx + 16, 122)], IND, K, 0.6)
    c.rect(dx - 9, 98, dx + 9, 120, LIT if dx < 200 else K, WH, 1.0); c.line([(dx, 98), (dx, 120)], WH, 1.0)
    c.poly([(dx - 19, 99), (dx, 76), (dx + 19, 99), (dx + 19, 93), (dx, 71), (dx - 19, 93)], WH)
c.rect(243, 30, 259, 68, BR, K, 0.5); snowcap(242, 260, 30)
for i in range(16): c.poly([(134 + i * 9, 130), (138 + i * 9, 130), (136 + i * 9, 135 + (i * 5) % 7)], WH)   # icicles
for fy, pat in ((146, (None, LIT, None)), (214, (LIT, None, LIT)), (282, (None, None, LIT))):
    for k, x in enumerate((152, 194, 236)):
        window(x, fy, x + 20, fy + 44, pat[k], None, ("cat", "lamp", "lamp", "star", "fiddler")[(k + fy) % 5])
# ---- house C: pale plaster, stepped gable
steps = [(276, 545), (276, 168), (290, 168), (290, 146), (304, 146), (304, 124), (318, 124), (318, 102), (332, 102), (332, 82),
         (356, 82), (356, 102), (370, 102), (370, 124), (384, 124), (384, 146), (398, 146), (398, 168), (410, 168), (410, 545)]
c.poly(steps, PALE, K, 0.8)
for i in range(1, len(steps) - 2, 2): snowcap(steps[i][0], steps[i + 1][0], steps[i][1], 4)
c.rect(363, 74, 377, 102, DEEP, K, 0.5); snowcap(362, 378, 74)
for y in range(176, 350, 14):
    for x in range(280 + (y % 28), 400, 34): c.line([(x, y), (x + 9, y)], ICE, 0.6)
c.rect(334, 112, 354, 142, K, WH, 1.2); c.line([(344, 112), (344, 142)], WH, 1.0); snowcap(332, 356, 145, 2.5)
window(300, 182, 322, 230, LIT, R, "lamp"); window(356, 182, 378, 230, None, R)
window(300, 270, 322, 318, None, R); window(356, 270, 378, 318, LIT, R, "cat")

# ---- instruments
def violin(x, y, h, col, edge=K):
    """frontal fiddle hanging from its scroll at (x, y)"""
    c.circ(x, y + h * 0.03, h * 0.035, edge); c.line([(x, y), (x, y + h * 0.45)], edge, h * 0.05)
    c.ell(x, y + h * 0.56, h * 0.13, h * 0.13, 0, col, edge, 0.5); c.ell(x, y + h * 0.82, h * 0.17, h * 0.17, 0, col, edge, 0.5)
    c.rect(x - h * 0.1, y + h * 0.6, x + h * 0.1, y + h * 0.8, col)
    for s in (-1, 1): c.arc(x + s * h * 0.13, y + h * 0.68, h * 0.05, 1.57 - s * 1.57 + 1.57, 1.57 - s * 1.57 + 4.71, edge, 0.5, n=6)
    for s in (-1, 1): c.line([(x + s * h * 0.07, y + h * 0.64), (x + s * h * 0.06, y + h * 0.76)], edge, 0.5)
    c.line([(x, y + h * 0.4), (x, y + h * 0.88)], edge, h * 0.035); c.line([(x - h * 0.05, y + h * 0.73), (x + h * 0.05, y + h * 0.73)], edge, 0.8)
def brass(pts, w): c.line(pts, K, w + 1.4); c.line(pts, OR, w); c.line([(x, y - w * 0.25) for x, y in pts], WH, 0.5)
def shop(x0, x1, name, wx0, wx1, door):
    c.rect(x0, 350, x1, 545, K); c.rect(x0 + 3, 354, x1 - 3, 374, DEEP, Y, 0.7)
    c.text((x0 + x1) / 2, 364.5, name, 10.5, Y, font=BOLD); snowcap(x0 + 1, x1 - 1, 350, 4)
    c.rect(wx0, 384, wx1, 528, Y); c.glow((wx0 + wx1) / 2, 440, (wx1 - wx0) * 0.3, WH, 0.75, ry=45)
    dx0, dx1 = door
    c.rect(dx0, 392, dx1, 545, G if x0 < 100 else (R if x0 < 200 else IND), WH, 0.6); c.rect(dx0 + 5, 400, dx1 - 5, 452, LIT, K, 0.6)
    c.line([((dx0 + dx1) / 2, 400), ((dx0 + dx1) / 2, 452)], K, 0.8); c.circ(dx1 - 5, 476, 1.6, Y, K, 0.4)
    c.rect(dx0 + 5, 490, dx1 - 5, 535, None, K, 0.6)
def panes(wx0, wx1, n):
    c.rect(wx0, 384, wx1, 528, None, WH, 1.6); c.line([(wx0, 402), (wx1, 402)], WH, 1.2)
    for i in range(1, n): c.line([(wx0 + (wx1 - wx0) * i / n, 384), (wx0 + (wx1 - wx0) * i / n, 528)], WH, 1.4)
# A: the violin maker
shop(-8, 132, "GEIGENBAU", 4, 92, (100, 127))
c.line([(4, 408), (92, 408)], K, 1.2)
for i, x in enumerate((15, 31, 48, 65, 81)): violin(x, 409, (46, 50, 44, 54, 47)[i], (WOOD, BR, OR, mix(WOOD, BR, 0.5), WH)[i])
c.line([(4, 482), (92, 482)], K, 2)
violin(78, 458, 70, BR); c.line([(78, 524), (78, 528)], K, 1)          # a cello on its spike
c.circ(26, 494, 6.5, K); c.poly([(10, 528), (14, 504), (38, 504), (44, 528)], K)   # the maker at his bench
c.ell(47, 512, 9, 5, -0.3, WH, K, 0.6); c.line([(38, 512), (60, 506)], K, 1.5); c.rect(40, 520, 92, 528, K)
for i in range(4): c.line([(8 + i * 3, 418), (10 + i * 3, 478)], K if i % 2 else BR, 0.8)
panes(4, 92, 2)
# B: brass
shop(132, 276, "HORN & TROMPETE", 138, 226, (236, 268))
for y in (414, 432):
    brass([(146, y), (190, y)], 2); c.poly([(190, y - 2), (204, y - 7), (204, y + 7), (190, y + 2)], OR, K, 0.6); c.rect(160, y - 4, 172, y + 4, OR, K, 0.5)
    for k in range(3): c.line([(162 + k * 4, y - 4), (162 + k * 4, y - 8)], K, 1.4)
for r in (19, 15, 11): c.circ(166, 478, r, None, K, 3.4); c.circ(166, 478, r, None, OR, 2)
c.poly([(180, 492), (198, 478), (204, 506), (190, 512)], OR, K, 0.7); c.ell(201, 492, 4, 15, -0.2, BR, K, 0.6)
c.poly([(207, 528), (207, 470), (212, 448), (224, 448), (222, 470), (222, 528)], OR, K, 0.7); c.ell(217, 447, 9, 4, 0, OR, K, 0.7); c.ell(217, 447, 6, 2.2, 0, K)
c.rect(140, 506, 160, 528, R, K, 0.6)
for i in range(5): c.line([(140 + i * 5, 506), (142.5 + i * 5, 528), (145 + i * 5, 506)], WH, 0.6)
c.line([(210, 392), (150, 400)], K, 1.2); brass([(214, 388), (214, 440)], 1.6)
panes(138, 226, 2)
# C: pianos
shop(276, 410, "KLAVIERE", 312, 396, (282, 306))
c.rect(322, 462, 390, 528, K); c.rect(322, 488, 390, 494, WH)
for i in range(1, 17): c.line([(322 + i * 4, 488), (322 + i * 4, 494)], K, 0.6)
for i in range(16):
    if i % 7 not in (2, 6): c.rect(325 + i * 4, 488, 327 + i * 4, 491.5, K)
c.poly([(340, 484), (372, 484), (370, 466), (342, 466)], WH, K, 0.5); c.line([(356, 466), (356, 484)], K, 0.5)
for yy in (471, 476, 481): c.line([(345, yy), (353, yy)], K, 0.4); c.line([(359, yy), (367, yy)], K, 0.4)
c.poly([(326, 462), (331, 440), (336, 462)], BR, K, 0.6); c.line([(331, 460), (334, 444)], R, 1.0); c.circ(334, 445, 1.3, R)   # metronome
c.circ(378, 444, 6.5, WH, K, 0.6); c.poly([(369, 462), (372, 451), (384, 451), (387, 462)], WH, K, 0.6)   # a bust on the lid
for a in range(7): c.circ(378 + 7 * math.cos(3.4 + a * 0.45), 443 + 6 * math.sin(3.4 + a * 0.45), 2.2, WH, K, 0.4)
for i in range(6):                                                      # a paper garland of notes
    x = 320 + i * 13; y = 417 + 5 * math.sin(i * 1.1 + 1)
    quaver(c, x, y, 12, R if i == 3 else K, 0.2 * math.sin(i * 2.0))
c.arc(354, 380, 60, 0.55, 2.6, K, 0.5, n=20)
panes(312, 396, 2)
# hanging signs on iron brackets
for bx, kind in ((132, "v"), (276, "h")):
    c.line([(bx - 14, 316), (bx + 14, 316)], K, 1.6); c.arc(bx, 316, 9, 3.14, 6.28, K, 0.9, n=10); c.line([(bx, 316), (bx, 322)], K, 0.8)
    if kind == "v": violin(bx, 322, 27, Y, K)
    else: c.circ(bx, 334, 9, None, K, 3.6); c.circ(bx, 334, 9, None, Y, 2.2); c.poly([(bx + 5, 340), (bx + 15, 336), (bx + 13, 348)], Y, K, 0.6)
    snowcap(bx - 14, bx + 14, 315, 2.5)
# ---- street: snow, light spilling out, lamp, passers-by
c.rect(0, 545, 400, 600, WH)
for wx0, wx1 in ((4, 92), (138, 226), (312, 396), (102, 125), (240, 264)):
    c.poly([(wx0, 545), (wx1, 545), (wx1 + 14, 580), (wx0 - 14, 580)], mix(Y, WH, 0.55))
for _ in range(240):
    x, y = random.uniform(0, 400), random.uniform(547, 600); c.line([(x, y), (x + random.uniform(4, 12), y)], ICE if y < 585 else B, 0.6)
c.poly([(0, 588), (400, 584), (400, 600), (0, 600)], ICE); c.line([(0, 588), (400, 584)], B, 0.8)
for i in range(22): c.ell(20 + i * 17, 570 + 3 * math.sin(i) + (i % 2) * 4, 2.6, 1.3, 0, ICE)       # footprints
lx = 290
c.line([(lx, 572), (lx, 420)], K, 3); c.line([(lx - 5, 572), (lx + 5, 572)], K, 3); c.line([(lx - 1, 570), (lx - 1, 424)], ICE, 0.6)
c.glow(lx, 408, 20, Y, 0.85); c.poly([(lx - 7, 420), (lx + 7, 420), (lx + 9, 398), (lx - 9, 398)], LIT, K, 0.8)
c.poly([(lx - 11, 398), (lx, 388), (lx + 11, 398)], K); snowcap(lx - 9, lx + 9, 392, 3)
def walker(x, h, d=1):
    c.line([(x - 3 * d, 574 - h * 0.45), (x - 7 * d, 574)], K, 3.2); c.line([(x + 1 * d, 574 - h * 0.45), (x + 7 * d, 574)], K, 3.2)
    c.poly([(x - 7, 574 - h * 0.4), (x - 5, 574 - h * 0.84), (x + 5, 574 - h * 0.84), (x + 7, 574 - h * 0.4)], K)
    c.circ(x + d, 574 - h * 0.92, h * 0.09, K); c.line([(x - 5, 574 - h * 0.95), (x + 6, 574 - h * 0.95)], K, 2)
    c.line([(x, 574 - h * 0.83), (x + 6 * d, 574 - h * 0.86)], R, 2.2)
walker(196, 54)                                                         # a cellist going home, red case on her back
c.poly([(176, 566), (172, 544), (178, 530), (182, 512), (188, 512), (191, 530), (194, 546), (190, 566)], R, K, 0.8)
c.line([(180, 532), (189, 532)], K, 0.6); c.line([(177, 548), (192, 548)], K, 0.6); snowcap(182, 188, 512, 2)
walker(60, 34, -1); c.line([(66, 552), (96, 566)], K, 0.6)               # child with a sledge and a small tree
c.line([(92, 570), (122, 570)], K, 1.8); c.line([(96, 564), (118, 564)], BR, 2.2)
for x in (98, 116): c.line([(x, 564), (x, 570)], K, 1)
for i in range(4): c.poly([(96 + i * 5, 563), (124, 552 + i * 3), (124, 562)], G, K, 0.4)
for _ in range(230):
    x, y = random.uniform(0, 400), random.uniform(0, 600)
    c.circ(x, y, random.choice([0.6, 0.8, 1.1]), WH if y < 545 else ICE)
c.save()
