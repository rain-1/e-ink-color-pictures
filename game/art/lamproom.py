"""The lantern room at the top of the lighthouse. Base = lamp unlit; variant `lit`."""
import math, sys, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from glyphs import glyph, NAMES

BRASS, BRASS_D, BRASS_L = mix(Y, K, .2), mix(Y, K, .5), mix(Y, WH, .35)
WOOD, WOOD_D = mix(R, K, .6), mix(R, K, .82)
LX, LY = 400, 205           # lens centre
DX, DY = 400, 472           # dial centre
HOR = 238

def star4(c, x, y, r, col):
    poly(c, [(x, y - r), (x + r * .22, y - r * .22), (x + r, y), (x + r * .22, y + r * .22), (x, y + r), (x - r * .22, y + r * .22), (x - r, y), (x - r * .22, y - r * .22)], col)

def draw(variant=None):
    lit = variant == "lit"
    rng = np.random.default_rng(404)
    a = Art(WH, crisp=True)
    # ---------- view through the glass: sky, sea
    yy, xx = np.mgrid[0:H * S, 0:W * S].astype(np.float32)
    X, Yv = xx / S, yy / S
    n = fbm(7, 110 * S, 3, W * S, H * S)
    t = np.clip((Yv - 60) / (HOR - 60) + (n - .5) * .25, 0, 1)[..., None]
    sky = np.array(mix(B, WH, .45), np.float32) * (1 - t) + np.array(mix(WH, Y, .22), np.float32) * t
    ts = np.clip((Yv - HOR) / 110, 0, 1)[..., None]
    sea = np.array(mix(B, WH, .3), np.float32) * (1 - ts) + np.array(mix(B, K, .15), np.float32) * ts
    img = np.where((Yv > HOR)[..., None], sea, sky)
    a.col = Image.fromarray(np.clip(img, 1, 254).astype(np.uint8)); c = a.c = ImageDraw.Draw(a.col)
    for i in range(7):                                 # clouds
        x, y, s_ = rng.uniform(0, W), rng.uniform(86, 190), rng.uniform(.7, 1.3)
        for k in range(6):
            ell(c, x + (k - 2.5) * 16 * s_, y + (k % 2) * 4, 17 * s_, 7 * s_, WH)
        line(c, [(x - 40 * s_, y + 9 * s_), (x + 40 * s_, y + 9 * s_)], K, .8)
        line(c, [(x - 26 * s_, y + 13 * s_), (x + 20 * s_, y + 13 * s_)], K, .8)
    line(c, [(0, HOR), (W, HOR)], K, 1.0)
    for (x0, x1, hh) in ((40, 190, 16), (150, 260, 9), (610, 800, 20)):      # far headlands
        pts = [(x0 + (x1 - x0) * k / 20, HOR - hh * math.sin(math.pi * k / 20) * (1 + .3 * math.sin(k * 1.3))) for k in range(21)]
        poly(c, pts, mix(G, K, .45), K, .9)
    for i in range(170):                               # wave dashes
        y = HOR + 4 + rng.uniform(0, 1) ** 1.6 * 110; x = rng.uniform(0, W); L_ = 5 + (y - HOR) * .16
        line(c, [(x, y), (x + L_, y)], WH if rng.random() < .65 else K, .9)
    bx, by = 566, HOR + 20                              # a sailing boat
    poly(c, [(bx - 14, by), (bx + 14, by), (bx + 9, by + 6), (bx - 9, by + 6)], K)
    poly(c, [(bx, by - 2), (bx, by - 26), (bx + 13, by - 2)], WH, K, .8); poly(c, [(bx - 2, by - 2), (bx - 2, by - 20), (bx - 11, by - 2)], WH, K, .8)
    for (x, y, s_) in ((120, 130, 1.2), (150, 112, .9), (690, 150, 1.1), (300, 96, .8)):   # gulls
        line(c, bez((x - 9 * s_, y - 2), (x - 5 * s_, y - 7 * s_), (x - 2, y - 4), (x, y)), K, 1.3)
        line(c, bez((x, y), (x + 2, y - 5 * s_), (x + 6 * s_, y - 7 * s_), (x + 10 * s_, y - 1)), K, 1.3)

    # ---------- beams (behind the lattice so the glass reads in front)
    if lit:
        for sg in (-1, 1):
            for k in range(-16, 17):
                th = math.radians(k * 1.25 + 4)
                if k % 2 == 0:
                    p0 = (LX + sg * 60, LY + 60 * math.tan(th))
                    e1 = (LX + sg * 520, LY + 520 * math.tan(th - .009)); e2 = (LX + sg * 520, LY + 520 * math.tan(th + .009))
                    poly(c, [p0, e1, e2], Y)
            for k in range(-5, 6):
                th = math.radians(k * 3.4 + 4)
                line(c, [(LX + sg * 70, LY + 70 * math.tan(th)), (LX + sg * 520, LY + 520 * math.tan(th))], WH, 1.6)

    # ---------- diamond lattice + mullions
    for k in range(-20, 40):
        line(c, [(k * 40, 60), (k * 40 + 190, 350)], K, .9)
        line(c, [(k * 40, 60), (k * 40 - 190, 350)], K, .9)
    for th in (-78, -62, -45, -28, 28, 45, 62, 78):
        x = 400 + 420 * math.sin(math.radians(th)); w_ = 5 + 4 * math.cos(math.radians(th))
        c.rectangle([(x - w_) * S, 56 * S, (x + w_) * S, 352 * S], fill=BRASS_D, outline=K, width=int(1.2 * S))
        line(c, [(x - w_ + 2.5, 60), (x - w_ + 2.5, 350)], BRASS_L, 1.2)
        for y in range(76, 350, 34):
            disc(c, x, y, 1.6, K)

    # ---------- dome above
    poly(c, [(0, 0), (W, 0), (W, 62), (0, 62)], mix(G, K, .62))
    for k in range(-12, 13):
        x = 400 + k * 38
        line(c, [(400 + k * 13, 0), (x, 62)], K, 1.1)
        line(c, [(400 + k * 13 + 3, 0), (x + 4, 62)], mix(G, WH, .15), .9)
    for y, w_ in ((20, .9), (40, .9)):
        line(c, [(0, y), (W, y)], K, w_)
    c.rectangle([0, 54 * S, W * S, 68 * S], fill=BRASS, outline=K, width=int(1.3 * S))
    for x in range(10, W, 26):
        disc(c, x, 61, 2.1, BRASS_D, K, .7)
    # a little hanging lantern-hook and vent
    disc(c, 400, 10, 16, BRASS_D, K, 1.2); disc(c, 400, 10, 8, K)

    # ---------- sill, wainscot, floor
    c.rectangle([0, 346 * S, W * S, 374 * S], fill=BRASS, outline=K, width=int(1.4 * S))
    line(c, [(0, 353), (W, 353)], BRASS_L, 1.4); line(c, [(0, 367), (W, 367)], K, .8)
    for x in range(14, W, 30):
        disc(c, x, 360, 2.2, BRASS_D, K, .7)
    c.rectangle([0, 374 * S, W * S, 474 * S], fill=mix(G, K, .35))
    for x in range(0, W, 22):
        line(c, [(x, 374), (x, 474)], K, .9)
        line(c, [(x + 3, 380), (x + 3, 470)], mix(G, WH, .2), .8)
        for j in range(2):
            y = rng.uniform(384, 462)
            line(c, [(x + 9 + j * 5, y), (x + 9 + j * 5, y + rng.uniform(8, 22))], K, .7)
    c.rectangle([0, 464 * S, W * S, 476 * S], fill=WOOD_D, outline=K, width=int(1.2 * S))
    poly(c, [(0, 476), (W, 476), (W, H), (0, H)], mix(Y, K, .36))
    fcx, fcy = 400, 440
    for k in range(-15, 16):                            # radial floorboards
        th = math.radians(90 + k * 5.6)
        r0 = (478 - fcy) / (.45 * math.sin(th))
        p0 = (fcx + r0 * math.cos(th), 478); p1 = (fcx + 1400 * math.cos(th), fcy + 1400 * math.sin(th) * .45)
        line(c, [p0, p1], K, 1.0)
    for r in (190, 300, 430, 600):
        pts = [(fcx + r * math.cos(math.radians(d_)), fcy + r * .45 * math.sin(math.radians(d_))) for d_ in range(0, 181, 4)]
        pts = [q for q in pts if q[1] >= 478]
        line(c, pts, K, .9)
    for i in range(160):                                # grain flecks and nail heads
        x, y = rng.uniform(0, W), rng.uniform(486, H)
        dx, dy = x - fcx, (y - fcy) / .45; L_ = math.hypot(dx, dy)
        line(c, [(x, y), (x + dx / L_ * 9, y + dy / L_ * 9 * .45)], K if rng.random() < .7 else mix(Y, WH, .3), .7)
    if lit:                                             # pool of light on the boards
        for k in range(0, 360, 6):
            th = math.radians(k)
            line(c, [(400 + 150 * math.cos(th), 560 + 26 * math.sin(th)), (400 + 240 * math.cos(th), 560 + 44 * math.sin(th))], Y, 1.2)

    # ---------- stair hatch, lower left
    poly(c, [(26, 596), (58, 506), (206, 506), (214, 596)], K)
    for k in range(5):                                  # steps going down into warm dark
        y = 520 + k * 16; x0 = 62 + k * 5 - k * 9; 
        poly(c, [(58 - k * 5 + 10, y), (200 + k * 1.5, y), (201 + k * 1.5, y + 9), (55 - k * 5 + 10, y + 9)], mix(Y, K, .55 + k * .08), None)
        line(c, [(58 - k * 5 + 10, y), (200 + k * 1.5, y)], mix(Y, WH, .2), 1.0)
    line(c, [(26, 596), (58, 506), (206, 506), (214, 596)], BRASS_D, 2.4)
    line(c, [(26, 596), (58, 506), (206, 506), (214, 596)], K, .9)
    for (x, y) in ((58, 506), (206, 506), (214, 590), (132, 506)):       # rail posts
        line(c, [(x, y), (x, y - 62)], K, 4.2); line(c, [(x, y), (x, y - 62)], BRASS, 2.2)
        disc(c, x, y - 64, 4.6, BRASS, K, 1.0)
    for pts in ([(58, 444), (132, 444), (206, 444), (214, 528)], [(58, 474), (132, 474), (206, 474), (214, 558)]):
        line(c, pts, K, 3.6); line(c, pts, BRASS_L, 1.6)
    a.hot("stairs_back", 20, 436, 222, 600)

    # ---------- stool, logbook, mug, oil can, rag, spyglass
    sx, sy = 640, 500
    for dx in (-26, 26, -16, 16):
        line(c, [(sx + dx * .8, sy + 6), (sx + dx * 1.25, sy + 78 - abs(dx) * .3)], K, 4.4)
        line(c, [(sx + dx * .8, sy + 6), (sx + dx * 1.25, sy + 78 - abs(dx) * .3)], WOOD, 2.2)
    line(c, [(sx - 28, sy + 46), (sx + 28, sy + 46)], K, 2.4)
    ell(c, sx, sy + 4, 40, 11, WOOD_D, K, 1.2); ell(c, sx, sy, 40, 11, WOOD, K, 1.2)
    bk = [(sx - 30, sy - 8), (sx + 8, sy - 14), (sx + 22, sy - 2), (sx - 16, sy + 5)]
    poly(c, [(x, y + 5) for x, y in bk], WH, K, .9); poly(c, bk, R, K, 1.1)
    line(c, [(sx - 20, sy - 6), (sx + 6, sy - 10)], WH, 1.2); line(c, [(sx - 16, sy - 2), (sx + 2, sy - 5)], WH, 1.0)
    mx, my = sx + 26, sy - 12                            # mug of tea
    c.rectangle([(mx - 7) * S, (my - 8) * S, (mx + 7) * S, (my + 6) * S], fill=WH, outline=K, width=int(1.1 * S))
    c.arc([(mx + 4) * S, (my - 5) * S, (mx + 13) * S, (my + 3) * S], -90, 90, fill=K, width=int(1.2 * S))
    line(c, [(mx - 7, my - 2), (mx + 7, my - 2)], B, 1.2)
    for k in range(2):
        line(c, bez((mx - 3 + k * 5, my - 11), (mx - 6 + k * 5, my - 17), (mx + k * 5, my - 20), (mx - 3 + k * 5, my - 27), 8), WH, 1.1)
    ox, oy = 728, 548                                    # oil can
    poly(c, [(ox - 16, oy + 22), (ox - 12, oy - 6), (ox + 12, oy - 6), (ox + 16, oy + 22)], BRASS, K, 1.2)
    poly(c, [(ox - 12, oy - 6), (ox - 4, oy - 20), (ox + 4, oy - 20), (ox + 12, oy - 6)], BRASS_D, K, 1.1)
    line(c, [(ox + 2, oy - 18), (ox + 34, oy - 40)], K, 3.0); line(c, [(ox + 2, oy - 18), (ox + 34, oy - 40)], BRASS_L, 1.2)
    c.arc([(ox - 30) * S, (oy - 10) * S, (ox - 8) * S, (oy + 16) * S], 90, 270, fill=K, width=int(1.6 * S))
    line(c, [(ox - 10, oy + 6), (ox + 10, oy + 6)], K, .8); text(c, (ox, oy + 13), "OIL", font(9, "Bold"), K)
    rag = [(762, 574), (790, 566), (798, 580), (786, 592), (760, 590)]
    poly(c, rag, WH, K, 1.0)
    for k in range(4):
        line(c, [(764 + k * 8, 576), (768 + k * 8, 588)], R, 1.2)
    gx, gy = 600, 340                                    # spyglass on the sill
    poly(c, [(gx, gy - 5), (gx + 46, gy - 7), (gx + 46, gy + 3), (gx, gy + 3)], BRASS, K, 1.0)
    poly(c, [(gx + 46, gy - 9), (gx + 78, gy - 10), (gx + 78, gy + 5), (gx + 46, gy + 5)], BRASS_D, K, 1.0)
    line(c, [(gx + 8, gy - 5), (gx + 8, gy + 3)], K, .8); line(c, [(gx + 60, gy - 9), (gx + 60, gy + 5)], K, .8)

    # ---------- pedestal
    px0, px1, py0, py1 = 292, 508, 352, 590
    c.rectangle([px0 * S, py0 * S, px1 * S, py1 * S], fill=BRASS)
    ell(c, 400, py1, 108, 13, BRASS, K, 1.3)
    c.rectangle([px0 * S, (py0) * S, px1 * S, (py1) * S], fill=BRASS)
    for x0, x1, col in ((px0, px0 + 20, BRASS_D), (px0 + 20, px0 + 34, mix(Y, K, .34)), (px1 - 34, px1 - 20, mix(Y, K, .34)), (px1 - 20, px1, BRASS_D), (px0 + 48, px0 + 58, BRASS_L)):
        c.rectangle([x0 * S, py0 * S, x1 * S, py1 * S], fill=col)
    line(c, [(px0, py0), (px0, py1)], K, 1.4); line(c, [(px1, py0), (px1, py1)], K, 1.4)
    c.arc([(400 - 108) * S, (py1 - 13) * S, (400 + 108) * S, (py1 + 13) * S], 0, 180, fill=K, width=int(1.4 * S))
    for y in (py0 + 16, py1 - 14):
        c.arc([(400 - 108) * S, (y - 12) * S, (400 + 108) * S, (y + 12) * S], 0, 180, fill=K, width=int(1.0 * S))
        for k in range(-5, 6):
            disc(c, 400 + k * 19, y + 11 * math.sqrt(max(0, 1 - (k * 19 / 108) ** 2)) - 6, 1.8, BRASS_D, K, .6)
    ell(c, 400, py0, 112, 14, BRASS_D, K, 1.4); ell(c, 400, py0 - 4, 112, 14, BRASS, K, 1.4)
    # the dial
    disc(c, DX, DY, 92, K); disc(c, DX, DY, 89, BRASS_D); disc(c, DX, DY, 84, K); disc(c, DX, DY, 82, WH)
    disc(c, DX, DY, 43, None, K, 1.2); disc(c, DX, DY, 40, None, K, .7)
    for k in range(8):
        th = k * math.pi / 4
        x, y = DX + 63 * math.sin(th), DY - 63 * math.cos(th)
        glyph(c, NAMES[k], x, y, 31, K, 1.25)
        a.hot("g%d" % k, x - 19, y - 19, x + 19, y + 19)
        t2 = th + math.pi / 8
        line(c, [(DX + 45 * math.sin(t2), DY - 45 * math.cos(t2)), (DX + 81 * math.sin(t2), DY - 81 * math.cos(t2))], K, .8)
    disc(c, DX, DY, 5, BRASS_D, K, 1.0)
    a.point("centre", DX, DY, 36)
    if lit:
        for (x, y, r) in ((312, 372, 9), (488, 380, 7), (350, 566, 6), (478, 548, 8), (64, 440, 7), (212, 470, 6), (742, 530, 6), (40, 61, 6), (760, 61, 6)):
            star4(c, x, y, r, WH)

    # ---------- the lens
    def hw(y):
        u = (y - LY) / 140
        return 98 * max(0, 1 - u * u) ** .42
    # cage base + cap
    poly(c, [(400 - 70, 348), (400 - 84, 334), (400 + 84, 334), (400 + 70, 348)], BRASS_D, K, 1.2)
    glass = [mix(B, WH, .72), WH, mix(G, WH, .7), WH] if not lit else [Y, WH, mix(Y, WH, .5), WH]
    ys = list(range(72, 336, 12))
    for i, y in enumerate(ys):
        h0, h1 = hw(y), hw(y + 12)
        if abs(y + 6 - LY) < 52: continue_ = True
        poly(c, [(LX - h0, y), (LX + h0, y), (LX + h1, y + 12), (LX - h1, y + 12)], glass[i % 4], K, .9)
        # prism facets
        for k in range(-6, 7):
            f0, f1 = k / 6.5, (k + .5) / 6.5
            line(c, [(LX + f0 * h0, y), (LX + f1 * h1, y + 12)], K if not lit else mix(R, Y, .6), .7)
    # bull's eye
    for r, col in ((54, K), (51, BRASS), (45, K), (43, glass[0]), (33, K), (31, WH), (22, K), (20, glass[2]), (10, K), (8, WH if not lit else Y)):
        disc(c, LX, LY, r, col)
    if lit:
        disc(c, LX, LY, 31, Y); disc(c, LX, LY, 20, WH); disc(c, LX, LY, 20, None, mix(R, Y, .5), 1.0); disc(c, LX, LY, 8, WH)
        for k in range(16):
            th = k * math.pi / 8
            line(c, [(LX + 24 * math.cos(th), LY + 24 * math.sin(th)), (LX + 42 * math.cos(th), LY + 42 * math.sin(th))], mix(R, Y, .5), 1.0)
        star4(c, LX, LY, 30, WH)
        # flame
        poly(c, bez((LX, LY + 9), (LX - 9, LY + 2), (LX - 3, LY - 6), (LX, LY - 13), 8) + bez((LX, LY - 13), (LX + 3, LY - 6), (LX + 9, LY + 2), (LX, LY + 9), 8), R)
    else:
        for k in range(8):
            th = k * math.pi / 4
            line(c, [(LX + 22 * math.cos(th), LY + 22 * math.sin(th)), (LX + 42 * math.cos(th), LY + 42 * math.sin(th))], K, .7)
        line(c, [(LX, LY + 7), (LX, LY - 3)], K, 1.6)            # the cold wick
    # brass ribs and bands of the cage
    for f in (-1, -.5, .5, 1):
        pts = [(LX + f * hw(y), y) for y in range(72, 337, 6)]
        line(c, pts, K, 4.4); line(c, pts, BRASS, 2.4)
    for y in (72, 336):
        line(c, [(LX - hw(y) - 3, y), (LX + hw(y) + 3, y)], K, 5); line(c, [(LX - hw(y) - 2, y), (LX + hw(y) + 2, y)], BRASS, 2.8)
    poly(c, [(LX - 44, 72), (LX - 16, 50), (LX + 16, 50), (LX + 44, 72)], BRASS_D, K, 1.2)
    disc(c, LX, 44, 9, BRASS, K, 1.2)
    a.hot("lamp", LX - 104, 44, LX + 104, 346)
    a.finish("lamproom", variant)

draw(None); draw("lit")
