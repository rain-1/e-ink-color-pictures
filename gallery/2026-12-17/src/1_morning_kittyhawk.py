"""Morning: 17 December, about half past ten — the machine is off the rail and a camera is waiting on the dune."""
import math, random
from common import *
random.seed(1903)
ICE = mix(B, WH, 0.6); GREY = mix(K, WH, 0.7); OR = mix(R, Y, 0.55); BR = mix(R, K, 0.6); SAND2 = mix(Y, WH, 0.45)
OLIVE = mix(G, Y, 0.45); DG = mix(G, K, 0.45); CREAM = mix(WH, Y, 0.3)
c = C(vgrad([(0, mix(B, WH, 0.35)), (0.22, mix(B, WH, 0.75)), (0.42, WH), (1, WH)]))
# a cold, streaked sky with the low sun behind it
c.glow(64, 120, 46, Y, 0.55); c.circ(64, 120, 15, mix(Y, WH, 0.3))
for row in range(9):                                                     # mackerel sky
    for i in range(40):
        x = i * 11 + row * 5 + random.uniform(-2, 2); y = 8 + row * 9 + 5 * math.sin(i * 0.5 + row)
        c.ell(x, y, 5.5 - row * 0.3, 2.4 - row * 0.12, -0.15, WH)
for _ in range(700):
    y = random.uniform(60, 316) if random.random() < 0.8 else random.uniform(0, 316); x = random.uniform(-40, 400); L = random.uniform(14, 90) * (1.2 - y / 400)
    if abs(y - 120) < 12 and abs(x + L / 2 - 64) < 40 and random.random() < 0.7: continue
    c.line([(x, y), (x + L * 0.5, y - 1.2 + 2.4 * random.random()), (x + L, y + random.uniform(-1, 1))],
           random.choice([ICE, ICE, GREY, B] if y < 90 else [ICE, GREY, ICE]), random.choice([0.6, 0.9, 1.4]))
for cx, cy, n in ((290, 40, 16), (130, 66, 12), (350, 150, 10)):
    for i in range(n): c.ell(cx + random.gauss(0, 30), cy + random.gauss(0, 5), random.uniform(14, 30), random.uniform(3, 6), 0, WH)
def gull(x, y, s):
    for sd in (-1, 1): c.line([(x, y), (x + sd * s * 0.5, y - s * 0.32), (x + sd * s, y - s * 0.1)], K, 0.8)
gull(318, 96, 9); gull(338, 110, 6); gull(52, 208, 8); gull(374, 262, 6)
# sea, far dune, the camp
c.rect(0, 316, 400, 336, B)
for _ in range(60):
    x, y = random.uniform(0, 400), random.uniform(319, 335); c.line([(x, y), (x + random.uniform(5, 22), y)], WH, 0.6 if y < 328 else 1.0)
c.rect(0, 334, 400, 600, Y)
hill = [(-10, 340)] + [(x, 338 - 44 * math.exp(-((x - 84) / 62) ** 2)) for x in range(-10, 230, 6)] + [(230, 340)]
c.poly(hill, SAND2, K, 0.5)
for i in range(40):
    x = 6 + i * 5; top = 338 - 44 * math.exp(-((x - 84) / 62) ** 2)
    c.line([(x, top + 3), (x + 16, min(338, top + 3 + 26))], OR, 0.45)
for x0, w, h in ((318, 34, 17), (360, 26, 13)):
    c.rect(x0, 334 - h, x0 + w, 336, BR, K, 0.5); c.poly([(x0 - 2, 334 - h), (x0 + w / 2, 334 - h - 6), (x0 + w + 2, 334 - h)], K)
    for x in range(x0 + 4, x0 + w, 4): c.line([(x, 334 - h), (x, 336)], K, 0.35)
