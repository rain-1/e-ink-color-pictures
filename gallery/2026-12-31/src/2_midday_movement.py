"""Midday: the back of a pocket watch with the lid off — barrel, train, escapement and balance, in brass, steel and ruby."""
import math, random
from common import *
rnd = random.Random(17)
BRS = mix(Y, R, 0.5); DBR = mix(mix(Y, R, 0.3), K, 0.4); LY = mix(Y, WH, 0.5); ST = mix(B, WH, 0.65); DST = mix(B, K, 0.4); RUBY = R; DR = mix(R, K, 0.4)
c = C(K)
CX, CY, RM = 200, 300, 192
# ---- the case: engine-turned corners, knurled band, crown at the top
for i in range(90):
    a = math.pi * i / 90
    c.line([(200 + 420 * math.cos(a), 300 + 420 * math.sin(a)), (200 - 420 * math.cos(a), 300 - 420 * math.sin(a))], DBR if i % 2 else mix(Y, K, 0.55), 0.5)
for r in range(206, 330, 9): c.circ(CX, CY, r, None, K, 1.4)
c.poly([(182, 60), (218, 60), (214, 112), (186, 112)], BRS, K, 0.9); c.circ(200, 46, 26, BRS, K, 1.0)
for i in range(13): c.line([(176 + i * 4, 26), (176 + i * 4, 66)], K, 0.7)
c.circ(200, 28, 15, None, K, 2.2); c.circ(200, 28, 15, None, LY, 0.8)
c.circ(CX, CY, RM + 10, K); c.circ(CX, CY, RM + 8, ST)
for i in range(180): c.line([polar(CX, CY, RM + 1, i * math.pi / 90), polar(CX, CY, RM + 8, i * math.pi / 90 + 0.012)], K, 0.5)
# ---- the pillar plate, spotted all over with overlapping polish circles (perlage)
c.circ(CX, CY, RM, Y, K, 1.0)
for r in range(12, RM, 14):
    n = max(6, int(2 * math.pi * r / 13))
    for i in range(n): c.circ(*polar(CX, CY, r, 2 * math.pi * i / n + r), 7.5, None, mix(Y, R, 0.35) if (i + r) % 2 else WH, 0.6)
# ---- parts
def screw(x, y, r=4.2, a=None):
    a = rnd.uniform(0, 3.14) if a is None else a
    c.circ(x, y, r + 1, K); c.circ(x, y, r, B); c.circ(x - r * 0.25, y - r * 0.25, r * 0.45, mix(B, WH, 0.45))
    c.line([polar(x, y, -r, a), polar(x, y, r, a)], K, 1.0)
def jewel(x, y, r=5.5, screws=True):
    c.circ(x, y, r + 3.2, LY, K, 0.6); c.circ(x, y, r, RUBY, DR, 0.6); c.circ(x - r * 0.3, y - r * 0.3, r * 0.35, mix(R, WH, 0.6)); c.circ(x, y, 1.1, K)
    if screws:
        for k in range(3): screw(*polar(x, y, r + 7.5, k * 2.094 + 0.5), 2.0)
def gear(x, y, r, teeth, spokes, col=BRS, rot=0.0, hub=5, depth=3.2, pointed=False):
    pts = []
    for i in range(teeth):
        a = rot + 2 * math.pi * i / teeth; da = 2 * math.pi / teeth
        if pointed: pts += [polar(x, y, r - depth, a), polar(x, y, r + depth * 0.6, a + da * 0.75), polar(x, y, r - depth, a + da * 0.55)]
        else: pts += [polar(x, y, r - depth, a), polar(x, y, r, a + da * 0.2), polar(x, y, r, a + da * 0.5), polar(x, y, r - depth, a + da * 0.7)]
    c.poly([(px_ + 1.5, py_ + 2) for px_, py_ in pts], K); c.poly(pts, col, K, 0.8)
    c.circ(x, y, r - depth - 1.5, None, K, 0.4)
    rin = r - depth - max(4, r * 0.16)
    if spokes:                                                       # pierce the web, leaving curved spokes
        for k in range(spokes):
            a0, a1 = rot + 2 * math.pi * (k + 0.16) / spokes, rot + 2 * math.pi * (k + 0.84) / spokes
            c.poly(ring_seg(x, y, hub + 3.5, rin, a0, a1, 10), K)
            c.poly(ring_seg(x, y, hub + 4.3, rin - 0.8, a0 + 0.04, a1 - 0.04, 10), DBR)
    c.circ(x, y, hub + 2, col, K, 0.5); c.circ(x, y, hub * 0.5, ST, K, 0.5)
