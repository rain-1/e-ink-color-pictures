"""Sky, skyline, water, ground texture, streets of houses, trees and the general crowd."""
from world import *
from world import _interp

R0 = random.Random(2027)

def yh(x):
    lm = max(0.0, min(1.0, (pd(x, 30) - 150) / 80))
    h = 10 + 8 * math.sin(TAU * 3 * x / PW + 1) + 5 * math.sin(TAU * 7 * x / PW)
    h += 45 * math.exp(-((x % PW - 640) / 60) ** 2) + 62 * math.exp(-((x % PW - 820) / 70) ** 2) + 38 * math.exp(-((x % PW - 1010) / 55) ** 2)
    h += 54 * math.exp(-(pd(x, 1720) / 80) ** 2) + 30 * math.exp(-(pd(x, 1590) / 38) ** 2) + 3 * math.sin(x * 0.21) + 2 * math.sin(x * 0.53)
    return 100 - h * lm
HILL = [(0, NAVY), (150, mix(B, WH, 0.35)), (500, mix(B, WH, 0.5)), (1150, mix(B, WH, 0.45)), (1350, mix(B, R, 0.35)), (1500, mix(mix(B, R, 0.4), K, 0.5)), (1620, K), (2000, NAVY)]

def clock(cv, x, y, rad, hr, mn, lit=False):
    cv.circ(x, y, rad, Y if lit else WH, K, 0.5)
    for i in range(12): cv.circ(x + rad * 0.8 * math.sin(i * TAU / 12), y - rad * 0.8 * math.cos(i * TAU / 12), max(0.3, rad * 0.07), K)
    a = TAU * (hr % 12 + mn / 60) / 12; cv.line([(x, y), (x + rad * 0.5 * math.sin(a), y - rad * 0.5 * math.cos(a))], K, max(0.5, rad * 0.16))
    a = TAU * mn / 60; cv.line([(x, y), (x + rad * 0.8 * math.sin(a), y - rad * 0.8 * math.cos(a))], K, max(0.4, rad * 0.1))

def cloud(cv, x, y, r, s=1.0, col=WH, under=ICE):
    bl = [(x + r.uniform(-16, 16) * s, y + r.uniform(-3, 2) * s, r.uniform(5, 9) * s) for _ in range(7)]
    for bx, by, br in bl: cv.circ(bx, by + 1.6 * s, br, under)
    for bx, by, br in bl: cv.circ(bx, by, br * 0.92, col)
    cv.ell(x, y + 5 * s, 22 * s, 3.5 * s, under)

def firework(cv, x, y, r, rad, col, col2=WH):
    n = r.randint(14, 22)
    for i in range(n):
        a = TAU * i / n + r.uniform(-.1, .1)
        for j in range(3, 11):
            t = j / 10; px, py = x + rad * t * math.cos(a), y + rad * t * math.sin(a) + rad * 0.18 * t * t
            cv.circ(px, py, 0.45 + 0.5 * t, col if j < 9 else col2)
    cv.circ(x, y, 1.6, col2)

