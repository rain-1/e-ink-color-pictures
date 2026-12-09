"""Morning: a kelp forest with the first light coming down through the canopy."""
import math, random
from common import *
random.seed(291)
DG = mix(G, K, 0.5); VDG = mix(G, K, 0.75); OL = mix(Y, G, 0.45); DOL = mix(OL, K, 0.45); LG = mix(G, WH, 0.5)
OR = mix(Y, R, 0.5); ICE = mix(B, WH, 0.6); TEAL = mix(G, B, 0.5)
c = C(vgrad([(0, mix(Y, WH, .5)), (0.07, mix(G, Y, .5)), (0.25, G), (0.7, G), (1, mix(G, K, .55))]))
# surface glitter and shafts of light
for _ in range(160):
    x = random.uniform(0, 400); y = random.uniform(0, 34)
    c.line([(x, y), (x + random.uniform(5, 16), y)], WH, 0.7)
for x0, w, L in ((40, 26, 420), (118, 16, 330), (170, 34, 470), (262, 20, 380), (318, 30, 440), (376, 14, 300)):
    c.apoly([(x0, 0), (x0 + w, 0), (x0 + w * 1.8 - L * .28, L), (x0 - w * .8 - L * .28, L)], mix(Y, WH, .45), 0.2)
    for k in range(5):
        xx = x0 + w * k / 4
        c.line([(xx, 0), (xx - L * .28 * .8, L * .8)], mix(Y, WH, .6), 0.4)
