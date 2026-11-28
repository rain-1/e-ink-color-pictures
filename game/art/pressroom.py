"""pressroom — the heart of the house: hand press, type cabinet, ink shelf, desk with the almanac.
Variants: jar_r / jar_b / jar_y / jar_g (one jar filled each), printed (a sheet on the press bed)."""
import math
from kit import *

WOOD, WOOD_D, WOOD_L = mix(R, Y, .45), mix(R, K, .5), mix(WH, Y, .3)
WAIN, FLOOR = mix(G, WH, .25), mix(WH, R, .14)

def draw(variant=None):
    rng = np.random.default_rng(11)
    a = Art(mix(WH, Y, .07), crisp=True); c = a.c
    FL = 430
    # ---- back wall: plaster with flecks, wainscot, beams
    for i in range(500):
        x, y = rng.uniform(0, W), rng.uniform(40, 300)
        line(c, [(x, y), (x + rng.uniform(2, 6), y + rng.uniform(-1, 1))], mix(WH, K, .3), .7)
    c.rectangle([0, 300 * S, W * S, FL * S], fill=WAIN)
    for x in range(0, W, 26):
        line(c, [(x, 304), (x, FL)], K, 1.0)
        for k in range(3):
            xx = x + rng.uniform(4, 22); y0 = rng.uniform(306, 400)
            line(c, [(xx, y0), (xx + rng.uniform(-1, 1), y0 + rng.uniform(10, 26))], FOREST, .7)
    c.rectangle([0, 296 * S, W * S, 306 * S], fill=WOOD_D, outline=K, width=4)
    c.rectangle([0, 0, W * S, 34 * S], fill=WOOD_D, outline=K, width=4)
    for x in range(0, W, 9):
        line(c, [(x, 4 + (x * 7) % 11), (x + 14, 4 + (x * 7) % 11)], K, .7)
    for x in (128, 528, 728):
        c.rectangle([(x - 9) * S, 34 * S, (x + 9) * S, 298 * S], fill=WOOD_D, outline=K, width=4)
        for k in range(8):
            line(c, [(x - 5 + (k % 3) * 4, 44 + k * 31), (x - 5 + (k % 3) * 4, 64 + k * 31)], K, .7)
    # ---- floorboards toward a vanishing point
    c.rectangle([0, FL * S, W * S, H * S], fill=FLOOR)
    line(c, [(0, FL), (W, FL)], K, 1.6)
    for i in range(-14, 30):
        xb = i * 52; vx, vy = 400, 250
        tt = (FL - vy) / (H - vy)
        line(c, [(vx + (xb - vx) * tt, FL), (xb, H)], K, 1.0)
        for k in range(2):
            u = rng.uniform(.1, .95); y = FL + (H - FL) * u; tu = (y - vy) / (H - vy)
            x0 = vx + (xb - vx) * tu; x1 = vx + (xb + 52 - vx) * tu
            line(c, [(x0, y), (x1, y)], K, .8)
            disc(c, x0 + 3, y - 2, .9, K); disc(c, x0 + 3, y + 2.4, .9, K)

    # ---- window with the sea
    c.rectangle([150 * S, 96 * S, 262 * S, 232 * S], fill=WOOD_D, outline=K, width=4)
    c.rectangle([158 * S, 104 * S, 254 * S, 224 * S], fill=mix(B, WH, .55), outline=K, width=4)
    c.rectangle([158 * S, 176 * S, 254 * S, 224 * S], fill=mix(B, WH, .15))
    poly(c, [(158, 190), (200, 170), (254, 186), (254, 224), (158, 224)], mix(G, WH, .2), K, 1.0)
    for k in range(4):
        line(c, [(166 + k * 20, 180 + (k % 2) * 3), (180 + k * 20, 180 + (k % 2) * 3)], WH, .8)
    for k in range(3):
        ell(c, 185 + k * 16, 126 + (k % 2) * 4, 13, 5, WH)
    line(c, [(206, 104), (206, 224)], K, 2); line(c, [(158, 150), (254, 150)], K, 2)
    c.rectangle([146 * S, 232 * S, 266 * S, 240 * S], fill=WOOD_L, outline=K, width=4)
    poly(c, [(232, 232), (236, 214), (250, 214), (254, 232)], mix(R, K, .2), K, 1.0)          # pot of herbs on the sill
    for k in range(7):
        poly(c, leaf(243, 215, -1.57 + (k - 3) * .32, 15, 3, 5), G, K, .6)
    a.hot("window", 146, 92, 266, 242)

    # ---- drying lines hung with fresh sheets
    for (y0, sag, n, ph) in ((52, 16, 12, 0), (84, 12, 9, 30)):
        pts = [(x, y0 + sag * math.sin(x / W * math.pi)) for x in range(0, W + 1, 10)]
        line(c, pts, K, 1.0)
        for k in range(n):
            x = 40 + ph + k * (W - 80) / n
            if 292 < x < 530 and y0 > 60: continue
            y = y0 + sag * math.sin(x / W * math.pi); w_ = 36; h_ = 50; sk = rng.uniform(-3, 3)
            sheet = [(x, y), (x + w_, y + .6), (x + w_ + sk, y + h_), (x + sk, y + h_ - 1)]
            poly(c, sheet, WH, K, 1.0)
            for r_ in range(5):
                line(c, [(x + 5 + sk * r_ / 6, y + 9 + r_ * 8), (x + w_ - 5 + sk * r_ / 6 - (r_ == 4) * 10, y + 9.4 + r_ * 8)], mix(WH, K, .45), .8)
            if k % 3 == 0:
                c.rectangle([(x + 8) * S, (y + 7) * S, (x + 20) * S, (y + 19) * S], outline=K, width=2)
            c.rectangle([(x + 4) * S, (y - 4) * S, (x + 8) * S, (y + 5) * S], fill=WOOD, outline=K, width=2)
            c.rectangle([(x + w_ - 8) * S, (y - 4) * S, (x + w_ - 4) * S, (y + 5) * S], fill=WOOD, outline=K, width=2)

    # ---- stairs up at the left (to the study)
    for k in range(9):
        x0 = 6 + k * 11; y = FL - 14 - k * 40
        if y < 30: break
        poly(c, [(x0, y), (x0 + 86 - k * 4, y), (x0 + 92 - k * 4, y + 12), (x0 - 6, y + 12)], WOOD_L, K, 1.3)
        line(c, [(x0 + 4, y + 6), (x0 + 80 - k * 4, y + 6)], WOOD_D, .7)
    line(c, [(0, FL - 6), (104, 34)], K, 5); line(c, [(0, FL - 6), (104, 34)], WOOD, 2.6)
    line(c, [(96, FL), (190 - 70, 34)], K, 5); line(c, [(96, FL), (120, 34)], WOOD, 2.6)
    a.hot("stairs", 0, 34, 124, 440)

    # ---- type cabinet under the window
    cx0, cx1 = 146, 282
    poly(c, [(cx0, 262), (cx1, 262), (cx1 + 6, 330), (cx0 - 6, 330)], WOOD_L, K, 1.5)     # sloped case of sorts
    for r_ in range(5):
        y = 268 + r_ * 12
        for k in range(10):
            x = cx0 + 3 + k * 13.2
            c.rectangle([x * S, y * S, (x + 11.6) * S, (y + 10) * S], outline=K, width=2, fill=WH if (k * 3 + r_) % 4 else mix(WH, K, .3))
            if (k + r_) % 2 == 0:
                for d_ in range(3):
                    disc(c, x + 3 + d_ * 3, y + 5 + (d_ % 2), .9, K)
    c.rectangle([(cx0 - 6) * S, 330 * S, (cx1 + 6) * S, 474 * S], fill=WOOD, outline=K, width=5)
    for r_ in range(6):
        y = 336 + r_ * 22.5
        c.rectangle([cx0 * S, y * S, cx1 * S, (y + 19) * S], fill=WOOD_L, outline=K, width=3)
        c.rectangle([(cx0 + 56) * S, (y + 7) * S, (cx0 + 80) * S, (y + 12) * S], fill=K)
        c.rectangle([(cx0 + 8) * S, (y + 5) * S, (cx0 + 28) * S, (y + 14) * S], fill=WH, outline=K, width=2)
    a.hot("typecase", 138, 258, 290, 476)

    # ---- the press
    def beam(x0, y0, x1, y1, col=WOOD):
        c.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=col, outline=K, width=5)
        if x1 - x0 > y1 - y0:
            for k in range(int((y1 - y0) / 7)):
                yy_ = y0 + 5 + k * 7
                line(c, [(x0 + 4 + rng.uniform(0, 20), yy_), (x1 - 4 - rng.uniform(0, 20), yy_ + rng.uniform(-1, 1))], WOOD_D, .7)
        else:
            for k in range(int((x1 - x0) / 6)):
                xx_ = x0 + 4 + k * 6
                line(c, [(xx_, y0 + 4 + rng.uniform(0, 30)), (xx_ + rng.uniform(-1, 1), y1 - 4 - rng.uniform(0, 30))], WOOD_D, .7)
    # shadow on the floor
    ell(c, 410, 522, 150, 16, mix(R, K, .6))
    beam(280, 498, 540, 520, WOOD_D)                                    # feet
    beam(306, 136, 334, 500); beam(486, 136, 514, 500)                  # cheeks
    beam(290, 112, 530, 146)                                            # cap
    poly(c, [(300, 112), (330, 88), (490, 88), (520, 112)], WOOD_D, K, 1.6)
    disc(c, 410, 82, 9, Y, K, 1.4); line(c, [(410, 91), (410, 100)], K, 2)
    text(c, (410, 129), "M  ·  SIX INKS  ·  M", font(11, "Bold"), K)
    beam(334, 206, 486, 230)                                            # head
    beam(334, 372, 486, 398)                                            # winter
    # screw and bar
    c.rectangle([400 * S, 146 * S, 420 * S, 206 * S], fill=mix(WH, K, .3), outline=K, width=4)
    for k in range(9):
        line(c, [(400, 150 + k * 6.4), (420, 154 + k * 6.4)], K, 1.2)
    c.rectangle([392 * S, 230 * S, 428 * S, 262 * S], fill=mix(WH, K, .45), outline=K, width=4)
    line(c, [(410, 246), (566, 282)], K, 7); line(c, [(410, 246), (566, 282)], mix(WH, K, .3), 3.6)
    line(c, [(540, 276), (584, 286)], K, 11); line(c, [(542, 276.5), (582, 285.5)], WOOD, 7)
    disc(c, 410, 246, 7, Y, K, 1.4)
    a.hot("lever", 500, 256, 596, 304)
    # hose and platen
    c.rectangle([378 * S, 262 * S, 442 * S, 300 * S], outline=K, width=5, fill=WOOD_L)
    line(c, [(378, 262), (442, 300)], K, 1.0); line(c, [(442, 262), (378, 300)], K, 1.0)
    beam(346, 300, 474, 322, WOOD_D)
    for x in (350, 470):
        line(c, [(x, 300), (x - (4 if x < 400 else -4), 266)], K, 1.4)
    # bed, forme of type, rails
    poly(c, [(326, 344), (494, 344), (512, 372), (308, 372)], mix(WH, K, .3), K, 1.6)
    poly(c, [(346, 347), (474, 347), (486, 368), (334, 368)], mix(WH, K, .65), K, 1.2)
    for r_ in range(4):
        for k in range(22):
            x = 342 + k * 6.2 + r_ * -1.2; y = 349.5 + r_ * 4.6
            if (k * 7 + r_ * 3) % 5:
                c.rectangle([x * S, y * S, (x + 4) * S, (y + 3) * S], fill=WH)
    c.rectangle([300 * S, 398 * S, 520 * S, 408 * S], fill=WOOD_D, outline=K, width=4)
    # ink balls hanging on the right cheek, ink slab on a stand
    for (x, y) in ((528, 330), (546, 350)):
        line(c, [(x, y - 26), (x, y - 8)], K, 4); line(c, [(x, y - 26), (x, y - 8)], WOOD, 2)
        c.pieslice([(x - 12) * S, (y - 14) * S, (x + 12) * S, (y + 10) * S], 0, 180, fill=K)
        c.rectangle([(x - 10) * S, (y - 8) * S, (x + 10) * S, (y - 2) * S], fill=WOOD_L, outline=K, width=3)
    line(c, [(514, 300), (552, 300)], K, 2)
    if variant == "printed":
        poly(c, [(352, 326), (468, 326), (482, 370), (338, 370)], WH, K, 1.4)
        poly(c, [(362, 331), (458, 331), (468, 352), (352, 352)], mix(B, WH, .4), K, .8)
        disc(c, 430, 339, 5, Y, K, .7)
        poly(c, [(356, 352), (392, 338), (424, 348), (464, 344), (468, 352)], G, K, .7)
        poly(c, [(396, 346), (404, 338), (412, 346)], R, K, .7)
        for k in range(3):
            line(c, [(356 - k * 2, 357 + k * 4), (466 + k * 2 - (k == 2) * 30, 357 + k * 4)], K, .9)
    a.hot("press", 290, 84, 532, 524)
    a.hot("bed", 318, 322, 502, 376)

    # ---- ink shelf: four jars  (R, B, Y, G left to right)
    c.rectangle([546 * S, 196 * S, 716 * S, 204 * S], fill=WOOD, outline=K, width=4)
    for x in (560, 702):
        poly(c, [(x - 4, 204), (x + 4, 204), (x, 224)], WOOD_D, K, 1.0)
    order = [("r", R), ("b", B), ("y", Y), ("g", G)]
    for k, (nm, col) in enumerate(order):
        x = 571 + k * 40; full = variant == "jar_" + nm
        c.rounded_rectangle([(x - 14) * S, 152 * S, (x + 14) * S, 196 * S], radius=14, fill=col if full else WH, outline=K, width=5)
        c.rectangle([(x - 10) * S, 142 * S, (x + 10) * S, 153 * S], fill=mix(WH, K, .3), outline=K, width=4)
        c.rectangle([(x - 9) * S, 166 * S, (x + 9) * S, 184 * S], fill=WH, outline=K, width=3)
        # label marks: sun, leaf, flame, wave are too fussy at this size - simple strokes
        marks = {"r": [(x - 5, 180), (x, 169), (x + 5, 180)], "b": [(x - 6, 177), (x - 2, 172), (x + 2, 177), (x + 6, 172)],
                 "y": [(x - 5, 175), (x + 5, 175)], "g": [(x, 181), (x, 170)]}[nm]
        line(c, marks, K, 1.3)
        if nm == "y": line(c, [(x, 170), (x, 180)], K, 1.3)
        if nm == "g": poly(c, leaf(x, 176, -.6, 7, 2.4, 5), K)
        if not full:
            line(c, [(x - 9, 158), (x - 9, 164)], mix(WH, K, .4), .8)
        else:
            line(c, [(x - 9, 157), (x - 9, 164)], WH, 1.2)
        a.hot("jar_" + nm, x - 18, 138, x + 18, 200)
    # ---- a framed proverb above the shelf
    c.rectangle([566 * S, 60 * S, 696 * S, 120 * S], fill=WH, outline=K, width=6)
    c.rectangle([572 * S, 66 * S, 690 * S, 114 * S], outline=K, width=2)
    text(c, (631, 81), "Dawn, noon,", font(12), K); text(c, (631, 98), "dusk and night.", font(12), K)
    a.hot("proverb", 562, 56, 700, 124)

    # ---- desk with the almanac, lamp, quill; stool
    dx0, dx1, dy = 546, 722, 352
    poly(c, [(dx0 - 8, dy), (dx1 + 8, dy), (dx1 + 16, dy + 14), (dx0 - 16, dy + 14)], WOOD_L, K, 1.5)
    c.rectangle([(dx0 - 12) * S, (dy + 14) * S, (dx1 + 12) * S, (dy + 46) * S], fill=WOOD, outline=K, width=5)
    c.rectangle([(dx0 + 40) * S, (dy + 20) * S, (dx1 - 40) * S, (dy + 40) * S], fill=WOOD_L, outline=K, width=3)
    disc(c, (dx0 + dx1) / 2, dy + 30, 3, Y, K, 1.0)
    for x in (dx0 - 6, dx1 - 4):
        c.rectangle([x * S, (dy + 46) * S, (x + 10) * S, 484 * S], fill=WOOD_D, outline=K, width=4)
    # open book
    bx, by = 624, dy - 4
    poly(c, [(bx - 44, by - 2), (bx, by + 3), (bx + 44, by - 2), (bx + 48, by + 9), (bx, by + 14), (bx - 48, by + 9)], mix(R, K, .25), K, 1.3)
    poly(c, [(bx - 42, by - 6), (bx - 20, by - 9), (bx, by - 3), (bx, by + 9), (bx - 44, by + 5)], WH, K, 1.1)
    poly(c, [(bx + 42, by - 6), (bx + 20, by - 9), (bx, by - 3), (bx, by + 9), (bx + 44, by + 5)], WH, K, 1.1)
    for k in range(3):
        line(c, [(bx - 38, by - 3 + k * 3.4), (bx - 6, by + 1 + k * 3)], K, .7); line(c, [(bx + 38, by - 3 + k * 3.4), (bx + 6, by + 1 + k * 3)], K, .7)
    line(c, [(bx + 2, by + 6), (bx + 6, by + 22)], R, 2)                         # ribbon
    a.hot("almanac", bx - 56, by - 20, bx + 56, by + 24)
    # oil lamp
    lx = 700
    poly(c, [(lx - 10, dy), (lx + 10, dy), (lx + 6, dy - 12), (lx - 6, dy - 12)], Y, K, 1.2)
    poly(c, [(lx - 6, dy - 12), (lx + 6, dy - 12), (lx + 8, dy - 26), (lx + 3, dy - 40), (lx - 3, dy - 40), (lx - 8, dy - 26)], WH, K, 1.1)
    poly(c, leaf(lx, dy - 14, -1.57, 13, 3, 5), Y, K, .6)
    # quill in a pot
    poly(c, [(566, dy), (582, dy), (580, dy - 12), (568, dy - 12)], K)
    poly(c, leaf(574, dy - 10, -1.2, 40, 6, 8), WH, K, 1.0); line(c, [(574, dy - 10), (588, dy - 46)], K, .8)
    # stool
    ell(c, 640, 470, 30, 8, WOOD_L, K, 1.4)
    for x in (618, 640, 662):
        line(c, [(x, 476), (x + (x - 640) * .3, 530)], K, 4.4); line(c, [(x, 476), (x + (x - 640) * .3, 530)], WOOD, 2.2)

    # ---- doorway to the kitchen at the right
    poly(c, [(738, 150), (800, 138), (800, 452), (738, FL)], K)
    poly(c, [(746, 160), (800, 150), (800, 440), (746, FL - 2)], mix(WH, Y, .4))
    poly(c, [(760, 300), (800, 296), (800, 440), (760, 428)], mix(R, K, .5), K, 1.0)   # a glimpse of the range
    for k in range(4):
        line(c, [(764, 320 + k * 26), (800, 318 + k * 28)], K, .9)
    line(c, [(770, 200), (800, 196)], K, 1.2)
    for k in range(3):                                                           # hanging pans
        disc(c, 774 + k * 11, 214 + (k % 2) * 4, 5, mix(R, Y, .5), K, 1.0)
    a.hot("kitchen", 736, 140, 800, 452)

    # ---- foreground: reams of paper tied with string, a bucket, a broom
    for k in range(3):
        y = 560 - k * 16
        poly(c, [(40 - k * 3, y), (150 + k * 2, y + 4), (160 + k * 2, y + 22), (30 - k * 3, y + 18)], WH, K, 1.3)
        for r_ in range(3):
            line(c, [(34 - k * 3, y + 6 + r_ * 4), (156 + k * 2, y + 10 + r_ * 4)], mix(WH, K, .4), .7)
    line(c, [(92, 526), (96, 584)], K, 1.2); line(c, [(30, 548), (162, 556)], K, 1.2)
    poly(c, [(216, 520), (262, 520), (256, 566), (222, 566)], mix(WH, K, .3), K, 1.4)
    ell(c, 239, 520, 23, 6, mix(B, K, .4), K, 1.2); c.arc([216 * S, 494 * S, 262 * S, 540 * S], 180, 360, fill=K, width=4)
    line(c, [(216, 536), (262, 536)], K, 1.0); line(c, [(219, 552), (259, 552)], K, 1.0)
    line(c, [(770, 300), (752, 560)], K, 4); line(c, [(770, 300), (752, 560)], WOOD, 2)
    poly(c, [(738, 556), (768, 560), (776, 598), (726, 594)], mix(Y, WH, .3), K, 1.3)
    for k in range(8):
        line(c, [(742 + k * 3.4, 560), (730 + k * 5.6, 594)], K, .7)
    a.hot("out", 180, 560, 700, 600)
    a.finish("pressroom", variant)

for v in (None, "jar_r", "jar_b", "jar_y", "jar_g", "printed"):
    draw(v)