def sky(cv):
    r = R0
    # stars
    for _ in range(900):
        x, y = r.uniform(0, PW), r.uniform(0, 98)
        if nf(x) > 0.45 and y < yh(x) - 2: cv.circ(x, y, r.choice([0.35, 0.45, 0.45, 0.7, 1.0]) * min(1, nf(x) + 0.1), r.choice([WH, WH, ICE, Y]))
    for dx, dy in ((0, 0), (9, 3), (17, 2), (25, 6), (27, 15), (38, 18), (41, 8)): cv.circ(1668 + dx * 1.1, 14 + dy * 0.9, 1.1, WH)   # a dipper
    for i in range(26): cv.circ(1905 + i * 1.5, 18 + i * 0.5, 0.25 + i * 0.035, WH)                                              # shooting star
    # suns
    for i in range(24):
        a = math.pi + math.pi * i / 23; L = 70 if i % 2 else 48
        cv.line([(150 + 26 * math.cos(a), 100 + 26 * math.sin(a)), (150 + L * math.cos(a), 100 + L * math.sin(a))], mix(Y, WH, 0.4), 0.8)
    cv.circ(150, 100, 22, mix(Y, R, 0.25)); cv.circ(150, 100, 17, Y); cv.circ(150, 100, 11, mix(Y, WH, 0.6))
    for i in range(20):
        a = TAU * i / 20; cv.poly([(612 + 19 * math.cos(a - 0.09), 34 + 19 * math.sin(a - 0.09)), (612 + (30 if i % 2 else 25) * math.cos(a), 34 + (30 if i % 2 else 25) * math.sin(a)), (612 + 19 * math.cos(a + 0.09), 34 + 19 * math.sin(a + 0.09))], Y)
    cv.circ(612, 34, 17, Y, ORANGE, 0.8); cv.circ(606, 30, 1.4, K); cv.circ(618, 30, 1.4, K); cv.arc(612, 35, 8, 7, 20, 160, K, 0.9); cv.circ(602, 37, 2.4, ORANGE); cv.circ(622, 37, 2.4, ORANGE)
    for rad, col in ((40, mix(R, Y, 0.35)), (31, mix(R, Y, 0.6)), (22, Y)): cv.circ(1448, 94, rad, col)
    # moon
    cv.circ(1800, 40, 15, WH); cv.circ(1807, 36, 13.5, K); 
    for cx, cy, cr in ((1790, 44, 1.6), (1793, 36, 1.0), (1796, 50, 1.2)): cv.circ(cx, cy, cr, ICE)
    # clouds
    for _ in range(22):
        x, y = r.uniform(240, 1180), r.uniform(8, 80)
        if abs(x - 612) < 60 and y < 70: continue
        wrap(cloud, cv, x, y, random.Random(int(x)), r.uniform(0.5, 1.1))
    for _ in range(30):
        x, y = r.uniform(1210, 1640), r.uniform(8, 88); L = r.uniform(18, 70)
        cv.ell(x, y, L, r.uniform(1.5, 4), mix(mix(B, R, 0.5), K, 0.3) if x > 1420 else mix(R, WH, 0.35)); cv.ell(x + 3, y + 2.2, L * 0.9, 1.3, Y if x < 1520 else mix(R, Y, 0.3))
    for _ in range(9):
        x, y = r.uniform(30, 230), r.uniform(20, 86); L = r.uniform(18, 50)
        cv.ell(x, y, L, r.uniform(1.5, 3.5), mix(R, B, 0.4)); cv.ell(x + 3, y + 2, L * 0.9, 1.2, mix(Y, R, 0.3))

def skyline(cv):
    r = R0
    for x in range(0, PW, 2):
        col = _hill(x); y0 = yh(x); y1 = yh(x + 2)
        cv.poly([(x, y0), (x + 2.2, y1), (x + 2.2, 102), (x, 102)], col)
        if y0 < 66 and not night(x) : cv.poly([(x, y0), (x + 2.2, y1), (x + 2.2, y1 + (66 - y1) * (0.45 + 0.25 * math.sin(x * 0.4))), (x, y0 + (66 - y0) * (0.45 + 0.25 * math.sin(x * 0.4)))], WH)
    cv.line([(x, yh(x)) for x in range(0, PW + 4, 3)], K, 0.5)
    for x in range(1560, 2000, 3): cv.line([(x, yh(x)), (x + 3, yh(x + 3))], B, 0.7)
    # far firs and hatching on the slopes
    for _ in range(700):
        x = r.uniform(180, 1960); y = r.uniform(yh(x) + 3, 101)
        if y > 99 or yh(x) > 92: continue
        c = (mix(B, K, 0.25) if not night(x) else B)
        cv.line([(x, y), (x, y - 3)], c, 0.5); cv.line([(x - 1.2, y - 0.8), (x, y - 3.4), (x + 1.2, y - 0.8)], c, 0.5)
    # cable car
    cv.line([(688, yh(688)), (820, yh(820) + 1)], K, 0.4)
    for t in (0.3, 0.72):
        gx, gy = 688 + 132 * t, yh(688) + (yh(820) + 1 - yh(688)) * t
        cv.line([(gx, gy), (gx, gy + 3)], K, 0.4); cv.rect(gx - 2.6, gy + 3, gx + 2.6, gy + 7, R, K)
    for px in (688, 754, 820): cv.line([(px, yh(px) - 0), (px, yh(px) - 5)], K, 0.8)
    cv.rect(814, yh(820) - 7, 828, yh(820) + 1, WH, K); cv.poly([(812, yh(820) - 7), (821, yh(820) - 12), (830, yh(820) - 7)], R, K)
    # castle on the crag (dusk) and observatory on the night mountain
    cx, cy = 1590, yh(1590)
    cv.rect(cx - 11, cy - 9, cx + 11, cy + 2, K, B); 
    for d in (-11, 0, 11):
        cv.rect(cx + d - 3, cy - 17, cx + d + 3, cy + 1, K, B)
        for b in (-3, -0.5, 2): cv.rect(cx + d + b, cy - 19, cx + d + b + 1.2, cy - 17, K)
    cv.rect(cx - 1, cy - 12, cx + 1, cy - 8, Y); cv.line([(cx + 11, cy - 19), (cx + 11, cy - 27)], B, 0.5); cv.poly([(cx + 11, cy - 27), (cx + 17, cy - 25.5), (cx + 11, cy - 24)], R)
    cv.ell(cx - 19, cy - 20, 3.2, 4.2, WH); cv.poly([(cx - 22.2, cy - 20), (cx - 22, cy - 12), (cx - 20, cy - 14), (cx - 19, cy - 12), (cx - 17.6, cy - 14), (cx - 16, cy - 12), (cx - 15.8, cy - 20)], WH); cv.circ(cx - 20.2, cy - 21, 0.6, K); cv.circ(cx - 17.8, cy - 21, 0.6, K)
    ox, oy = 1720, yh(1720)
    cv.rect(ox - 12, oy - 8, ox + 12, oy + 2, NAVY, ICE); cv.d.pieslice([(ox - 11) * S, (oy - 19) * S, (ox + 11) * S, (oy + 3) * S], 180, 360, fill=ICE, outline=K)
    cv.poly([(ox - 1, oy - 8), (ox + 3, oy - 19), (ox + 6.5, oy - 17.5), (ox + 3.5, oy - 8)], K); cv.line([(ox + 2, oy - 12), (ox + 15, oy - 30)], Y, 2.2); cv.line([(ox + 2, oy - 12), (ox + 15, oy - 30)], K, 0.5)
    for d in (-8, -4, 8): cv.rect(ox + d - 1, oy - 5, ox + d + 1, oy - 2, Y)
    cv.rect(ox + 16, oy - 5, ox + 30, oy + 2, NAVY, ICE); cv.rect(ox + 20, oy - 3, ox + 22, oy - 1, Y)