# far kelp, as silhouettes
def kelp(x0, top, amp, w, stipe, blade, rib, far=False, ph=0.0):
    n = 60
    pts = [(x0 + amp * math.sin(t * 5.2 + ph) * (0.3 + t) + 26 * t * math.sin(ph), 600 - (600 - top) * t) for t in [i / n for i in range(n + 1)]]
    for i in range(2, n, 2 if far else 4):                                            # blades, alternate sides
        x, y = pts[i]; sg = 1 if (i // (2 if far else 4)) % 2 else -1
        L = w * ((5.5 if far else 8.5) + 2 * math.sin(i * 1.7)); droop = 0.5 + 0.3 * math.sin(i * .9 + ph)
        mid = [(x + sg * L * t, y - L * .25 * math.sin(t * 2.6) + L * droop * t * t) for t in [j / 10 for j in range(11)]]
        wd = lambda t: w * (1.15 if far else 1.55) * math.sin(math.pi * min(1, t * 1.02 + .03) ** .7)
        up = [(mx, my - wd(j / 10) * (1 + .18 * math.sin(j * 2.2))) for j, (mx, my) in enumerate(mid)]
        dn = [(mx, my + wd(j / 10) * (1 + .18 * math.cos(j * 2.6))) for j, (mx, my) in enumerate(mid)]
        c.poly(up + dn[::-1], blade, None if far else K, 0.45)
        if not far:
            c.line(mid[1:], rib, 0.6)
            for j in range(2, 10, 2): c.line([mid[j], (up[j][0] + sg * 1.5, up[j][1] + .6)], rib, 0.35); c.line([mid[j], (dn[j][0] + sg * 1.5, dn[j][1] - .6)], rib, 0.35)
            c.ell(x + sg * w * .9, y, w * .85, w * .55, 0, OL, K, 0.45); c.circ(x + sg * w * .8, y - w * .15, w * .16, WH)    # float
    if far: c.taper(pts, w * .6, w * .3, stipe)
    else:
        c.taper(pts, w * .8 + 1.2, w * .4 + 1.0, K); c.taper(pts, w * .8, w * .4, stipe); c.taper([(p[0] - w * .15, p[1]) for p in pts], w * .2, w * .1, rib)
    return pts
for x0, top, ph in ((20, 40, 0.3), (92, -10, 1.9), (150, 60, 3.1), (236, 10, 4.4), (300, 50, 5.2), (372, -20, 0.9)):
    kelp(x0, top, 12, 2.6, mix(G, K, .32), mix(G, K, .32), None, True, ph)
# a seal going through the middle distance
sx, sy = 250, 150
body = smooth([(sx - 58, sy + 14), (sx - 30, sy - 2), (sx + 10, sy - 12), (sx + 44, sy - 8), (sx + 60, sy + 2), (sx + 46, sy + 10), (sx + 10, sy + 14), (sx - 30, sy + 18), (sx - 58, sy + 14)], 6)
c.poly(body, DG, K, 0.5)
c.poly(smooth([(sx - 54, sy + 14), (sx - 76, sy + 6), (sx - 84, sy + 14), (sx - 72, sy + 18), (sx - 84, sy + 28), (sx - 56, sy + 20)], 4), DG, K, 0.5)
c.poly(smooth([(sx + 14, sy + 10), (sx + 4, sy + 32), (sx + 16, sy + 36), (sx + 28, sy + 12)], 4), DG, K, 0.5)
for _ in range(60):
    px, py = sx + random.uniform(-40, 40), sy + random.uniform(-8, 12); c.circ(px, py, random.uniform(.5, 1.3), mix(G, K, .8))
c.circ(sx + 50, sy - 1, 1.5, K); c.circ(sx + 50.4, sy - 1.4, .5, WH)
for k in range(3): c.line([(sx + 58, sy + 3), (sx + 68, sy + 1 + k * 3)], LG, 0.35)
for k in range(7): c.circ(sx + 66 + k * 2, sy - 14 - k * 13 + 3 * math.sin(k), 1.2 + .3 * k, None, WH, 0.5)
# a school of silversides turning in a shaft
for k in range(64):
    a = k * 0.3; r = 18 + 46 * ((k * 37) % 17) / 17
    x, y = 118 + r * math.cos(a) * 1.5, 250 + r * math.sin(a) * .55 + 10 * math.sin(k)
    c.fish(x, y, 12, 0.25 * math.sin(a) + (0 if math.sin(a) < 0 else math.pi), WH if k % 3 else ICE, ICE, K, 0.2, eye=False)
# rocks on the bottom
def rock(x, y, w, h):
    pts = smooth([(x - w, 600), (x - w * .9, y + h * .5), (x - w * .5, y + h * .08), (x, y), (x + w * .55, y + h * .1), (x + w * .95, y + h * .55), (x + w, 600)], 5)
    c.poly(pts, VDG, K, 0.6)
    for k in range(int(w * .9)):
        px = x + random.uniform(-w * .8, w * .8); py = random.uniform(y + h * .3, 600)
        c.line([(px, py), (px + random.uniform(2, 6), py + random.uniform(-1, 2))], random.choice([DG, G, mix(B, K, .5)]), 0.5)
    for k in range(int(w * .25)):
        px = x + random.uniform(-w * .7, w * .7); py = random.uniform(y + h * .25, 596)
        c.circ(px, py, random.uniform(1.5, 3.2), random.choice([mix(R, WH, .5), mix(R, B, .4), OR]), K, 0.3)            # coralline, sponge
rock(60, 520, 90, 80); rock(330, 505, 100, 95); rock(196, 556, 80, 44)
def urchin(x, y, r, col):
    for k in range(34):
        a = k * 2 * math.pi / 34 + random.uniform(-.05, .05); L = r * random.uniform(1.5, 2.1)
        c.line([(x, y), (x + L * math.cos(a), y + L * math.sin(a) * .9)], K, 0.9); c.line([(x, y), (x + L * .93 * math.cos(a), y + L * .93 * math.sin(a) * .9)], col, 0.5)
    c.circ(x, y, r, col, K, 0.5); c.circ(x - r * .3, y - r * .3, r * .22, WH)
PUR = mix(R, B, 0.5)
for ux, uy, ur in ((36, 536, 6), (58, 548, 5), (100, 566, 6.5), (300, 530, 6), (352, 548, 7), (214, 574, 5.5), (376, 574, 5)): urchin(ux, uy - 4, ur * 1.5, PUR if ur != 6 else mix(R, K, .2))
c.star(152, 556, 15, 0.3, OR, K, WH)
# near kelp
near = [kelp(70, -30, 16, 6.2, DOL, OL, DOL, False, 0.8), kelp(204, -20, 18, 7, DOL, mix(Y, G, .3), DOL, False, 2.6), kelp(336, -40, 15, 6, DOL, OL, DOL, False, 4.6)]
for pts in near:                                                                       # holdfasts
    bx, by = pts[0]
    for k in range(9):
        a = math.pi * (0.08 + 0.84 * k / 8)
        c.taper(smooth([(bx, by - 26), (bx + 10 * math.cos(a), by - 12), (bx + 22 * math.cos(a), by - 2 + 3 * math.sin(k))], 4), 3, 1.2, K)
        c.taper(smooth([(bx, by - 26), (bx + 10 * math.cos(a), by - 12), (bx + 22 * math.cos(a), by - 2 + 3 * math.sin(k))], 4), 1.8, .6, OL)
# garibaldi, a sheephead, senoritas
for gx, gy, gl, ga in ((150, 400, 44, 0.1), (296, 318, 32, math.pi - .2), (40, 330, 26, -0.3)):
    c.fish(gx, gy, gl, ga, OR, mix(R, Y, .3), K, 0.36, tail=0.24);
c.fish(280, 452, 54, math.pi + .1, R, K, K, 0.3, tail=0.22)
hx = 280
c.poly([(hx - 26, 441), (hx - 12, 438), (hx - 10, 466), (hx - 20, 462)], K); c.poly([(hx + 10, 440), (hx + 32, 446), (hx + 30, 458), (hx + 10, 466)], K); c.circ(hx - 21, 455, 3, WH)
c.circ(hx - 20, 448.5, 2.2, WH); c.circ(hx - 20.5, 448.5, 1.1, K)
for k in range(9):
    c.fish(96 + k * 23 + 8 * math.sin(k * 2), 470 + 14 * math.sin(k * 1.3), 15, 0.1 * math.sin(k), mix(Y, R, .25), Y, K, 0.17, belly=WH)
for _ in range(60):                                                                    # plankton and bubbles
    x, y = random.uniform(0, 400), random.uniform(30, 600)
    c.circ(x, y, random.choice([.5, .7, 1.0]), random.choice([WH, mix(Y, WH, .5), LG]))
for bx in (24, 182, 318):
    for k in range(9): c.circ(bx + 5 * math.sin(k * 1.7), 500 - k * 44 - (bx % 40), 1.2 + (k % 3) * .7, None, WH, 0.5)
c.save()