c.line([(352, 317), (352, 300)], K, 0.7); c.poly([(352, 300), (363, 303), (352, 306)], R)
# sand: wind ripples, dune shoulders
for k in range(70):
    y = 342 + 258 * (k / 70) ** 1.4; amp = 1.5 + 5 * k / 70; ph = random.uniform(0, 6)
    x = random.uniform(-30, 20)
    while x < 400:
        L = random.uniform(20, 70) * (0.6 + k / 50)
        c.line([(x + L * t, y + amp * math.sin(ph + (x + L * t) * 0.022) + 0.006 * (x + L * t - 200) * k * 0.3) for t in (0, 0.25, 0.5, 0.75, 1)], OR if k % 3 else BR, 0.6 + 0.9 * k / 70)
        x += L + random.uniform(6, 26)
for cx, cy, w, h in ((60, 440, 150, 16), (330, 458, 170, 20), (190, 476, 120, 12)):   # low dune shoulders, lee side hatched
    top = [(cx - w / 2 + w * t, cy - h * math.sin(math.pi * t) ** 1.5) for t in [i / 30 for i in range(31)]]
    c.poly(top + [(cx + w / 2, cy + 3), (cx - w / 2, cy + 3)], Y); c.line(top, BR, 0.8)
    for i in range(3, 30, 1):
        x, y = top[i]; c.line([(x, y + 1), (x + 9, y + 1 + (cy + 4 - y) * 0.9)], BR if i % 2 else OR, 0.7)
for _ in range(260):
    x, y = random.uniform(0, 400), random.uniform(340, 600); c.circ(x, y, random.uniform(0.4, 1.0) * (0.6 + (y - 340) / 300), random.choice([WH, WH, BR, K]))
# launching rail, the truck left behind on it, the machine's shadow
c.line([(232, 383), (396, 407)], K, 2.2); c.line([(232, 382.3), (396, 406.3)], WH, 0.6)
for i in range(18): x = 236 + i * 9.2; y = 383.6 + i * 1.345; c.line([(x - 2, y + 2.4), (x + 3, y - 0.6)], BR, 1.1)
c.rect(262, 381, 276, 386, BR, K, 0.5)
sh = [(118, 398), (176, 388), (300, 392), (318, 400), (258, 410), (140, 408)]
for i in range(26):
    y = 389 + i * 0.85
    c.line([(120 + 4 * abs(13 - i), y), (316 - 5 * abs(13 - i), y)], BR if i % 2 else OR, 0.7)
# ---- the machine
T = view(math.radians(38), math.radians(14), 27, 190, 246)
draw_flyer(c, T, 27, {"wing": CREAM, "elev": CREAM, "rudder": WH, "pilot": K, "engine": mix(K, WH, 0.25)}, K, 1.05, OR, (K, BR), spin=0.9)
# ---- people
def man(x, y, h, run=0.0, hat=True, col=K):
    """figure with feet at (x, y)"""
    c.line([(x - h * 0.02, y - h * 0.48), (x - h * (0.08 + run * 0.25), y)], col, h * 0.085)
    c.line([(x + h * 0.02, y - h * 0.48), (x + h * (0.08 + run * 0.3), y - run * h * 0.06)], col, h * 0.085)
    c.poly([(x - h * 0.1, y - h * 0.44), (x - h * 0.09 + run * h * 0.1, y - h * 0.82), (x + h * 0.11 + run * h * 0.1, y - h * 0.82), (x + h * 0.11, y - h * 0.44)], col)
    hx = x + run * h * 0.14; c.circ(hx, y - h * 0.9, h * 0.075, col)
    if hat: c.line([(hx - h * 0.09, y - h * 0.95), (hx + h * 0.13, y - h * 0.95)], col, h * 0.045)
    if run:
        c.line([(hx, y - h * 0.78), (hx + h * 0.28, y - h * 0.66)], col, h * 0.06); c.line([(hx - h * 0.04, y - h * 0.78), (hx - h * 0.24, y - h * 0.6)], col, h * 0.06)