def bridge(pts, stripes=0.6, sw=7):
    """a plate screwed over the wheels, finished in diagonal stripes"""
    c.poly([(x + 2.2, y + 2.6) for x, y in pts], K)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in pts], fill=255)
    lay = Image.new("RGB", (W, H), Y); dl = ImageDraw.Draw(lay)
    for k in range(-80, 120):
        x0 = k * sw; col = LY if k % 2 else mix(Y, R, 0.12)
        dl.polygon([(x0 * S, 0), ((x0 + sw) * S, 0), ((x0 + sw + 600 * stripes) * S, H), ((x0 + 600 * stripes) * S, H)], fill=col)
    c.im.paste(lay, (0, 0), m); c.poly(pts, None, K, 0.9)
from PIL import Image, ImageDraw
def capsule(p0, p1, r0, r1, n=10):
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    return [polar(*p1, r1, a - math.pi / 2 + math.pi * i / n) for i in range(n + 1)] + [polar(*p0, r0, a + math.pi / 2 + math.pi * i / n) for i in range(n + 1)]
# positions of the train
BAR = (128, 216); CEN = (200, 300); THIRD = (276, 232); FOURTH = (300, 320); ESC = (264, 390); BAL = (166, 412); CROWN = (200, 142); RAT = (128, 216)
# mainspring barrel with its spring showing through the cut-outs
gear(*BAR, 70, 84, 0, BRS, 0.02); c.circ(*BAR, 60, K); c.circ(*BAR, 58.5, DST)
c.line([polar(*BAR, 9 + 47 * t, t * 2 * math.pi * 11) for t in [i / 900 for i in range(901)]], ST, 1.1)
for k in range(5): c.poly(ring_seg(*BAR, 0, 59, k * 1.2566 + 0.5, k * 1.2566 + 0.75, 4), BRS, K, 0.5)
c.circ(*BAR, 13, BRS, K, 0.7); c.poly([polar(*BAR, 6.5, math.pi / 4 + k * math.pi / 2) for k in range(4)], ST, K, 0.6)
# going train under the bridges
gear(*CEN, 56, 80, 5, BRS, 0.1, 7); gear(*THIRD, 40, 64, 5, BRS, 0.3, 5); gear(*FOURTH, 36, 60, 4, BRS, 0.0, 5)
gear(*ESC, 21, 15, 3, ST, 0.4, 3.5, 6, True)
# winding works: crown wheel and click
gear(*CROWN, 27, 30, 0, ST, 0.0, 6, 3.6); c.circ(*CROWN, 17, None, K, 0.5); [c.line([polar(*CROWN, 8, k * 0.524), polar(*CROWN, 22, k * 0.524 + 0.5)], DST, 0.5) for k in range(12)]; screw(*CROWN, 6, 0.6)
c.poly([(72, 132), (92, 126), (112, 140), (106, 148), (90, 138), (76, 142)], ST, K, 0.7); screw(78, 136, 3)
c.line([(76, 142), (60, 170), (66, 196)], ST, 1.6)
# bridges
bridge(capsule((152, 336), CEN, 15, 19), 0.5)                      # centre
bridge(capsule((338, 196), THIRD, 15, 17), -0.5); bridge(capsule((352, 300), FOURTH, 15, 17), -0.5)   # train fingers
bridge(capsule((306, 412), ESC, 11, 13), 0.7, 5)                                             # escape cock
jewel(*CEN, 7); jewel(*THIRD, 5.5); jewel(*FOURTH, 5.5); jewel(*ESC, 4.5, False); screw(304, 412, 3.4)
for x, y in ((152, 337), (338, 196), (352, 300)): screw(x, y, 5)
c.text(276, 152, "17", 13, K, font="DejaVuSerif-Bold.ttf"); c.text(276, 166, "JEWELS", 9, K, font="DejaVuSerif-Bold.ttf")
c.hourglass(40, 262, 19, K, WH, R, 0.1)                           # the maker's mark
# pallet fork between escape wheel and balance
px, py = 224, 398
c.poly([(px - 20, py + 4), (px, py - 5), (px + 22, py - 16), (px + 26, py - 9), (px + 4, py + 3), (px + 24, py + 12), (px + 20, py + 18), (px, py + 6), (px - 18, py + 12)], ST, K, 0.6)
c.poly([(px + 20, py - 18), (px + 27, py - 16), (px + 25, py - 8), (px + 18, py - 10)], RUBY, K, 0.4); c.poly([(px + 18, py + 10), (px + 25, py + 12), (px + 23, py + 20), (px + 16, py + 18)], RUBY, K, 0.4)
jewel(px, py, 3.2, False)
# balance: rim with timing screws, three arms, blued hairspring, cock with regulator
c.circ(*BAL, 60, K); c.circ(*BAL, 58.5, mix(Y, K, 0.6))
for i in range(60): c.line([polar(*BAL, 10, i * 0.1047), polar(*BAL, 58, i * 0.1047 + 0.25)], mix(Y, K, 0.4), 0.4)
for k in range(18):
    a = k * math.pi / 9 + 0.1; c.poly([polar(*BAL, 50, a - 0.045), polar(*BAL, 59, a - 0.045), polar(*BAL, 59, a + 0.045), polar(*BAL, 50, a + 0.045)], LY, K, 0.4)