def _hill(x): return _interp(x, HILL)

def water_marks(cv):
    r = R0
    for _ in range(5200):
        x, y = r.uniform(0, PW), r.uniform(101, 520)
        if not water(x, y, -2): continue
        L = r.uniform(2, 6) * sc(y); n = nf(x)
        col = r.choice([WH, WH, ICE]) if n < 0.5 else r.choice([B, B, ICE, mix(B, K, 0.3)])
        cv.arc(x, y, L, L * 0.45, 200, 340, col, 0.5)
    for _ in range(260):   # sunrise glitter, sunset glow, moon path
        y = r.uniform(101, 270); x = 150 + r.gauss(0, 6 + (y - 100) * 0.16)
        if water(x, y, -1): cv.line([(x - r.uniform(2, 6), y), (x + r.uniform(2, 6), y)], r.choice([Y, Y, WH, ORANGE]), 0.7)
    for _ in range(200):
        y = r.uniform(101, 500); x = 1905 + r.gauss(0, 10)
        if water(x, y, -1): cv.line([(x - r.uniform(1, 5), y), (x + r.uniform(1, 5), y)], r.choice([WH, ICE, Y]), 0.6)
    for _ in range(300):
        x = r.uniform(1380, 1620); y = ry(x) + r.uniform(-1, 1) * rw(x) * 0.8
        cv.line([(x - r.uniform(2, 5), y), (x + r.uniform(2, 5), y)], r.choice([Y, ORANGE, R, mix(R, Y, 0.5)]), 0.6)
    # banks
    for sgn in (-1, 1):
        pts = [(x, ry(x) + sgn * rw(x)) for x in range(0, PW + 3, 3)]
        cv.line(pts, K, 0.7)
        for x, y in pts[::2]:
            if r.random() < 0.5 and not night(x): cv.line([(x, y), (x + r.uniform(-1, 1), y - sgn * r.uniform(2, 5))], DG if 800 < x < 1300 else K, 0.5)
    pts = [(x, seab(x)) for x in range(0, PW + 3, 3) if seab(x) > 112 and seab(x) < ry(x) - rw(x)]
    for i in range(len(pts) - 1):
        if abs(pts[i + 1][0] - pts[i][0]) < 5: cv.line([pts[i], pts[i + 1]], K, 0.7)
    cv.line([(0, 100.5), (PW, 100.5)], K, 0.35)