man(346, 424, 48, run=-1.0)                                             # the brother who ran alongside
for x, h in ((36, 27), (50, 29), (64, 26), (86, 28)): man(x, 380 + (x % 7) * 0.6, h)   # men from the lifesaving station
c.line([(86, 360), (94, 350)], K, 1.6)                                   # one waves his cap
man(110, 381, 19, hat=False)                                             # a boy
c.line([(112, 366), (120, 360)], K, 1.2); dart(c, 136, 352, 9, -0.25, WH, GREY)
c.ell(124, 378, 5, 2.4, 0, K); c.circ(129.5, 375.5, 1.9, K); c.line([(119, 377), (116, 373)], K, 1)   # dog
for i in range(16):                                                      # footprints running out along the rail
    c.ell(250 + i * 5.6 + (i % 2) * 1.0, 398 + i * 1.25 + (i % 2) * 3, 1.5, 0.8, 0.2, BR)
# ---- foreground dune, grass, and the camera on its tripod
crest = [(-5, 508)] + [(x, 500 - 30 * math.sin((x + 40) / 150) - 0.05 * x) for x in range(0, 410, 10)] + [(405, 600), (-5, 600)]
c.poly(crest, Y, None)
c.line(crest[:-2], BR, 0.9)
for i in range(60):
    x = random.uniform(0, 400); y0 = 500 - 30 * math.sin((x + 40) / 150) - 0.05 * x
    c.line([(x, y0 + 3), (x - random.uniform(8, 22), y0 + random.uniform(22, 60))], OR, 0.5)
def tuft(x, y, s):
    for i in range(int(9 + s / 3)):
        b = random.uniform(-0.9, 0.9); h = s * random.uniform(0.5, 1.0)
        pts = [(x + random.uniform(-2, 2) + b * h * t * t + 2.5 * t, y - h * t) for t in [j / 6 for j in range(7)]]
        c.taper(pts, 2.0, 0.6, random.choice([DG, DG, G, G, K]))
        if random.random() < 0.3: c.ell(pts[-1][0], pts[-1][1], 1.1, 3.2, b * 0.5, K)
for _ in range(34):
    x = random.uniform(-10, 410); y = 505 - 30 * math.sin((x + 40) / 150) - 0.05 * x + random.uniform(4, 95)
    tuft(x, y, 16 + (y - 440) * 0.3)
tx, ty = 96, 470                                                         # camera
for fx, fy in ((70, 590), (100, 598), (128, 586)): c.line([(tx, ty + 12), (fx, fy)], K, 2.6); c.line([(tx - 0.8, ty + 12), (fx - 0.8, fy)], BR, 0.8)
c.rect(tx - 20, ty - 12, tx + 10, ty + 12, BR, K, 1.0)
for i in range(5): c.line([(tx - 16 + i * 6, ty - 12), (tx - 16 + i * 6, ty + 12)], K, 0.5)
c.poly([(tx + 10, ty - 10), (tx + 24, ty - 7), (tx + 24, ty + 7), (tx + 10, ty + 10)], K)
for i in range(4): c.line([(tx + 12 + i * 3.4, ty - 9 + i * 0.7), (tx + 12 + i * 3.4, ty + 9 - i * 0.7)], GREY, 0.5)
c.rect(tx + 24, ty - 8, tx + 28, ty + 8, BR, K, 0.6); c.circ(tx + 30, ty, 4.2, Y, K, 0.8); c.circ(tx + 30, ty, 1.8, K)
c.poly([(tx - 20, ty - 12), (tx - 34, ty - 4), (tx - 36, ty + 18), (tx - 20, ty + 12)], K)      # the dark cloth
# the man the brothers asked to squeeze the bulb
c.poly([(-6, 600), (-6, 470), (6, 452), (30, 450), (44, 466), (48, 520), (40, 600)], K)
c.circ(24, 436, 12, K); c.poly([(10, 430), (40, 426), (50, 431), (38, 433), (12, 436)], K)
c.line([(40, 474), (62, 492), (74, 486)], K, 6); c.circ(76, 486, 3.4, R, K, 0.6); c.line([(76, 486), (82, 480), (tx - 20, ty + 6)], K, 0.7)
c.line([(8, 470), (10, 590)], GREY, 0.6); c.line([(30, 458), (34, 600)], GREY, 0.5)
for yy in (486, 510, 534): c.circ(21, yy, 1.5, GREY)
c.save()