c.circ(*BAL, 52, None, K, 6.6); c.circ(*BAL, 52, None, BRS, 5.2); c.circ(*BAL, 53.5, None, LY, 0.7)
for k in range(3): a = k * 2.094 + 0.8; c.line([BAL, polar(*BAL, 50, a)], K, 6); c.line([BAL, polar(*BAL, 50, a)], BRS, 4.6)
c.line([polar(*BAL, 6 + 30 * t, t * 2 * math.pi * 9) for t in [i / 700 for i in range(701)]], B, 1.0)
bridge(capsule((88, 416), BAL, 17, 14), 0.6, 5)
jewel(*BAL, 6, False); c.circ(*BAL, 13, None, K, 0.6)
c.line([BAL, polar(*BAL, 44, 4.1)], K, 3.4); c.line([BAL, polar(*BAL, 44, 4.1)], ST, 2.2); c.circ(*polar(*BAL, 44, 4.1), 3, ST, K, 0.5); jewel(*BAL, 5, False)
for k in range(9): a = 3.6 + k * 0.125; c.line([polar(*BAL, 66, a), polar(*BAL, 70 + (k % 4 == 0) * 3, a)], K, 0.7)
c.text(*polar(*BAL, 78, 3.55), "S", 9.5, K, font="DejaVuSerif-Bold.ttf"); c.text(*polar(*BAL, 78, 4.65), "F", 9.5, K, font="DejaVuSerif-Bold.ttf")
screw(86, 416, 6); screw(100, 330); screw(340, 380); screw(250, 478); screw(30, 340); screw(210, 150); screw(150, 482)
# engraving round the edge
c.text(262, 456, "ADJUSTED", 9, K, font="DejaVuSerif-Bold.ttf", spacing=1.2); c.text(60, 296, "No.", 9, K, font="DejaVuSerif-Bold.ttf"); c.text(64, 310, "311226", 9, K, font="DejaVuSerif-Bold.ttf")
c.save()