def ground_marks(cv):
    r = R0
    for _ in range(15000):
        x, y = r.uniform(0, PW), r.uniform(103, 600)
        if water(x, y, 3): continue
        s = sc(y); n = nf(x); z = x
        onpath = min(abs(y - p1(x)), abs(y - p2(x)), abs(y - p3(x))) < 9 * s
        if n > 0.5 or z < 40:
            c = r.choice([B, B, NAVY, mix(B, K, 0.3)])
            if onpath: cv.line([(x - 2 * s, y), (x + 2 * s, y)], c, 0.4)
            else: cv.line([(x - s, y), (x, y - 2.5 * s), (x + s, y)], c, 0.45)
        elif onpath: cv.line([(x - 2.5 * s, y), (x + 2.5 * s, y)], GREY if z < 1330 else BROWN, 0.4)
        elif z < 400:   # quay stones
            cv.line([(x - 3 * s, y), (x + 3 * s, y)], r.choice([GREY, ICE, GREY, BUFF]), 0.5); 
            if r.random() < 0.3: cv.line([(x, y), (x, y + 2.5 * s)], GREY, 0.4)
        elif z < 800:   # paving
            cv.rect(x - 2.2 * s, y - 1.1 * s, x + 2.2 * s, y + 1.1 * s, None, r.choice([ORANGE, WH, ORANGE, BROWN]), 0.3)
        elif z < 1240:  # meadow
            q = r.random()
            if q < 0.72: cv.line([(x - 1.2 * s, y), (x - 0.3 * s, y - 2.8 * s), (x + 0.4 * s, y), (x + 1.4 * s, y - 2.2 * s)], r.choice([DG, DG, LG]), 0.5)
            else: cv.circ(x, y, 0.9 * s, r.choice([WH, Y, R, WH, PINK])); cv.circ(x, y, 0.3 * s, Y)
        else:
            cv.line([(x - 2.5 * s, y), (x + 2.5 * s, y)], r.choice([BROWN, R, K, ORANGE]), 0.5)
    # far fields: a patchwork with furrows
    for i in range(70):
        x = 215 + i * 24.5 + r.uniform(-4, 4); w = r.uniform(18, 30); y0 = r.uniform(104, 128); y1 = y0 + r.uniform(12, 30)
        if night(x) or water(x, y0, 6) or water(x + w, y1, 6) or water(x, y1, 6) or y1 > 190: continue
        col = r.choice([G, LG, Y, BROWN, DG, ORANGE, WH if x < 420 else G])
        sk = r.uniform(-8, 8)
        cv.poly([(x + sk, y0), (x + w + sk, y0), (x + w, y1), (x, y1)], col, K, 0.35)
        for j in range(1, 6): cv.line([(x + sk + j * w / 6, y0), (x + j * w / 6, y1)], mix(col, K, 0.35), 0.35)

SIGNS = ["BROT", "CAFE", "HUT", "BUCH", "TEE", "OBST", "POST", "BANK", "UHR", "EIS", "KÄSE", "RAD", "FISCH", "TABAK", "BAR", "ZOO"]
def streets():
    r = R0
    rows = [(lambda x: 148.0, 0.55, False), (lambda x: 176.0, 0.6, False), (lambda x: p1(x) - 8, 0.9, False), (lambda x: p2(x) - 11, 0.88, True), (lambda x: p3(x) - 11, 0.86, False), (lambda x: 632.0, 0.9, False)]
    for ri, (fy, dens, lanes) in enumerate(rows):
        x = r.uniform(0, 20)
        while x < PW:
            w = r.uniform(20, 34); y = fy(x); s = sc(y); cx = x + w * s / 2
            ok = free(cx, y) and free(x, y) and free(x + w * s, y) and free(cx, y - 8 * s) and r.random() < dens
            if lanes and min(pd(cx, l) for l in LANES) < w * s / 2 + 7: ok = False
            if ri < 2 and abs(y - rail(cx)) < 6: ok = False
            z = cx % PW
            if 800 < z < 1215 and r.random() < (0.8 if ri >= 2 else 0.5): ok = False        # the park stays open
            if ri == 3 and 420 < z < 790: ok = False                                          # the square stays open
            if ok:
                k = dict(s=s, w=w, night=night(z))
                if z < 400: k.update(wall=r.choice([R, WH, Y, BUFF, ICE]), kind=r.choice(["gable", "step", "gable", "side"]), floors=r.choice([3, 3, 4]))
                elif z < 800: k.update(floors=r.choice([2, 3, 3, 4]))
                elif z < 1215: k.update(wall=r.choice([WH, Y, BUFF]), roof=R, floors=2)
                elif z < 1600: k.update(wall=r.choice([R, ORANGE, BROWN, R, BUFF]), roof=r.choice([K, K, BROWN]), kind=r.choice(["side", "gable", "side"]), glow=dusk(z) * 0.75, floors=r.choice([2, 2, 3]))
                else: k.update(lit=0.32, floors=r.choice([2, 2, 3]))
                if ri in (2, 3, 4) and r.random() < 0.42 and w > 24: k.update(shop=True, sign=r.choice(SIGNS) if r.random() < 0.7 else None)
                if ri == 0: k.update(floors=r.choice([1, 2]), smoke=False)
                add(y, house, cx, **k)
            elif free(cx, y) and r.random() < 0.6:
                add(y, fir if (z > 1560 or z < 30 or ri < 2 and r.random() < 0.4) else tree, cx, s=s, night=night(z), **({} if z > 1560 or z < 30 else {}))
            x += w * s + (r.uniform(1, 5) if r.random() < 0.8 else r.uniform(8, 20)) * s

