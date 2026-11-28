"""cove — the little cove below the lighthouse.  Base = high tide (grotto drowned);
variant `low` = low tide (grotto open, blue shells and glass floats inside)."""
import math
import numpy as np
from shore_util import *

HOR = 232
GX, GF, GW, GT = 600, 404, 58, 288          # grotto: axis x, foot y, half-width, top y
HIGH_Y = 306                                # high-water line on the far cliff


def arch(scale=1.0, foot=GF):
    w_ = GW * scale; top = foot - (GF - GT) * scale
    return [(GX - w_, foot)] + [(GX + w_ * math.cos(t), top + w_ * .9 - w_ * .9 * math.sin(t)) for t in np.linspace(math.pi, 0, 26)] + [(GX + w_, foot)]


def beach_y(x):
    return 480 + 7 * math.sin(x / 85 + .6) + 4 * math.sin(x / 23)


def draw(variant):
    low = variant == "low"
    rng = np.random.default_rng(31)          # shared scenery
    rt = np.random.default_rng(77)           # tide-dependent bits only
    a = new_art([(0, mix(B, WH, .34)), (120, mix(B, WH, .68)), (190, (250, 250, 250)), (205, (250, 250, 250)), (236, mix(WH, Y, .22))], seed=12)
    c = a.c
    cloud(c, 320, 70, 1.0); cloud(c, 262, 150, .6, 5); cloud(c, 380, 190, .5, 5)
    for (x, y, s) in ((300, 118, 1.0), (334, 100, .8), (392, 140, .7), (250, 60, .7)):
        gull(c, x, y, s)

    # ---- open sea in the gap
    poly(c, [(180, HOR), (460, HOR), (460, 330), (180, 330)], mix(B, WH, .3))
    poly(c, [(180, HOR + 22), (460, HOR + 22), (460, 330), (180, 330)], mix(B, WH, .1))
    line(c, [(180, HOR), (460, HOR)], K, 1.0)
    sea_lines(c, rng, 60, 200, 440, HOR + 3, 300, WH, wmin=5, wmax=16)
    poly(c, [(352, HOR + 4), (352, HOR - 12), (363, HOR + 3)], WH, K, .9); line(c, [(346, HOR + 5), (366, HOR + 5)], K, 1.5)

    # ---- far cliff with the grotto
    fn = fbm(3, 70, 3, W, H)
    top = [(x, 62 - (x - 430) * .12 + 10 * (fn[40, min(x, W - 1)] - .5)) for x in range(430, 804, 6)]
    nose = [(425, GF - 2), (431, 300), (437, 232), (420, 150), (430, 62)]
    foot = [(800, 424), (425, GF - 2)]
    cl = nose + top + foot
    poly(c, cl, mix(Y, WH, .74))
    # shadow planes
    poly(c, [(430, 62), (420, 150), (437, 232), (431, 300), (425, GF - 2), (462, GF), (470, 300), (478, 232), (460, 150), (474, 60)], mix(Y, K, .16))
    for (x0, x1) in ((690, 730), (760, 800)):
        poly(c, [(x0, 40), (x1, 36), (x1 + 10, 424), (x0 + 16, 420)], mix(Y, WH, .5))
    def on_far(x, y):
        return 432 < x < 800 and (62 - (x - 430) * .12 + 14) < y < GF + (x - 425) * .053 - 4 and (abs(x - GX) > GW + 12 or y < GT - 14)
    strata(c, rng, 432, 800, 80, 410, 5, 13, K, on_far)
    for i in range(34):                       # vertical cracks
        x = rng.uniform(440, 795); y = rng.uniform(90, 380)
        if not on_far(x, y) or not on_far(x, y + 26): continue
        line(c, [(x, y), (x + rng.uniform(-4, 4), y + 12), (x + rng.uniform(-5, 5), y + rng.uniform(18, 30))], K, 1.0)
    line(c, nose, K, 1.5)
    # grass cap
    cap = top + [(x, y + 15 + 5 * math.sin(x / 9)) for x, y in top[::-1]]
    poly(c, cap, G); line(c, top, K, 1.3)
    line(c, [(x, y + 15 + 5 * math.sin(x / 9)) for x, y in top], K, 1.0)
    for x, y in top[::2]:
        tuft(c, x, y + 1, rng.uniform(5, 9), rng, K, 3)
    for i in range(12):                       # nesting ledges: little white birds
        x = rng.uniform(460, 780); y = rng.uniform(110, 250)
        if on_far(x, y):
            line(c, [(x - 7, y + 3), (x + 8, y + 3)], K, 1.6); ell(c, x, y, 3.6, 2.6, WH, K, .9); disc(c, x + 3.4, y - 2.4, 1.7, WH, K, .9)
    # grotto mouth
    poly(c, [(px + (px - GX) * .2, py - (GF - py) * .1) for px, py in arch()], mix(Y, K, .35), K, 1.3)
    for t in np.linspace(math.pi, 0, 12):
        x0, y0 = GX + GW * math.cos(t), GT + GW * .9 - GW * .9 * math.sin(t)
        line(c, [(x0, y0), (GX + GW * 1.2 * math.cos(t), y0 - (GF - y0) * .1 - 3 * math.sin(t))], K, .9)
    poly(c, arch(), mix(B, K, .72), K, 1.8)
    poly(c, arch(.72), K)
    a.hot("grotto", GX - GW - 12, GT - 14, GX + GW + 12, GF + 10)

    # ---- the floor of the cove: wet sand (low) or water (high)
    if low:
        sand = [(226, 302), (431, 298), (425, GF - 2), (800, 424), (800, 600), (0, 600), (0, 500), (150, 470), (190, 400)]
        poly(c, sand, mix(Y, WH, .84))
        # shallow last water at the far edge
        edge = [(x, 300 + 5 * math.sin(x / 17) + (x - 226) * -.01) for x in range(226, 434, 4)]
        poly(c, [(226, 296)] + edge + [(431, 296)], mix(B, WH, .1))
        line(c, edge, WH, 2.4)
        line(c, [(x, y + 5) for x, y in edge], mix(B, WH, .6), 1.4)
        # ripple marks in the wet sand
        for i in range(210):
            y = 312 + 170 * rt.random() ** 1.1
            f = (y - 300) / 180
            x = rt.uniform(150, 800); L_ = rt.uniform(10, 34) * (.5 + f)
            if x < 226 - (y - 300) * .45 or (x > 420 and y < GF + (x - 425) * .053 + 6): continue
            pts = [(x + k * L_ / 5, y + 1.6 * math.sin(k * 1.3 + i)) for k in range(6)]
            line(c, pts, mix(Y, K, .35) if i % 3 else mix(B, WH, .4), 1.1)
        # tide puddles reflecting the sky
        for (px, py, rx, ry, sd) in ((330, 356, 34, 7, 1), (500, 436, 46, 9, 2), (252, 420, 30, 7, 3), (690, 452, 40, 8, 4), (400, 398, 22, 5, 5)):
            pp = blob(px, py, rx, ry, np.random.default_rng(sd), 14, .2)
            poly(c, pp, mix(B, WH, .45), K, 1.0); line(c, [(px - rx * .5, py - 1), (px + rx * .2, py - 1)], WH, 1.2)
        # the path of wet footprints-in-waiting: a channel running out of the grotto
        ch = bez((GX - 10, GF + 2), (GX - 40, GF + 30), (480, 380), (432, 330), 20)
        line(c, ch, mix(B, WH, .45), 5.0); line(c, [(x, y - 2.6) for x, y in ch], K, .9); line(c, [(x, y + 2.6) for x, y in ch], K, .9)
        # the prize, glowing in the grotto mouth
        sr = np.random.default_rng(5)
        for k in range(10):                    # sparkle ticks on the dark
            th = math.pi + (k + .5) * math.pi / 10; r0 = 30; r1 = 40 + (k % 2) * 6
            line(c, [(GX + r0 * math.cos(th), GF - 34 + r0 * .9 * math.sin(th)), (GX + r1 * math.cos(th), GF - 34 + r1 * .9 * math.sin(th))], WH, 1.0)
        for (dx, dy, ang, L_, wd) in ((-34, -6, -2.3, 30, 9), (-20, -4, -1.9, 36, 10), (26, -6, -.9, 32, 9), (36, -4, -.5, 26, 8), (-6, -2, -1.57, 30, 9), (10, -3, -1.25, 34, 10)):
            p = leaf(GX + dx, GF + dy, ang, L_, wd, 10)
            poly(c, p, B, WH, 1.3)
            for s_ in (-.25, .1):
                line(c, [(GX + dx + 6 * math.cos(ang + s_), GF + dy + 6 * math.sin(ang + s_)), (GX + dx + L_ * .7 * math.cos(ang + s_ * .6), GF + dy + L_ * .7 * math.sin(ang + s_ * .6))], WH, .9)
        for (dx, dy, r) in ((-12, -34, 13), (16, -40, 10), (2, -16, 9)):
            disc(c, GX + dx, GF + dy, r + 1.4, WH); disc(c, GX + dx, GF + dy, r, B)
            c.arc([(GX + dx - r * .62) * S, (GF + dy - r * .62) * S, (GX + dx + r * .62) * S, (GF + dy + r * .62) * S], 190, 280, fill=WH, width=int(1.6 * S))
            disc(c, GX + dx + r * .3, GF + dy + r * .35, 1.5, WH)
            for th in (.5, 1.57, 2.6):         # net cords
                line(c, [(GX + dx + r * math.cos(th + 3.14), GF + dy + r * math.sin(th + 3.14)), (GX + dx + r * math.cos(th) * .2, GF + dy + r)], WH, .9) if False else None
        # boulders, fully exposed, hung with weed
        for (bx, by, rx, ry, sd) in ((300, 386, 30, 20, 1), (366, 430, 24, 16, 2), (478, 404, 20, 14, 3), (716, 452, 34, 22, 4), (236, 462, 22, 15, 6), (560, 462, 18, 12, 7)):
            ell(c, bx + 4, by + ry * .6, rx * 1.05, 5, mix(Y, K, .4))
            boulder(c, bx, by, rx, ry, np.random.default_rng(sd), mix(WH, K, .3), mix(WH, K, .6), G)
        # stranded things: starfish, shells, a bottle-green crab track
        for (sx, sy) in ((420, 452), (636, 438), (300, 446)):
            st = [(sx + (7 if k % 2 == 0 else 2.8) * math.sin(k * math.pi / 5), sy - (7 if k % 2 == 0 else 2.8) * .7 * math.cos(k * math.pi / 5)) for k in range(10)]
            poly(c, st, mix(R, Y, .4), K, 1.0)
    else:
        water = [(226, HOR + 60), (460, HOR + 60), (432, HIGH_Y), (800, HIGH_Y), (800, 500), (0, 520), (150, 470), (190, 400), (222, 330)]
        poly(c, [(215, 296), (436, 296), (436, 330), (215, 330)], mix(B, WH, .1))
        poly(c, water, B)
        # lighter water near the far cliff, darker troughs nearer
        poly(c, [(430, HIGH_Y), (800, HIGH_Y), (800, HIGH_Y + 16), (428, HIGH_Y + 12)], mix(B, WH, .25))
        poly(c, [(222, 318), (432, 306), (430, 322), (222, 334)], mix(B, WH, .12))
        dn = fbm(21, 60, 2, W, H)
        for y in range(336, 500, 5):
            run = []
            for x in range(150, 804, 6):
                yy = y + 3 * math.sin(x / 24 + y / 8)
                ok = dn[min(H - 1, int(yy)), min(W - 1, x)] > .5 and x > 232 - (y - 300) * .5
                if ok: run.append((x, yy))
                else:
                    if len(run) > 2: line(c, run, mix(B, K, .35), 2.0)
                    run = []
            if len(run) > 2: line(c, run, mix(B, K, .35), 2.0)
        sea_lines(c, rt, 230, 190, 800, HIGH_Y + 6, 484, WH, wmin=8, wmax=30,
                  inside=lambda x, y: x > 236 - (y - 300) * .52 and (y > HIGH_Y + 4 or x < 428))
        # waterline against the far cliff: foam, and the arch tip just showing
        wl = [(x, HIGH_Y + 1.5 * math.sin(x / 7)) for x in range(432, 804, 4)]
        line(c, wl, WH, 2.4); line(c, [(x, y - 2) for x, y in wl], K, .9)
        tip = [p for p in arch() if p[1] < HIGH_Y - 1]
        if tip:
            poly(c, tip, K)
        for k in range(4):                     # the drowned arch glimmers under the surface
            w_ = GW * (.9 - k * .18)
            line(c, [(GX - w_, HIGH_Y + 8 + k * 7), (GX + w_, HIGH_Y + 8 + k * 7)], mix(B, K, .55), 2.4)
        # two rock tips break the surface
        for (bx, by, rx, ry, sd) in ((300, 392, 20, 9, 1), (716, 440, 22, 9, 4)):
            pts = blob(bx, by, rx, ry, np.random.default_rng(sd), 12, .14)
            pts = [(x, min(y, by + 2)) for x, y in pts]
            poly(c, pts, mix(WH, K, .45), K, 1.2)
            line(c, [(bx - rx - 6, by + 4), (bx + rx + 6, by + 4)], WH, 2.4)
            line(c, [(bx - rx + 2, by + 9), (bx + rx - 4, by + 9)], WH, 1.2)
            line(c, [(bx - rx * .4, by - 2), (bx + rx * .3, by - 3)], K, .9)
    a.hot("water", 222, 236, 440, 334)

    # ---- near cliff on the left, with steps cut into it
    ln = fbm(8, 60, 3, W, H)
    lc = [(0, 0), (188, 0), (206, 70), (216, 130), (198, 232), (228, 330), (192, 400), (150, 470), (96, 492), (0, 506)]
    poly(c, lc, mix(Y, WH, .5))
    poly(c, [(120, 0), (188, 0), (206, 70), (216, 130), (198, 232), (228, 330), (192, 400), (150, 470), (128, 400), (160, 330), (140, 232), (156, 130), (140, 60)], mix(Y, K, .22))
    def on_left(x, y):
        if not (0 <= y < 500): return False
        # x-limit of the cliff edge at this y
        pts = lc[1:9]
        for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
            if y0 <= y <= y1:
                return x < x0 + (x1 - x0) * (y - y0) / (y1 - y0) - 5
        return False
    strata(c, rng, 0, 230, 14, 480, 9, 15, K, lambda x, y: on_left(x, y) and not (x < 150 and y > 300 - (150 - x) * .2 and y > 478 - (130 - x) * 1.25 - 46))
    for i in range(26):
        x = rng.uniform(4, 215); y = rng.uniform(10, 280)
        if on_left(x, y) and on_left(x, y + 30):
            line(c, [(x, y), (x + rng.uniform(-4, 4), y + 14), (x + rng.uniform(-6, 6), y + rng.uniform(20, 32))], K, 1.1)
    line(c, lc[1:], K, 1.8)
    # hanging grass and a fern or two from ledges
    for (x, y) in ((60, 120), (150, 190), (96, 250), (176, 60), (30, 40)):
        line(c, [(x - 14, y), (x + 16, y + 1)], K, 1.6)
        for k in range(6):
            p = leaf(x - 10 + k * 5, y - 1, -math.pi / 2 + rng.uniform(-.8, .8), rng.uniform(9, 17), 2.4, 5)
            poly(c, p, G, K, .9)
    # steps: from the beach at lower left climbing out of frame
    for k in range(9, -1, -1):
        x = 96 - k * 12.5; y = 484 - k * 17
        w_ = 66 - k * 2.4
        tread = [(x, y), (x + w_, y - 3), (x + w_ - 9, y - 12), (x - 7, y - 9)]
        riser = [(x, y), (x + w_, y - 3), (x + w_, y + 13), (x, y + 16)]
        poly(c, riser, mix(WH, K, .5), K, 1.2)
        poly(c, tread, mix(WH, K, .15), K, 1.2)
        line(c, [(x + 8, y + 5), (x + 20, y + 4.4)], K, .9); line(c, [(x + w_ * .5, y + 9), (x + w_ * .5 + 10, y + 8.6)], K, .9)
        if k % 3 == 0:
            tuft(c, x + w_ - 2, y + 12, 6, rng, K, 3)
    # handrail: posts and rope on the seaward side
    hp_ = []
    for k in (0, 3, 6, 9):
        x = 96 - k * 12.5 + 66 - k * 2.4 + 2; y = 484 - k * 17 + 6
        poly(c, [(x - 3, y), (x - 3, y - 38), (x + 3, y - 38), (x + 3, y)], mix(Y, K, .5), K, 1.2)
        disc(c, x, y - 40, 4, mix(Y, K, .25), K, 1.2); hp_.append((x, y - 33))
    for (x0, y0), (x1, y1) in zip(hp_[:-1], hp_[1:]):
        sag = bez((x0, y0), (x0 - 8, y0 + 14), (x1 + 14, y1 + 22), (x1, y1), 12)
        line(c, sag, K, 3.2); line(c, sag, mix(Y, WH, .35), 1.6)
    a.hot("back", 0, 290, 172, 500)

    # ---- foreground beach (identical in both tides)
    bt = [(x, beach_y(x)) for x in range(0, 804, 4)]
    poly(c, bt + [(W, H), (0, H)], mix(WH, Y, .2))
    if low:
        # wrack line: weed and shells left by the tide
        for x in range(4, W, 9):
            y = beach_y(x) + rt.uniform(-3, 3)
            line(c, [(x, y), (x + rt.uniform(4, 9), y + rt.uniform(-2, 2))], K, 2.4)
            line(c, [(x, y), (x + rt.uniform(3, 7), y + rt.uniform(-2, 2))], G, 1.2)
    else:
        foam = [(x, beach_y(x) - 1 + 2 * math.sin(x / 8)) for x in range(0, 804, 4)]
        line(c, foam, WH, 3.4); line(c, [(x, y + 2.6) for x, y in foam], K, .9)
        for x0 in range(10, W, 64):
            seg = [(x, beach_y(x) - 10 + 2 * math.sin(x / 10)) for x in range(x0, x0 + 38, 4)]
            line(c, seg, WH, 1.3)
    pebbles(c, rng, 0, 488, W, 600, 700, [WH, mix(WH, K, .3), mix(Y, WH, .5), mix(WH, B, .25), mix(R, WH, .6), mix(Y, K, .25)], 1.8, 4.6,
            inside=lambda x, y: y > beach_y(x) + 6 and not (((x - 490) / 86) ** 2 + ((y - 537) / 38) ** 2 < 1) and not (200 < x < 350 and 528 < y < 566))

    # rock pool
    PX, PY = 490, 537
    rim = blob(PX, PY, 78, 32, np.random.default_rng(41), 18, .1)
    poly(c, rim, mix(WH, K, .4), K, 1.5)
    pool = blob(PX, PY + 1, 64, 23, np.random.default_rng(42), 18, .1)
    poly(c, pool, mix(B, WH, .35), K, 1.3)
    poly(c, blob(PX + 6, PY + 4, 44, 13, np.random.default_rng(43), 14, .12), mix(B, WH, .05))
    for k in range(9):                         # rim stones
        th = k * 2 * math.pi / 9 + .3
        ell(c, PX + 72 * math.cos(th), PY + 28 * math.sin(th), 9, 5.5, mix(WH, K, [.2, .5, .35][k % 3]), K, 1.1)
    for (dx, dy) in ((-34, 2), (22, -8)):      # anemones
        for t in range(9):
            th = t * 2 * math.pi / 9
            line(c, [(PX + dx, PY + dy), (PX + dx + 8 * math.cos(th), PY + dy + 5 * math.sin(th))], R, 1.8)
        disc(c, PX + dx, PY + dy, 3.2, R, K, 1.0)
    st = [(PX + 2 + (11 if k % 2 == 0 else 4.4) * math.sin(k * math.pi / 5 + .3), PY + 8 - (11 if k % 2 == 0 else 4.4) * .68 * math.cos(k * math.pi / 5 + .3)) for k in range(10)]
    poly(c, st, mix(R, Y, .45), K, 1.2)
    for (dx, dy) in ((40, 6), (46, 1), (-12, -10)):
        ell(c, PX + dx, PY + dy, 3.4, 2.2, K)  # winkles
    for (dx, dy, L_) in ((-48, 8, 12), (-20, 14, 16), (34, 12, 10)):
        line(c, [(PX + dx, PY + dy - 1), (PX + dx + L_, PY + dy - 2)], WH, 1.3)
    for k in range(4):                         # weed fronds in the pool
        x = PX + 50 - k * 4; pp = [(x + 3 * math.sin(t * 1.2 + k), PY - 12 + t * 3) for t in range(6)]
        line(c, pp, K, 2.8); line(c, pp, G, 1.4)
    a.hot("rockpool", PX - 82, PY - 36, PX + 82, PY + 36)

    # driftwood log
    lg = [(204, 560), (214, 540), (330, 530), (346, 538), (340, 556), (228, 566)]
    poly(c, lg, mix(Y, WH, .45), K, 1.5)
    poly(c, [(228, 566), (340, 556), (346, 538), (338, 548), (226, 558), (204, 560)], mix(Y, K, .3))
    line(c, lg + [lg[0]], K, 1.5)
    ell(c, 340, 543, 6, 9, mix(Y, WH, .25), K, 1.2); ell(c, 340, 543, 2.6, 4.4, None, K, .9)
    for k in range(6):
        line(c, [(222 + k * 18, 546 - k * 1.5), (236 + k * 18, 545 - k * 1.5)], K, .9)
    line(c, [(260, 538), (250, 518), (244, 512)], K, 3.4); line(c, [(260, 538), (250, 518), (244, 512)], mix(Y, WH, .45), 1.6)
    line(c, [(300, 534), (312, 516)], K, 3.4); line(c, [(300, 534), (312, 516)], mix(Y, WH, .45), 1.6)

    # crab
    CXc, CYc = 668, 542
    for sd in (-1, 1):
        for k in range(3):
            lx = CXc + sd * (10 + k * 3)
            line(c, [(CXc + sd * 8, CYc + k * 3 - 1), (lx + sd * 6, CYc + k * 5 - 5), (lx + sd * 10, CYc + k * 5 + 5)], K, 1.5)
        line(c, [(CXc + sd * 9, CYc - 5), (CXc + sd * 17, CYc - 13)], K, 2.4)
        cw = leaf(CXc + sd * 16, CYc - 12, -math.pi / 2 + sd * .5, 12, 5, 6)
        poly(c, cw, R, K, 1.2); line(c, [(CXc + sd * 18, CYc - 17), (CXc + sd * 21, CYc - 23)], K, .9)
        line(c, [(CXc + sd * 4, CYc - 7), (CXc + sd * 5, CYc - 12)], K, 1.2); disc(c, CXc + sd * 5, CYc - 13, 1.8, K)
    ell(c, CXc, CYc, 13, 8.5, R, K, 1.5)
    line(c, bez((CXc - 7, CYc + 1), (CXc - 3, CYc + 4), (CXc + 3, CYc + 4), (CXc + 7, CYc + 1), 6), K, .9)
    disc(c, CXc - 4, CYc - 3, 1.0, WH); disc(c, CXc + 5, CYc - 2, 1.0, WH)
    a.hot("crab", CXc - 30, CYc - 26, CXc + 30, CYc + 16)

    # foreground rocks with limpets and weed, bottom corners
    for (bx, by, rx, ry, sd) in ((748, 572, 58, 34, 51), (40, 574, 50, 30, 52), (610, 592, 34, 18, 53)):
        boulder(c, bx, by, rx, ry, np.random.default_rng(sd), mix(WH, K, .28), mix(WH, K, .6), G)
        r2 = np.random.default_rng(sd + 100)
        for k in range(7):
            x = bx + r2.uniform(-rx * .7, rx * .5); y = by + r2.uniform(-ry * .6, ry * .2)
            poly(c, [(x - 4.5, y + 2.5), (x, y - 4), (x + 4.5, y + 2.5)], WH, K, 1.0); line(c, [(x, y - 4), (x, y + 2)], K, .9)
    # shells and a bit of sea-glass
    for (x, y, col) in ((400, 580, WH), (150, 540, WH), (560, 584, mix(R, WH, .5)), (700, 512, WH), (120, 590, G), (372, 512, B)):
        p = [(x, y + 4)] + [(x + 7 * math.cos(t), y + 4 - 8 * math.sin(t)) for t in np.linspace(math.pi * .92, math.pi * .08, 7)]
        poly(c, p, col, K, 1.1)
        for t in (1.1, 1.57, 2.04):
            line(c, [(x, y + 4), (x + 6 * math.cos(t), y + 4 - 7 * math.sin(t))], K, .9)
    a.finish("cove", "low" if low else None)


draw(None)
draw("low")