def woods():
    r = R0
    for _ in range(520):
        x, y = r.uniform(0, PW), r.uniform(108, 600)
        z = x; s = sc(y)
        near_path = min(abs(y - p1(x)), abs(y - p2(x)), abs(y - p3(x))) < 12 * s
        if not free(x, y, 5) or near_path: continue
        dens = 0.9 if (1600 < z < 1760 and y < 300) else 0.7 if 800 < z < 1215 else 0.3 if z > 1560 else 0.22
        if r.random() > dens: continue
        if 430 < z < 780 and 380 < y < 460: continue
        n = night(z)
        if n or (y < 200 and r.random() < 0.5): add(y, fir, x, s=s, night=n)
        else: add(y, tree, x, s=s, night=n, fruit=r.choice([None, None, R, Y, ORANGE]) if 800 < z < 1215 else None, bare=(1240 < z < 1560 and r.random() < 0.3))

PROPS = [None] * 9 + ["bag", "bag", "basket", "basket", "umbrella", "balloon", "box", "flag", "pram", "broom", "sack", "tray"]
def crowd():
    r = R0
    n = 0
    for _ in range(4200):
        x = r.uniform(0, PW); q = r.random()
        if q < 0.14: y = p1(x) + r.gauss(0, 7)
        elif q < 0.3: y = p2(x) + r.gauss(0, 9)
        elif q < 0.42: y = p3(x) + r.gauss(0, 9)
        else: y = r.uniform(205, 598)
        if y < 200 or y > 599 or water(x, y, 4): continue
        if (852 < x < 962 and 410 < y < 452) or (1052 < x < 1132 and 490 < y < 540) or (1298 < x < 1412 and 408 < y < 450): continue
        z = x; nt = night(z)
        dens = 0.2 if nt else (0.8 if 400 < z < 800 else 0.6)
        if 430 < z < 780 and 392 < y < 462: dens = 0.9
        if r.random() > dens: continue
        s = sc(y); kind = r.random()
        if kind < 0.06: add(y, dog, x, s=s, face=r.choice([-1, 1]), night=nt)
        elif kind < 0.075: add(y, cat, x, s=s, face=r.choice([-1, 1]), night=nt, col=r.choice([K, ORANGE, WH]) if not nt else NAVY)
        elif kind < 0.22: add(y, child, x, s=s, pose=r.choice(["run", "walk", "wave", "run"]), prop=r.choice([None, None, "balloon", "flag", "kite" if 800 < z < 1200 else None]), night=nt)
        else:
            prop = r.choice(PROPS)
            if nt and r.random() < 0.5: prop = "lantern"
            add(y, person, x, s=s, pose=r.choice(["walk", "walk", "walk", "stand", "wave", "carry" if prop in ("tray", "box") else "walk", "run"]), prop=prop, night=nt)
        n += 1
    for _ in range(420):                       # wheels, benches and barrows along the streets
        x = r.uniform(0, PW); p = r.choice([p1, p2, p3]); y = p(x) + r.uniform(-5, 6)
        if water(x, y, 5): continue
        s = sc(y); nt = night(x); q = r.random(); f = r.choice([-1, 1])
        if nt and r.random() < 0.6: continue
        if q < 0.36: add(y, bike, x, s=s, face=f, frame=r.choice([K, R, B, G]), night=nt)
        elif q < 0.5: add(y, cart, x, s=s * 0.9, face=f, night=nt)
        elif q < 0.64: add(y, car, x, s=s * 0.9, face=f, night=nt, kind=r.choice(["car", "car", "van", "bus"]))
        elif q < 0.9: add(p(x) - 8 * s, bench, x, s=s, night=nt, n=r.choice([1, 2, 3]))
        else: add(y, stall, x, s=s * 0.9, night=nt)
    return n
