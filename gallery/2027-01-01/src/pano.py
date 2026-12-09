"""Ein Tag in Wimmelstadt — one continuous 2000x600 cyclorama, dawn to night, wrapping at the ends.
build() returns the 3x image; panel(n) crops slot n (1..5) and writes it to $OUT_RAW."""
import os
from scene import *
from scene import R0
import world

def P(x, y, **k): add(y, person, x, s=k.pop("s", sc(y)), night=k.pop("night", night(x)), **k)
def Kd(x, y, **k): add(y, child, x, s=k.pop("s", sc(y)), night=k.pop("night", night(x)), **k)

# ------------------------------------------------------------------ infrastructure
def deck(cv, x, y, r, hw=6, nt=False, piles=False, wall=False):
    c = BUFF if not nt else mix(B, K, 0.5); ol = K if not nt else B
    if wall: cv.rect(x - 3.6, y - hw, x + 3.6, y + hw + 7, GREY if not nt else NAVY)
    if piles: cv.line([(x, y + hw), (x, y + hw + 9)], BROWN if not nt else B, 1.4); cv.arc(x, y + hw + 9, 3, 1.2, 0, 360, WH if not nt else B, 0.4)
    cv.rect(x - 3.6, y - hw, x + 3.6, y + hw, c)
    cv.line([(x - 3.6, y - hw), (x + 3.6, y - hw)], ol, 0.6); cv.line([(x - 3.6, y + hw), (x + 3.6, y + hw)], ol, 0.9)
    cv.line([(x, y - hw), (x, y - hw - 3)], ol, 0.5); cv.line([(x - 3.6, y - hw - 3), (x + 3.6, y - hw - 3)], ol, 0.4)
def vbridge(cv, x, y, r, y1=0, nt=False):
    c = WH if not nt else mix(B, K, 0.45); ol = K if not nt else B
    for i in range(3):
        yy = y + (y1 - y) * (i + 0.5) / 3
        cv.ell(x + 7.5, yy, 3.5, (y1 - y) / 7.5, K if not nt else NAVY)
    cv.rect(x - 7, y - 3, x + 7, y1 + 3, c, ol, 0.6)
    for d in (-5.5, 5.5): cv.line([(x + d, y - 3), (x + d, y1 + 3)], ol, 0.5)
    for i in range(int((y1 - y) / 5) + 2): cv.line([(x - 5.5, y - 2 + i * 5), (x + 5.5, y - 2 + i * 5)], GREY if not nt else B, 0.3)
def railpiece(cv, x, y, r, arch=False, nt=False, s=0.6):
    ol = K if not nt else B
    if arch:
        cv.rect(x - 7.2, y, x + 7.2, y + 20, R if not nt else mix(R, K, 0.72), ol, 0.4)
        cv.d.pieslice([(x - 5) * S, (y + 5) * S, (x + 5) * S, (y + 17) * S], 180, 360, fill=K if not nt else NAVY); cv.rect(x - 5, y + 11, x + 5, y + 20, K if not nt else NAVY)
        for i in range(3): cv.line([(x - 7.2, y + 2 + i * 6), (x - 5, y + 2 + i * 6)], BROWN, 0.3)
    else: cv.poly([(x - 7.2, y), (x + 7.2, y), (x + 7.2, y + 3), (x - 7.2, y + 3)], GREY if not nt else NAVY)
    for d in (-4.5, 0, 4.5): cv.line([(x + d, y - 0.4), (x + d, y + 1.6)], BROWN if not nt else B, 0.9)
    cv.line([(x - 7.2, y - 0.2), (x + 7.2, y - 0.2)], ol, 0.5); cv.line([(x - 7.2, y + 1.4), (x + 7.2, y + 1.4)], ol, 0.5)

def infrastructure():
    r = R0
    for p, hw, kind in ((p1, 6, "mole"), (p2, 7, "pier"), (p3, 8, "pier")):
        for x in range(0, PW, 7):
            y = p(x)
            if water(x, y, 0): add(y + hw * sc(y), deck, x, hw=hw * sc(y), nt=night(x), piles=(kind == "pier" and (x // 7) % 3 == 0), wall=(kind == "mole"))
        for _ in range(60):
            x = r.uniform(0, PW); y = p(x) + r.uniform(-3, 4)
            if water(x, p(x), 0): P(x, y + 2, pose=r.choice(["walk", "stand", "wave"]), prop=r.choice([None, "rod", "rod", "lantern" if night(x) else None, "umbrella"]))
    for lx in LANES:
        y0, y1 = ry(lx) - rw(lx), ry(lx) + rw(lx)
        add(y0 - 4, vbridge, lx, y1=y1, nt=night(lx))
        for _ in range(3): P(lx + r.uniform(-3, 3), r.uniform(y0, y1 + 2), pose="walk", prop="lantern" if night(lx) else None)
    for x in range(0, PW, 14):
        y = rail(x)
        add(y - 0.5, railpiece, x, arch=(water(x, y + 6, 4) or 1215 < x < 1640), nt=night(x))
    for p in (p2, p3):
        for x in range(20, PW, 58):
            y = p(x) - 9 * sc(p(x))
            if not water(x, y, 3): add(y, lamp, x, s=sc(y), lit=(x > 1320 or x < 70), night=night(x))

# ------------------------------------------------------------------ landmarks
def lighthouse(cv, x, y, r):
    cv.poly([(x - 46, y + 4), (x - 34, y - 16), (x - 8, y - 26), (x + 22, y - 22), (x + 40, y - 8), (x + 48, y + 4)], NAVY, ICE, 0.6)
    for i in range(14): cv.line([(x - 36 + i * 6, y - 2 - r.uniform(0, 14)), (x - 32 + i * 6, y - 6 - r.uniform(0, 12))], B, 0.5)
    H = 300; n = 9
    for i in range(n):
        y0, y1 = y - 22 - H * i / n, y - 22 - H * (i + 1) / n
        w0, w1 = 17 - 7 * i / n, 17 - 7 * (i + 1) / n
        cv.poly([(x - w0, y0), (x + w0, y0), (x + w1, y1), (x - w1, y1)], R if i % 2 == 0 else WH, K, 0.4)
        cv.poly([(x + w0 * 0.45, y0), (x + w0, y0), (x + w1, y1), (x + w1 * 0.45, y1)], mix(R, K, 0.35) if i % 2 == 0 else ICE)
        if i in (1, 3, 5, 7): cv.rect(x - 2.4, y0 - 22, x + 2.4, y0 - 12, Y, K)
    cv.rect(x - 4, y - 36, x + 4, y - 22, BROWN, K)
    ty = y - 22 - H
    cv.rect(x - 15, ty - 3, x + 15, ty + 1, K)
    for d in range(-14, 15, 4): cv.line([(x + d, ty - 3), (x + d, ty - 10)], ICE, 0.5)
    cv.line([(x - 15, ty - 10), (x + 15, ty - 10)], ICE, 0.7)
    cv.rect(x - 8, ty - 22, x + 8, ty - 3, Y, K); cv.circ(x, ty - 12.5, 5.5, WH); 
    for d in (-4, 0, 4): cv.line([(x + d, ty - 22), (x + d, ty - 3)], K, 0.5)
    cv.poly([(x - 11, ty - 22), (x, ty - 36), (x + 11, ty - 22)], R, K); cv.line([(x, ty - 36), (x, ty - 44)], ICE, 0.6); cv.circ(x, ty - 45, 1.4, Y)
    person(cv, x - 11, ty - 3, r, 0.8, pose="wave", face=-1, coat=Y, hat="cap", pcol=B, night=True, prop="scope")
def beams(cv):
    r = random.Random(77); lx, ly = 1966, 598 - 22 - 300 - 12.5
    for a0, a1, L in ((math.radians(212), math.radians(222), 300), (math.radians(-44), math.radians(-34), 230)):
        for _ in range(1000):
            a = r.uniform(a0, a1); t = r.random() ** 0.6 * L
            for off in (0, -PW):
                cv.circ(lx + off + t * math.cos(a), ly + t * math.sin(a), 0.42, Y if r.random() < 0.7 else WH)

def townhall(cv, x, y, r):
    s = sc(y); w, h = 46 * s, 40 * s
    cv.rect(x - w, y - h, x + w, y, BUFF, K, 0.6)
    for i in range(7):
        ax = x - w + (i + 0.5) * 2 * w / 7
        cv.d.pieslice([(ax - 4.6 * s) * S, (y - 15 * s) * S, (ax + 4.6 * s) * S, (y - 5 * s) * S], 180, 360, fill=K); cv.rect(ax - 4.6 * s, y - 10 * s, ax + 4.6 * s, y, K)
        if i % 2: person(cv, ax, y - 0.5, r, s * 0.8, pose="stand")
    for f in range(2):
        for i in range(9):
            wx = x - w + (i + 0.5) * 2 * w / 9; wy = y - (24 + f * 11) * s
            cv.rect(wx - 2.2 * s, wy, wx + 2.2 * s, wy + 7 * s, B, K, 0.3); cv.line([(wx, wy), (wx, wy + 7 * s)], WH, 0.4)
            cv.rect(wx - 3 * s, wy + 7 * s, wx + 3 * s, wy + 8.2 * s, R)
    cv.poly([(x - w - 2 * s, y - h), (x - w + 6 * s, y - h - 20 * s), (x + w - 6 * s, y - h - 20 * s), (x + w + 2 * s, y - h)], R, K, 0.6)
    for i in range(1, 5): cv.line([(x - w + i * 1.6 * s, y - h - i * 4 * s), (x + w - i * 1.6 * s, y - h - i * 4 * s)], mix(R, K, 0.4), 0.4)
    for d in (-28, -14, 14, 28): cv.poly([(x + d * s - 3.4 * s, y - h - 5 * s), (x + d * s, y - h - 11 * s), (x + d * s + 3.4 * s, y - h - 5 * s)], WH, K); cv.rect(x + d * s - 1.2 * s, y - h - 8 * s, x + d * s + 1.2 * s, y - h - 5 * s, B)
    tw = 11 * s
    cv.rect(x - tw, y - h - 56 * s, x + tw, y - h + 2 * s, WH, K, 0.6)
    clock(cv, x, y - h - 40 * s, 8 * s, 12, 0)
    cv.rect(x - 3 * s, y - h - 24 * s, x + 3 * s, y - h - 12 * s, B, K); cv.rect(x - 13 * s, y - h - 10 * s, x + 13 * s, y - h - 8 * s, K)
    person(cv, x, y - h - 10 * s, r, s * 0.9, pose="wave", coat=R, hat="top")
    for d in range(-12, 13, 4): cv.line([(x + d * s, y - h - 10 * s), (x + d * s, y - h - 14 * s)], K, 0.4)
    cv.poly([(x - tw - 2 * s, y - h - 56 * s), (x - 5 * s, y - h - 72 * s), (x + 5 * s, y - h - 72 * s), (x + tw + 2 * s, y - h - 56 * s)], G, K, 0.6)
    cv.poly([(x - 5 * s, y - h - 72 * s), (x, y - h - 96 * s), (x + 5 * s, y - h - 72 * s)], G, K, 0.6)
    cv.line([(x, y - h - 96 * s), (x, y - h - 108 * s)], K, 0.6); cv.poly([(x, y - h - 108 * s), (x + 9 * s, y - h - 105.5 * s), (x, y - h - 103 * s)], R, K)
    for sg in (-1, 1):
        for i in range(12):
            t = i / 11; bx = x + sg * (tw + t * (w + 26 * s - tw)); by = y - h - 50 * s + t * 44 * s + 9 * s * math.sin(math.pi * t)
            cv.poly([(bx - 1.6 * s, by), (bx + 1.6 * s, by), (bx, by + 3.6 * s)], [R, Y, B, G, WH][i % 5], K, 0.25)
    cv.rect(x - 16 * s, y - 20.5 * s, x + 16 * s, y - 16 * s, WH, K); cv.text(x, y - 18.3 * s, "RATHAUS", 3.8 * s, K)

def church(cv, x, y, r, nt=False):
    s = sc(y)
    cv.rect(x - 4 * s, y - 30 * s, x + 34 * s, y, WH, K, 0.5); cv.poly([(x - 6 * s, y - 30 * s), (x - 1 * s, y - 44 * s), (x + 31 * s, y - 44 * s), (x + 36 * s, y - 30 * s)], R, K, 0.5)
    for i in range(4): cv.d.pieslice([(x + 4 * s + i * 7.5 * s - 2 * s) * S, (y - 24 * s) * S, (x + 4 * s + i * 7.5 * s + 2 * s) * S, (y - 18 * s) * S], 180, 360, fill=B, outline=K); cv.rect(x + 2 * s + i * 7.5 * s, y - 21 * s, x + 6 * s + i * 7.5 * s, y - 8 * s, [B, R, Y, G][i], K, 0.3)
    cv.rect(x - 22 * s, y - 62 * s, x - 4 * s, y, WH, K, 0.5)
    clock(cv, x - 13 * s, y - 50 * s, 5.5 * s, 11, 0)
    cv.rect(x - 15.5 * s, y - 38 * s, x - 10.5 * s, y - 28 * s, K); cv.circ(x - 13 * s, y - 31 * s, 1.8 * s, Y)
    cv.poly([(x - 24 * s, y - 62 * s), (x - 13 * s, y - 104 * s), (x - 2 * s, y - 62 * s)], K, K); cv.line([(x - 18 * s, y - 62 * s), (x - 13 * s, y - 100 * s)], GREY, 0.5)
    cv.line([(x - 13 * s, y - 104 * s), (x - 13 * s, y - 114 * s)], K, 0.7); cv.line([(x - 16 * s, y - 110 * s), (x - 10 * s, y - 110 * s)], K, 0.7)
    cv.d.pieslice([(x - 17.5 * s) * S, (y - 16 * s) * S, (x - 8.5 * s) * S, (y - 4 * s) * S], 180, 360, fill=BROWN, outline=K); cv.rect(x - 17.5 * s, y - 10 * s, x - 8.5 * s, y, BROWN, K)
def wedding(x, y):
    r = R0
    P(x, y, coat=WH, dress=True, hat="hair", pose="stand", prop="basket", face=1); P(x + 7, y, coat=K, legs=K, dress=False, hat="top", pose="wave", face=-1)
    for i in range(12): P(x - 26 + i * 5.6 + (22 if i > 4 else 0), y + 7 + r.uniform(-2, 5), pose=r.choice(["wave", "stand", "reach"]), face=1 if i < 5 else -1)
    def confetti(cv, x, y, r):
        for _ in range(90): cv.circ(x + r.gauss(4, 16), y - r.uniform(2, 30), 0.55, r.choice([R, WH, B, G, PINK, Y]))
    add(y + 14, confetti, x)

def school(cv, x, y, r):
    s = sc(y)
    cv.rect(x - 30 * s, y - 26 * s, x + 30 * s, y, R, K, 0.5); cv.poly([(x - 32 * s, y - 26 * s), (x - 26 * s, y - 38 * s), (x + 26 * s, y - 38 * s), (x + 32 * s, y - 26 * s)], K, K)
    for f in range(2):
        for i in range(7):
            if f == 0 and i == 3: continue
            wx = x - 26 * s + i * 8.7 * s; cv.rect(wx - 2.6 * s, y - (22 - f * 12) * s, wx + 2.6 * s, y - (15 - f * 12) * s, ICE, K, 0.3); cv.line([(wx, y - (22 - f * 12) * s), (wx, y - (15 - f * 12) * s)], WH, 0.4)
            if (i + f) % 3 == 0: cv.circ(wx, y - (17.5 - f * 12) * s, 1.5 * s, r.choice(SKINS))
    cv.rect(x - 3.5 * s, y - 10 * s, x + 3.5 * s, y, G, K); cv.rect(x - 5 * s, y - 50 * s, x + 5 * s, y - 38 * s, WH, K); cv.poly([(x - 7 * s, y - 50 * s), (x, y - 58 * s), (x + 7 * s, y - 50 * s)], K); cv.circ(x, y - 44 * s, 2.6 * s, Y, K)
    cv.rect(x - 14 * s, y - 14.5 * s, x + 14 * s, y - 10.6 * s, WH, K); cv.text(x, y - 12.5 * s, "SCHULE", 3.6 * s, K)

def fountain(cv, x, y, r):
    s = sc(y)
    cv.ell(x, y, 19 * s, 7 * s, GREY, K, 0.6); cv.ell(x, y - 1.2 * s, 16 * s, 5.2 * s, B); 
    for i in range(30): cv.arc(x + r.uniform(-13, 13) * s, y - 1 * s + r.uniform(-3.5, 3.5) * s, 2 * s, 1 * s, 200, 340, WH, 0.4)
    cv.rect(x - 1.6 * s, y - 16 * s, x + 1.6 * s, y - 2 * s, GREY, K); cv.ell(x, y - 16 * s, 8 * s, 2.4 * s, GREY, K); cv.rect(x - 1 * s, y - 25 * s, x + 1 * s, y - 16 * s, GREY, K); cv.ell(x, y - 25 * s, 4 * s, 1.5 * s, GREY, K)
    for sg in (-1, 1):
        for k, (ex, ey) in enumerate(((7.5, 16), (12, 2), (3.6, 25))):
            pts = [(x + sg * ex * s * t, y - 27 * s + (27 - ey) * s * t * t - (6 if k < 2 else 2) * s * math.sin(math.pi * t) * (1 - t)) for t in [i / 8 for i in range(9)]]
            cv.line(pts, WH, 0.7); cv.line([(a + 0.7, b) for a, b in pts], ICE, 0.4)
    goose(cv, x + 9 * s, y + 1 * s, r, s * 0.9, face=-1)
    child(cv, x - 10 * s, y + 2.5 * s, r, s, pose="wave", face=1); child(cv, x - 3 * s, y + 4 * s, r, s, pose="reach")
def statue(cv, x, y, r):
    s = sc(y)
    cv.rect(x - 7 * s, y - 12 * s, x + 7 * s, y, GREY, K); cv.rect(x - 8.5 * s, y - 13.5 * s, x + 8.5 * s, y - 12 * s, WH, K); cv.rect(x - 8.5 * s, y - 1.5 * s, x + 8.5 * s, y, WH, K)
    horse(cv, x, y - 13.5 * s, r, s * 0.95, col=G, face=1); person(cv, x - 1 * s, y - 21 * s, r, s * 0.85, coat=G, legs=G, skin=G, hat="top", pose="wave", face=1, prop="flag", pcol=G)
    cv.ell(x + 0.5 * s, y - 42 * s, 1.8 * s, 1.2 * s, WH, K); cv.text(x, y - 6.5 * s, "1727", 3 * s, K)
def bandstand(cv, x, y, r):
    s = sc(y)
    cv.poly([(x - 20 * s, y - 4 * s), (x + 20 * s, y - 4 * s), (x + 16 * s, y), (x - 16 * s, y)], WH, K); cv.rect(x - 20 * s, y - 7 * s, x + 20 * s, y - 4 * s, R, K)
    props = ["horn", "drum", "horn", "horn", "drum", "horn"]
    for i in range(6): person(cv, x - 15 * s + i * 6 * s, y - 7 * s, r, s * 0.85, coat=B, hat="cap", pcol=R, pose="carry", face=1 if i < 3 else -1, prop=props[i])
    for d in (-19, -7, 7, 19): cv.line([(x + d * s, y - 7 * s), (x + d * s, y - 30 * s)], K, 0.7)
    cv.poly([(x - 23 * s, y - 30 * s), (x, y - 44 * s), (x + 23 * s, y - 30 * s)], R, K)
    for i in range(8): cv.poly([(x - 23 * s + i * 5.75 * s, y - 30 * s), (x - 23 * s + (i + 1) * 5.75 * s, y - 30 * s), (x - 23 * s + (i + 0.5) * 5.75 * s, y - 26 * s)], WH if i % 2 else Y, K, 0.3)
    cv.circ(x, y - 45 * s, 1.6 * s, Y, K)
    for i in range(7): cv.text(x - 18 * s + i * 6 * s + r.uniform(-1, 1), y - 34 * s - i % 3 * 5 * s - 14 * s, "♪", 5 * s, K)
def cafe(cv, x, y, r, pcol=R):
    s = sc(y)
    cv.line([(x, y), (x, y - 20 * s)], K, 0.6); cv.rect(x - 5 * s, y - 7 * s, x + 5 * s, y - 6 * s, K); cv.line([(x - 3 * s, y - 6 * s), (x - 3 * s, y)], K, 0.5); cv.line([(x + 3 * s, y - 6 * s), (x + 3 * s, y)], K, 0.5)
    person(cv, x - 8 * s, y, r, s * 0.9, pose="sit", face=1); person(cv, x + 8 * s, y, r, s * 0.9, pose="sit", face=-1)
    cv.circ(x - 2 * s, y - 8 * s, 1 * s, WH, K); cv.circ(x + 2 * s, y - 8 * s, 1 * s, WH, K)
    for i in range(6): cv.poly([(x, y - 23 * s), (x - 12 * s + i * 4 * s, y - 17 * s), (x - 8 * s + i * 4 * s, y - 17 * s)], pcol if i % 2 else WH, K, 0.3)
def juggler(cv, x, y, r):
    s = sc(y); cv.circ(x, y - 3 * s, 3 * s, None, K, 0.6); cv.line([(x, y - 3 * s), (x, y - 9 * s)], K, 0.6)
    person(cv, x, y - 7 * s, r, s, pose="wave", coat=Y, legs=R, hat="top", face=1)
    for i in range(6): a = math.pi * (0.15 + 0.7 * i / 5); cv.circ(x + 10 * s * math.cos(a), y - 26 * s - 9 * s * math.sin(a), 1.2 * s, [R, B, G, WH, R, B][i], K, 0.3)

def crane(cv, x, y, r):
    s = sc(y); H = 62 * s
    for i in range(9):
        y0, y1 = y - i * H / 9, y - (i + 1) * H / 9
        cv.line([(x - 4 * s, y0), (x + 4 * s, y1)], K, 0.5); cv.line([(x + 4 * s, y0), (x - 4 * s, y1)], K, 0.5)
    for d in (-4, 4): cv.line([(x + d * s, y), (x + d * s, y - H)], K, 0.9)
    cv.rect(x - 7 * s, y - H - 10 * s, x + 7 * s, y - H, R, K); cv.rect(x - 5 * s, y - H - 8 * s, x - 0.5 * s, y - H - 3 * s, ICE, K); cv.circ(x - 2.6 * s, y - H - 5 * s, 1.3 * s, BUFF)
    jx, jy = x - 62 * s, y - H - 22 * s
    cv.line([(x - 6 * s, y - H - 4 * s), (jx, jy)], K, 1.2); cv.line([(x, y - H - 10 * s), (jx, jy)], K, 0.6); cv.line([(x + 7 * s, y - H - 8 * s), (x + 20 * s, y - H - 2 * s)], K, 1.4); cv.rect(x + 16 * s, y - H - 5 * s, x + 24 * s, y - H + 3 * s, K)
    for i in range(1, 8): t = i / 8; cv.line([(x - 6 * s + (jx - x + 6 * s) * t, y - H - 4 * s + (jy - y + H + 4 * s) * t), (x + (jx - x) * (t - 0.08), y - H - 10 * s + (jy - y + H + 10 * s) * (t - 0.08))], K, 0.4)
    cv.line([(jx, jy), (jx, jy + 44 * s)], K, 0.5)
    for d in (-1, 1): cv.line([(jx, jy + 44 * s), (jx + d * 6 * s, jy + 52 * s)], K, 0.4)
    cv.rect(jx - 6 * s, jy + 52 * s, jx + 6 * s, jy + 62 * s, ORANGE, K); cv.line([(jx - 6 * s, jy + 57 * s), (jx + 6 * s, jy + 57 * s)], K, 0.4); cv.line([(jx, jy + 52 * s), (jx, jy + 62 * s)], K, 0.4)
def cargo(cv, x, y, r):
    s = sc(y)
    for i in range(9):
        cx, cy = x + (i % 4) * 7 * s + (i // 4) * 3 * s, y - (i // 4) * 6.4 * s
        if i < 6: cv.rect(cx - 3.3 * s, cy - 6.4 * s, cx + 3.3 * s, cy, r.choice([ORANGE, BUFF, G, B, R]), K); cv.line([(cx - 3.3 * s, cy - 3.2 * s), (cx + 3.3 * s, cy - 3.2 * s)], K, 0.3)
        else: cv.ell(cx + 22 * s, y - 4 * s, 2.8 * s, 4 * s, BROWN, K); cv.line([(cx + 19.4 * s, y - 4 * s), (cx + 24.6 * s, y - 4 * s)], Y, 0.4)
def nets(cv, x, y, r):
    s = sc(y)
    for d in (-14, 0, 14): cv.line([(x + d * s, y), (x + d * s, y - 16 * s)], BROWN, 0.8)
    for i in range(15):
        cv.line([(x - 14 * s + i * 2 * s, y - 16 * s), (x - 14 * s + i * 2 * s + 3 * s, y - 4 * s)], B, 0.3); cv.line([(x - 14 * s + i * 2 * s, y - 16 * s), (x - 14 * s + i * 2 * s - 3 * s, y - 4 * s)], B, 0.3)
    cv.line([(x - 14 * s, y - 16 * s), (x + 14 * s, y - 16 * s)], K, 0.6)
    for i in range(5): cv.ell(x - 10 * s + i * 5 * s, y - 17.5 * s, 1.6 * s, 0.9 * s, ICE, K, 0.3)
def swimmer(cv, x, y, r):
    cv.circ(x, y - 1.5, 1.8 * sc(y), r.choice(SKINS), K); cv.arc(x, y, 5 * sc(y), 1.6 * sc(y), 0, 360, WH, 0.5); cv.line([(x + 2 * sc(y), y - 1), (x + 4.5 * sc(y), y - 4 * sc(y))], BUFF, 0.8)
    cv.d.pieslice([(x - 1.9 * sc(y)) * S, (y - 1.5 - 2 * sc(y)) * S, (x + 1.9 * sc(y)) * S, (y - 1.5 + 1.4 * sc(y)) * S], 180, 360, fill=r.choice([R, Y, WH]))

def ferris(cv, x, y, r):
    s = sc(y); Rr = 60 * s; cx, cy = x, y - 68 * s
    for d in (-1, 1): cv.line([(cx, cy), (x + d * 26 * s, y)], K, 1.6); cv.line([(cx, cy), (x + d * 26 * s, y)], R, 0.7)
    cv.rect(x - 30 * s, y - 3 * s, x + 30 * s, y, B, K)
    for rr in (Rr, Rr * 0.72, Rr * 0.14): cv.arc(cx, cy, rr, rr, 0, 360, K, 0.8)
    cv.arc(cx, cy, Rr - 1, Rr - 1, 0, 360, Y, 0.5)
    for i in range(24): a = TAU * i / 24; cv.line([(cx, cy), (cx + Rr * math.cos(a), cy + Rr * math.sin(a))], K if i % 2 else R, 0.45)
    for i in range(12):
        a = TAU * i / 12 + 0.26; gx, gy = cx + Rr * math.cos(a), cy + Rr * math.sin(a)
        cv.line([(gx, gy), (gx, gy + 3 * s)], K, 0.5)
        cv.d.pieslice([(gx - 5 * s) * S, (gy - 1 * s) * S, (gx + 5 * s) * S, (gy + 9 * s) * S], 0, 180, fill=[R, Y, B, WH, G, ORANGE][i % 6], outline=K)
        for d in (-1.8, 1.8): cv.circ(gx + d * s, gy + 2.6 * s, 1.5 * s, r.choice(SKINS), K, 0.3)
        cv.poly([(gx - 5.5 * s, gy + 0.4 * s), (gx, gy - 3 * s), (gx + 5.5 * s, gy + 0.4 * s)], [Y, R, WH, B, R, G][i % 6], K, 0.3)
    cv.circ(cx, cy, 3.4 * s, Y, K)
    cv.rect(x - 9 * s, y - 14 * s, x + 9 * s, y - 3 * s, WH, K); cv.poly([(x - 11 * s, y - 14 * s), (x, y - 20 * s), (x + 11 * s, y - 14 * s)], R, K); cv.rect(x - 3 * s, y - 11 * s, x + 3 * s, y - 6 * s, K); cv.circ(x, y - 8.4 * s, 1.6 * s, BUFF)
def carousel(cv, x, y, r):
    s = sc(y)
    cv.ell(x, y - 1 * s, 26 * s, 5 * s, R, K); cv.ell(x, y - 3 * s, 26 * s, 5 * s, WH, K)
    for i in range(6):
        hx = x - 20 * s + i * 8 * s; hy = y - 5 * s - (i % 2) * 4 * s
        cv.line([(hx, y - 34 * s), (hx, hy)], Y, 0.6)
        horse(cv, hx, hy, r, s * 0.55, col=[WH, K, BROWN, WH, ORANGE, WH][i], face=1); child(cv, hx - 1 * s, hy - 6 * s, r, s * 0.9, pose="wave", face=1)
    for i in range(10): cv.poly([(x, y - 54 * s), (x - 30 * s + i * 6 * s, y - 36 * s), (x - 24 * s + i * 6 * s, y - 36 * s)], R if i % 2 else WH, K, 0.3)
    cv.rect(x - 30 * s, y - 36 * s, x + 30 * s, y - 32 * s, Y, K)
    for i in range(12): cv.circ(x - 27.5 * s + i * 5 * s, y - 34 * s, 1 * s, [R, B, G][i % 3])
    cv.line([(x, y - 54 * s), (x, y - 62 * s)], K, 0.6); cv.poly([(x, y - 62 * s), (x + 7 * s, y - 60 * s), (x, y - 58 * s)], B, K)
def bigtop(cv, x, y, r):
    s = sc(y)
    n = 14
    for i in range(n):
        x0, x1 = x - 50 * s + i * 100 * s / n, x - 50 * s + (i + 1) * 100 * s / n
        cv.rect(x0, y - 22 * s, x1, y, R if i % 2 else WH, K, 0.3)
        cv.poly([(x0, y - 22 * s), (x1, y - 22 * s), (x + (i + 1 - n / 2) * 2.2 * s, y - 56 * s), (x + (i - n / 2) * 2.2 * s, y - 56 * s)], Y if i % 2 else R, K, 0.3)
        cv.poly([(x0, y - 22 * s), (x1, y - 22 * s), ((x0 + x1) / 2, y - 17 * s)], B if i % 2 else Y, K, 0.3)
    cv.poly([(x - 7 * s, y), (x, y - 17 * s), (x + 7 * s, y)], K)
    for d in (-12, 0, 12): cv.line([(x + d * s, y - 56 * s), (x + d * s, y - 68 * s)], K, 0.6); cv.poly([(x + d * s, y - 68 * s), (x + d * s + 8 * s, y - 65.5 * s), (x + d * s, y - 63 * s)], [B, R, G][int(d / 12) + 1], K)
    for sg in (-1, 1):
        for i in range(4): cv.line([(x + sg * 50 * s, y - 22 * s), (x + sg * (58 + i * 3) * s, y)], K, 0.35)
    cv.rect(x - 18 * s, y - 30 * s, x + 18 * s, y - 24 * s, WH, K); cv.text(x, y - 27 * s, "ZIRKUS", 4.6 * s, R)
def pitch(cv, x, y, r):
    s = sc(y); w, h = 46 * s, 17 * s
    cv.poly([(x - w + 6 * s, y - h), (x + w + 6 * s, y - h), (x + w - 6 * s, y + h), (x - w - 6 * s, y + h)], LG, WH, 0.9)
    cv.line([(x + 6 * s, y - h), (x - 6 * s, y + h)], WH, 0.7); cv.ell(x, y, 8 * s, 5 * s, None, WH, 0.7)
    for sg in (-1, 1):
        gx = x + sg * w; cv.rect(gx - 2 * s, y - 9 * s, gx + 2 * s, y - 1 * s, None, WH, 0.9)
        for i in range(4): cv.line([(gx - 2 * s, y - 9 * s + i * 2.4 * s), (gx + 2 * s, y - 9 * s + i * 2.4 * s)], WH, 0.3)
        person(cv, gx - sg * 4 * s, y + 2 * s, r, s * 0.9, pose="wave", coat=Y, hat="cap", face=-sg)
    for i in range(14):
        px, py = x + r.uniform(-0.8, 0.8) * w, y + r.uniform(-0.75, 0.85) * h
        person(cv, px, py, r, s * 0.9, pose="run", coat=R if i % 2 else B, legs=WH if i % 2 else K, hat="hair", dress=False, face=1 if i % 2 else -1)
    person(cv, x + 3 * s, y - 2 * s, r, s * 0.9, pose="run", coat=K, legs=K, hat="hair", dress=False); cv.circ(x - 8 * s, y + 3 * s, 1.5 * s, WH, K)
def picnic(cv, x, y, r):
    s = sc(y)
    cv.poly([(x - 12 * s, y - 5 * s), (x + 9 * s, y - 5 * s), (x + 13 * s, y + 3 * s), (x - 9 * s, y + 3 * s)], WH, K)
    for i in range(5):
        for j in range(3):
            if (i + j) % 2: cv.poly([(x - 12 * s + i * 4.2 * s + j * 1.3 * s, y - 5 * s + j * 2.7 * s), (x - 7.8 * s + i * 4.2 * s + j * 1.3 * s, y - 5 * s + j * 2.7 * s), (x - 6.5 * s + i * 4.2 * s + j * 1.3 * s, y - 2.3 * s + j * 2.7 * s), (x - 10.7 * s + i * 4.2 * s + j * 1.3 * s, y - 2.3 * s + j * 2.7 * s)], R)
    person(cv, x - 7 * s, y, r, s * 0.9, pose="sit", face=1); person(cv, x + 8 * s, y + 1 * s, r, s * 0.9, pose="sit", face=-1); child(cv, x + 1 * s, y - 3 * s, r, s, pose="wave")
    cv.rect(x - 1 * s, y - 2 * s, x + 3 * s, y + 1 * s, BROWN, K); cv.circ(x + 4.5 * s, y + 1 * s, 1 * s, R); cv.circ(x - 3 * s, y + 1.4 * s, 1 * s, ORANGE)
def playground(cv, x, y, r):
    s = sc(y)
    cv.line([(x - 16 * s, y), (x - 11 * s, y - 22 * s), (x + 7 * s, y - 22 * s), (x + 12 * s, y)], R, 1.0)
    for d, sw in ((-6, -3), (2, 4)):
        cv.line([(x + d * s, y - 22 * s), (x + (d + sw) * s, y - 7 * s)], K, 0.4); cv.line([(x + (d + 3) * s, y - 22 * s), (x + (d + 3 + sw) * s, y - 7 * s)], K, 0.4)
        child(cv, x + (d + 1.5 + sw) * s, y - 4 * s, r, s, pose="sit", face=1 if sw > 0 else -1)
    cv.line([(x + 20 * s, y), (x + 20 * s, y - 20 * s)], B, 1.0); cv.line([(x + 26 * s, y), (x + 26 * s, y - 20 * s)], B, 1.0); cv.poly([(x + 26 * s, y - 18 * s), (x + 44 * s, y - 1 * s), (x + 44 * s, y), (x + 26 * s, y - 15 * s)], Y, K)
    for i in range(5): cv.line([(x + 20 * s, y - 3 * s - i * 3.6 * s), (x + 26 * s, y - 3 * s - i * 3.6 * s)], B, 0.5)
    child(cv, x + 23 * s, y - 19 * s, r, s, pose="wave"); child(cv, x + 36 * s, y - 9 * s, r, s, pose="sit", face=1)
    cv.line([(x - 40 * s, y - 6 * s), (x - 22 * s, y - 1 * s)], G, 1.2); cv.poly([(x - 33 * s, y), (x - 31 * s, y - 4 * s), (x - 29 * s, y)], K); child(cv, x - 39 * s, y - 6 * s, r, s, pose="sit", face=1); child(cv, x - 23 * s, y - 1.5 * s, r, s, pose="sit", face=-1)
def maze(cv, x, y, r):
    w, h, n, m = 76, 46, 13, 8
    cv.rect(x - w / 2, y - h, x + w / 2, y, LG, K, 0.6)
    rr = random.Random(5)
    for i in range(n + 1):
        for j in range(m):
            if (i in (0, n) and not (i == 0 and j == m - 1) and not (i == n and j == 0)) or (0 < i < n and rr.random() < 0.55): cv.line([(x - w / 2 + i * w / n, y - h + j * h / m), (x - w / 2 + i * w / n, y - h + (j + 1) * h / m)], DG, 2.0)
    for j in range(m + 1):
        for i in range(n):
            if j in (0, m) or rr.random() < 0.45: cv.line([(x - w / 2 + i * w / n, y - h + j * h / m), (x - w / 2 + (i + 1) * w / n, y - h + j * h / m)], DG, 2.0)
    for _ in range(7): cv.circ(x - w / 2 + (rr.randint(0, n - 1) + 0.5) * w / n, y - h + (rr.randint(0, m - 1) + 0.5) * h / m, 1.7, rr.choice([R, B, Y, WH, ORANGE]), K, 0.4)
    cv.circ(x, y - h / 2, 2.6, WH, K); cv.circ(x, y - h / 2, 1.2, R)
def orchard(x0, y0):
    r = R0
    for j in range(2):
        for i in range(5):
            x, y = x0 + i * 20 + j * 9, y0 + j * 24
            add(y, tree, x, s=sc(y), fruit=[R, Y, ORANGE][(i + j) % 3], col=G)
            if (i + j) % 2 == 0:
                def lad(cv, x, y, r):
                    s = sc(y)
                    for d in (0, 3.4): cv.line([(x + 8 * s + d * s, y), (x + 3 * s + d * s, y - 22 * s)], BROWN, 0.6)
                    for k in range(6): cv.line([(x + 8 * s - k * 0.83 * s, y - k * 3.6 * s - 1), (x + 11.4 * s - k * 0.83 * s, y - k * 3.6 * s - 1)], BROWN, 0.5)
                    person(cv, x + 7 * s, y - 11 * s, r, s * 0.9, pose="reach", face=-1, prop="basket")
                add(y + 1, lad, x)
            else: P(x + 9, y + 2, pose="carry", prop="basket", pcol=R)

def factory(cv, x, y, r):
    s = sc(y); w = 52 * s
    for i, (d, hh) in enumerate(((-36, 96), (-20, 112), (30, 88))):
        cx = x + d * s; cv.poly([(cx - 4 * s, y - 30 * s), (cx - 2.6 * s, y - hh * s), (cx + 2.6 * s, y - hh * s), (cx + 4 * s, y - 30 * s)], R, K, 0.5)
        cv.rect(cx - 3 * s, y - hh * s, cx + 3 * s, y - (hh - 5) * s, K); cv.rect(cx - 3.2 * s, y - (hh - 12) * s, cx + 3.2 * s, y - (hh - 14) * s, WH)
        for k in range(16):
            cv.circ(cx + k * 6.5 * s + r.uniform(-2, 2) * s, y - (hh + 5 + k * 2.6 + r.uniform(0, 3)) * s, (3 + k * 0.9) * s, [mix(R, K, 0.55), mix(mix(B, R, 0.5), K, 0.4), GREY][i])
    cv.rect(x - w, y - 30 * s, x + w, y, R, K, 0.6)
    for i in range(6):
        x0 = x - w + i * 2 * w / 6; cv.poly([(x0, y - 30 * s), (x0, y - 44 * s), (x0 + 2 * w / 6, y - 30 * s)], K, K); cv.poly([(x0 + 1 * s, y - 31 * s), (x0 + 1 * s, y - 41 * s), (x0 + 5 * s, y - 31 * s)], Y)
    for f in range(2):
        for i in range(13):
            wx = x - w + 4 * s + i * (2 * w - 8 * s) / 12
            cv.rect(wx - 2.4 * s, y - (26 - f * 11) * s, wx + 2.4 * s, y - (18 - f * 11) * s, Y if (i * 7 + f * 3) % 5 else K, K, 0.3); cv.line([(wx, y - (26 - f * 11) * s), (wx, y - (18 - f * 11) * s)], K, 0.3)
    for i in range(1, 9): cv.line([(x - w, y - i * 3.4 * s), (x + w, y - i * 3.4 * s)], mix(R, K, 0.35), 0.25)
    cv.rect(x - 7 * s, y - 14 * s, x + 7 * s, y, K, K); cv.rect(x - 16 * s, y - 20 * s, x + 16 * s, y - 15 * s, Y, K); cv.text(x, y - 17.4 * s, "WERK II", 3.8 * s, K)
def windmill(cv, x, y, r):
    s = sc(y)
    cv.poly([(x - 11 * s, y), (x - 6.5 * s, y - 40 * s), (x + 6.5 * s, y - 40 * s), (x + 11 * s, y)], WH, K, 0.5); cv.poly([(x - 8 * s, y - 40 * s), (x, y - 50 * s), (x + 8 * s, y - 40 * s)], K)
    cv.rect(x - 2.6 * s, y - 9 * s, x + 2.6 * s, y, BROWN, K); cv.rect(x - 1.8 * s, y - 28 * s, x + 1.8 * s, y - 22 * s, B, K); cv.rect(x - 13 * s, y - 14 * s, x + 13 * s, y - 13 * s, K)
    hx, hy = x, y - 42 * s
    for i in range(4):
        a = 0.5 + i * TAU / 4; ex, ey = hx + 34 * s * math.cos(a), hy + 34 * s * math.sin(a); nx, ny = -math.sin(a) * 5 * s, math.cos(a) * 5 * s
        cv.poly([(hx + 7 * s * math.cos(a), hy + 7 * s * math.sin(a)), (ex, ey), (ex + nx, ey + ny), (hx + 7 * s * math.cos(a) + nx, hy + 7 * s * math.sin(a) + ny)], BUFF, K, 0.4)
        for k in range(1, 7): t = 0.2 + k * 0.115; cv.line([(hx + 34 * s * t * math.cos(a), hy + 34 * s * t * math.sin(a)), (hx + 34 * s * t * math.cos(a) + nx, hy + 34 * s * t * math.sin(a) + ny)], K, 0.3)
        cv.line([(hx, hy), (ex, ey)], K, 0.8)
    cv.circ(hx, hy, 1.8 * s, R, K)
    person(cv, x + 16 * s, y, r, s, pose="walk", coat=WH, prop="sack", hat="cap", pcol=WH); cv.ell(x - 15 * s, y - 3 * s, 3 * s, 4 * s, WH, K); cv.ell(x - 20 * s, y - 3 * s, 3 * s, 4 * s, WH, K)
def allotments(cv, x, y, r):
    for j in range(2):
        for i in range(4):
            x0, y0 = x + i * 28 + j * 5, y + j * 20; col = [BROWN, mix(R, K, 0.4), BROWN, mix(R, K, 0.5)][(i + j) % 4]
            cv.poly([(x0 + 3, y0), (x0 + 27, y0), (x0 + 24, y0 + 17), (x0, y0 + 17)], col, K, 0.4)
            for k in range(5):
                c = [G, LG, R, WH, ORANGE, Y, DG][(i * 3 + j * 2 + k) % 7]
                for q in range(9): cv.circ(x0 + 4.5 + q * 2.4 - k * 0.5, y0 + 2.4 + k * 3.2, 0.95, c)
            if (i + j) % 2 == 0: cv.rect(x0 + 19, y0 - 9, x0 + 27, y0 - 0.5, [G, B, R, Y][(i + j) % 4], K); cv.poly([(x0 + 18, y0 - 9), (x0 + 23, y0 - 13), (x0 + 28, y0 - 9)], K); cv.rect(x0 + 21.5, y0 - 6, x0 + 24.5, y0 - 0.5, BROWN)
    for i in range(6): person(cv, x + 12 + i * 19 + r.uniform(-4, 4), y + 12 + (i % 2) * 20 + r.uniform(-3, 3), r, sc(y + 10) * 0.9, pose=r.choice(["carry", "reach", "stand"]), prop=r.choice(["broom", "basket", "bag"]), hat="wide", pcol=Y)
    sx, sy = x + 62, y + 16; cv.line([(sx, sy), (sx, sy - 16)], BROWN, 0.8); cv.line([(sx - 7, sy - 11), (sx + 7, sy - 11)], BROWN, 0.8); cv.poly([(sx - 5, sy - 12), (sx + 5, sy - 12), (sx + 3.6, sy - 4), (sx - 3.6, sy - 4)], B, K); cv.circ(sx, sy - 15, 2.6, Y, K); cv.poly([(sx - 4, sy - 17), (sx, sy - 22), (sx + 4, sy - 17)], K)
    bird(cv, sx + 7, sy - 12.5, r, 0.8); goose(cv, x + 96, y + 33, r, sc(y + 30), face=-1); cv.circ(x + 91, y + 30, 1.6, LG, K)
def bonfire(cv, x, y, r):
    s = sc(y)
    cv.circ(x, y - 12 * s, 30 * s, mix(Y, R, 0.5)); cv.circ(x, y - 12 * s, 21 * s, mix(Y, R, 0.25)); cv.circ(x, y - 12 * s, 13 * s, Y)
    for i in range(7): a = math.pi * i / 6; cv.line([(x - 12 * s * math.cos(a), y), (x + 5 * s * math.cos(a), y - 15 * s)], BROWN, 1.3)
    for i in range(9):
        fx = x + r.uniform(-8, 8) * s; hh = r.uniform(14, 34) * s
        cv.poly([(fx - 4 * s, y - 3 * s), (fx + r.uniform(-3, 3) * s, y - 3 * s - hh), (fx + 4 * s, y - 3 * s)], [R, ORANGE, Y][i % 3])
    for _ in range(40): cv.circ(x + r.gauss(0, 9) * s, y - r.uniform(20, 70) * s, 0.6, r.choice([Y, R, ORANGE]))
    for i in range(12):
        a = TAU * i / 12; px, py = x + 34 * s * math.cos(a), y + 2 * s + 10 * s * math.sin(a)
        if math.sin(a) < 0.2: person(cv, px, py, r, s, pose=r.choice(["stand", "wave"]), face=1 if px < x else -1)
    for i in range(12):
        a = TAU * i / 12; px, py = x + 34 * s * math.cos(a), y + 2 * s + 10 * s * math.sin(a)
        if math.sin(a) >= 0.2: person(cv, px, py, r, s, pose="stand", coat=K, legs=K, skin=K, hat="hair")
def station(cv, x, y, r):
    s = sc(y) * 1.15
    cv.rect(x - 42 * s, y - 20 * s, x + 42 * s, y, Y, K, 0.5); cv.poly([(x - 45 * s, y - 20 * s), (x - 39 * s, y - 29 * s), (x + 39 * s, y - 29 * s), (x + 45 * s, y - 20 * s)], K, K)
    cv.rect(x - 9 * s, y - 40 * s, x + 9 * s, y - 20 * s, Y, K); cv.poly([(x - 11 * s, y - 40 * s), (x, y - 50 * s), (x + 11 * s, y - 40 * s)], K); clock(cv, x, y - 32 * s, 5.6 * s, 6, 0, lit=True)
    for i in range(10):
        if i in (4, 5): continue
        wx = x - 37 * s + i * 8.2 * s; cv.d.pieslice([(wx - 2.6 * s) * S, (y - 16 * s) * S, (wx + 2.6 * s) * S, (y - 9 * s) * S], 180, 360, fill=ORANGE, outline=K); cv.rect(wx - 2.6 * s, y - 12.5 * s, wx + 2.6 * s, y - 4 * s, ORANGE, K, 0.3)
    cv.rect(x - 5 * s, y - 11 * s, x + 5 * s, y, K); cv.rect(x - 18 * s, y - 19 * s, x + 18 * s, y - 14.5 * s, WH, K); cv.text(x, y - 16.7 * s, "BAHNHOF", 3.6 * s, K)
    cv.rect(x - 60 * s, y, x + 60 * s, y + 3 * s, GREY, K, 0.3)
    for i in range(16): person(cv, x - 56 * s + i * 7.4 * s + r.uniform(-2, 2), y + 2.5 * s, r, s * 0.8, pose=r.choice(["stand", "stand", "wave", "walk"]), prop=r.choice([None, "bag", "bag", "box"]))
def firerescue(cv, x, y, r):
    s = sc(y)
    tree(cv, x + 34 * s, y - 2, r, s * 1.9, col=mix(G, K, 0.2)); cat(cv, x + 38 * s, y - 50 * s, r, s, col=ORANGE, face=-1)
    car(cv, x, y, r, s, face=1, kind="fire")
    cv.line([(x - 12 * s, y - 11 * s), (x + 30 * s, y - 46 * s)], WH, 1.6); cv.line([(x - 12 * s, y - 13.5 * s), (x + 30 * s, y - 48.5 * s)], WH, 0.6)
    for k in range(12): t = k / 12; cv.line([(x - 12 * s + 42 * s * t, y - 11 * s - 35 * s * t), (x - 12 * s + 42 * s * t, y - 13.5 * s - 35 * s * t)], K, 0.4)
    person(cv, x + 20 * s, y - 36 * s, r, s * 0.9, pose="reach", face=1, coat=B, hat="helmet", legs=B); person(cv, x - 24 * s, y + 1, r, s, pose="stand", coat=B, hat="helmet", legs=B, prop="box", pcol=R)
    for i in range(7): person(cv, x + 22 * s + i * 7 * s, y + 3 * s + (i % 2) * 3, r, s, pose="reach" if i % 2 else "stand", face=1 if i < 3 else -1)
def tents(cv, x, y, r):
    s = sc(y)
    for d, c in ((-30, mix(Y, K, 0.25)), (26, ICE), (48, mix(Y, K, 0.25))):
        cv.poly([(x + d * s - 11 * s, y - 2 * s), (x + d * s, y - 17 * s), (x + d * s + 11 * s, y - 2 * s)], c, K); cv.poly([(x + d * s - 2.6 * s, y - 2 * s), (x + d * s, y - 11 * s), (x + d * s + 2.6 * s, y - 2 * s)], K)
        cv.line([(x + d * s, y - 17 * s), (x + d * s, y - 20 * s)], ICE, 0.5)
    cv.circ(x, y - 5 * s, 15 * s, mix(R, K, 0.5)); cv.circ(x, y - 5 * s, 9 * s, mix(Y, R, 0.5))
    for i in range(5): cv.poly([(x - 4 * s + i * 2 * s - 2 * s, y), (x - 4 * s + i * 2 * s + r.uniform(-1, 1) * s, y - r.uniform(7, 15) * s), (x - 4 * s + i * 2 * s + 2 * s, y)], [R, ORANGE, Y][i % 3])
    cv.line([(x - 6 * s, y), (x + 6 * s, y)], BROWN, 1.2)
    for i, d in enumerate((-17, -11, 11, 16, 0)): person(cv, x + d * s, y + (5 * s if d == 0 else 1), r, s * 0.9, pose="sit" if d else "stand", face=1 if d < 0 else -1, night=True, coat=[G, R, G, Y, K][i], hat="wide" if d else "hair", pcol=BROWN)
    for _ in range(14): cv.circ(x + r.gauss(0, 5) * s, y - r.uniform(14, 44) * s, 0.5, r.choice([Y, ORANGE]))
def dancehall(cv, x, y, r):
    s = sc(y)
    cv.rect(x - 34 * s, y - 30 * s, x + 34 * s, y, mix(R, K, 0.6), ICE, 0.5); cv.poly([(x - 37 * s, y - 30 * s), (x - 30 * s, y - 42 * s), (x + 30 * s, y - 42 * s), (x + 37 * s, y - 30 * s)], K, B, 0.6)
    for i in range(4):
        wx = x - 25.5 * s + i * 17 * s
        cv.d.pieslice([(wx - 6 * s) * S, (y - 26 * s) * S, (wx + 6 * s) * S, (y - 14 * s) * S], 180, 360, fill=Y); cv.rect(wx - 6 * s, y - 20 * s, wx + 6 * s, y - 4 * s, Y)
        if i == 2: cv.rect(wx - 6 * s, y - 20 * s, wx + 6 * s, y, Y); continue
        for d in (-2.6, 2.6):
            cv.circ(wx + d * s, y - 15 * s, 1.5 * s, K); cv.poly([(wx + d * s - 1.6 * s, y - 13.4 * s), (wx + d * s + 1.6 * s, y - 13.4 * s), (wx + d * s + (2.8 if d < 0 else 1.2) * s, y - 4 * s), (wx + d * s - (2.8 if d < 0 else 1.2) * s, y - 4 * s)], K)
        cv.line([(wx - 2.6 * s, y - 12 * s), (wx + 2.6 * s, y - 16.5 * s)], K, 0.8)
    for i in range(14): cv.circ(x - 32 * s + i * 4.9 * s, y - 31 * s + 2 * s * math.sin(i * 1.4), 1.1 * s, [R, Y, G, WH][i % 4])
    cv.rect(x - 14 * s, y - 40 * s, x + 14 * s, y - 34 * s, Y, K); cv.text(x, y - 37 * s, "TANZ", 4.6 * s, K)
    for i in range(6): cv.text(x + 20 * s + i * 5 * s, y - 46 * s - (i % 3) * 5 * s, "♪", 5 * s, Y)

# ------------------------------------------------------------------ the five that recur
def red_balloon(cv, x, y, s=1.0):
    pts = [(x + 1.4 * s * math.sin(i * 0.9), y + 5 * s + i * 2.2 * s) for i in range(9)]
    cv.line(pts, WH if nf(x) > 0.5 else K, 0.4)
    cv.ell(x, y, 4.2 * s, 5.2 * s, R, K, 0.5); cv.circ(x - 1.3 * s, y - 1.8 * s, 1.0 * s, WH); cv.poly([(x - 1 * s, y + 5 * s), (x + 1 * s, y + 5 * s), (x, y + 6.4 * s)], R, K, 0.3)
def sausage_dog(cv, x, y, r, face=1, nt=False, rest=False):
    s = sc(y)
    if rest:
        person(cv, x - 14 * s, y, r, s, pose="sit", face=1, coat=WH, legs=B, hat="chef", night=True, prop="lantern"); dog(cv, x + 6 * s, y, r, s, col=BROWN, face=-1, night=True)
        for i in range(3): cv.ell(x + (11 + i * 3) * s, y - 1 * s, 1.6 * s, 1 * s, R, ICE, 0.3)
        return
    dog(cv, x, y, r, s * 1.1, col=BROWN, face=face)
    for i in range(6): cv.ell(x - face * (4 + i * 3.4) * s, y - 4 * s + 1.6 * s * math.sin(i * 1.7), 1.9 * s, 1.1 * s, R, K, 0.3)
    person(cv, x - face * 34 * s, y, r, s * 1.05, pose="run", face=face, coat=WH, legs=B, hat="chef", dress=False)
    cv.rect(x - face * 34 * s - 2 * s, y - 11 * s, x - face * 34 * s + 2 * s, y - 5 * s, R)
def postie(cv, x, y, r, face=1):
    bike(cv, x, y, r, sc(y) * 1.1, face=face, frame=Y, night=night(x), coat=B, legs=B, hat="cap", pcol=Y, prop="bag", dress=False)
def ladder_man(cv, x, y, r, face=1):
    person(cv, x, y, r, sc(y) * 1.1, pose="walk", face=face, coat=G, legs=K, hat="top", prop="ladder", night=night(x), dress=False)
def the_goose(cv, x, y, r, face=1):
    s = sc(y) * 1.15; goose(cv, x, y, r, s, face=face, night=False); cv.rect(x + face * 2 * s, y - 6.4 * s, x + face * 4.6 * s, y - 5.2 * s, R)

# ------------------------------------------------------------------ composition
def compose():
    r = R0
    # reservations first, so streets and woods leave room
    for box in ((1920, 2000, 520, 600), (540, 665, 300, 400), (445, 510, 160, 240), (705, 790, 190, 240), (810, 960, 170, 296), (945, 1030, 240, 300),
                (1035, 1160, 236, 306), (846, 968, 396, 476), (1040, 1144, 480, 580), (820, 935, 486, 546), (1225, 1360, 150, 272), (1225, 1280, 400, 452),
                (1295, 1415, 400, 456), (1495, 1580, 400, 450), (1440, 1560, 160, 196), (1600, 1700, 395, 432), (1755, 1840, 420, 462), (190, 260, 380, 450)):
        reserve(*box)
    infrastructure(); streets(); woods(); n = crowd()
    # --- panel 1: harbour at dawn
    add(600, lighthouse, 1966)
    add(441, steamer, 88, s=1.0, name="MÖWE", L=40); add(447, crane, 224); add(444, cargo, 236); add(418, nets, 262)
    for i, x in enumerate((282, 312, 342)): add(434, stall, x, s=sc(434), cols=(B, WH), goods=[ICE, WH, B, GREY])
    for x, y in ((40, 205), (96, 160), (22, 330), (150, 345), (68, 392), (192, 372), (240, 356)): add(y, sailboat, x, s=sc(y) * 0.8, sail=r.choice([WH, R, ORANGE]))
    for x, y in ((120, 412), (30, 478), (60, 250), (176, 320)): add(y, rowboat, x, s=sc(y), n=r.choice([1, 2, 3]), rod=True)
    for x, y in ((158, 452), (166, 462), (150, 470), (140, 458), (176, 474)): add(y, swimmer, x)
    add(476, cart, 300, s=sc(476), load="milk", face=1); add(250, cart, 250, s=sc(250), load="barrels", face=-1)
    P(206, 452, pose="carry", prop="box", coat=B, hat="cap"); P(214, 458, pose="carry", prop="sack", coat=B, hat="cap"); P(330, 470, pose="carry", prop="tray", coat=WH, hat="chef")
    P(60, p2(60) + 2, pose="reach", prop=None, coat=K, hat="top", night=False)
    # --- panel 2: the square at noon
    add(394, townhall, 600); add(234, church, 480); wedding(470, 248); add(234, school, 748)
    for i in range(11): Kd(700 + i * 7, p1(700 + i * 7) + 4, pose="walk", face=1, coat=[R, Y, B, G][i % 4], prop="bag" if i % 3 else "flag")
    P(784, p1(784) + 4, pose="wave", face=-1, coat=K, dress=True, hat="hair", prop="umbrella", pcol=R)
    add(434, fountain, 566); add(450, statue, 708); add(428, bandstand, 492)
    for i, x in enumerate((640, 672, 704, 736, 768)): add(418, stall, x, s=sc(418))
    for i, x in enumerate((626, 658, 746, 778)): add(452, stall, x, s=sc(452))
    for i, x in enumerate((518, 540, 562, 584)): add(458 + (i % 2) * 4, cafe, x, pcol=[R, B, G, Y][i])
    add(456, juggler, 612); add(p2(770) + 3, car, 770, s=sc(470), kind="bus", col=Y, face=-1); add(p2(430) + 2, car, 432, s=sc(470), col=R, face=1)
    for _ in range(26): x, y = r.uniform(520, 700), r.uniform(402, 458); add(y, duck, x, s=sc(y) * 0.6, face=r.choice([-1, 1]))
    # --- panel 3: the park in the afternoon
    add(290, ferris, 886); add(298, carousel, 988); add(302, bigtop, 1098)
    for i in range(3): add(p1(1000 + i * 26) + 5, elephant, 1000 + i * 26, s=sc(250) * 0.8, face=-1)
    P(984, p1(984) + 6, pose="wave", face=-1, coat=R, legs=WH, hat="top", prop="flag"); P(1078, p1(1078) + 6, pose="run", coat=Y, legs=R, hat="bobble", prop="balloon"); P(1088, p1(1088) + 7, pose="wave", coat=G, legs=Y, hat="bobble", prop="horn")
    add(432, pitch, 906); add(434, picnic, 1010); add(448, picnic, 1052); add(428, picnic, 1092); add(446, playground, 1150); add(538, maze, 1092); orchard(832, 510)
    for x, y in ((972, 352), (1024, 384), (1004, 336), (1046, 362)): add(y, rowboat, x, s=sc(y) * 0.9, n=2, rod=(x == 1004))
    for _ in range(26):
        x = r.uniform(940, 1070); y = ry(x) + r.uniform(-0.8, 0.8) * rw(x)
        if water(x, y, -4): add(y, duck, x, s=sc(y) * 0.8, face=r.choice([-1, 1]))
    for i in range(9): add(292 + (i % 3) * 7, sheep, 1166 + i * 5 + (i % 3) * 4, s=sc(295))
    P(1216, 300, pose="stand", coat=BROWN, hat="wide", pcol=BROWN, prop="rod")
    for x, y in ((960, 420), (1120, 410), (1180, 425), (840, 470)): Kd(x, y, pose="run", prop="kite", pcol=r.choice([R, Y, WH]))
    # --- panel 4: evening, the railway quarter
    add(270, factory, 1292); add(450, windmill, 1252); add(410, allotments, 1300); add(438, bonfire, 1538); add(194, station, 1500)
    add(rail(1425) + 0.6, train, 1425, s=0.62, face=-1, cars=4)
    for i in range(22): P(1250 + i * 7 + r.uniform(-3, 3), 274 + r.uniform(0, 12), pose="walk", face=1, coat=r.choice([B, K, BROWN, B]), hat="cap", pcol=r.choice([B, K, BROWN]), prop=r.choice([None, "bag", "box"]), dress=False)
    for i in range(6): add(p2(1440 + i * 13) + 3 + (i % 2) * 4, cow, 1440 + i * 13, s=sc(470) * 0.9, face=1, col=[WH, BROWN, WH, K, WH, BROWN][i])
    Kd(1428, p2(1428) + 6, pose="walk", face=1, prop="flag", pcol=WH, coat=R)
    add(p2(1385) + 3, cart, 1385, s=sc(470), load="hay", face=-1); add(562, firerescue, 1318)
    add(p2(1575) - 11, house, 1575, s=sc(458), w=44, floors=3, wall=Y, roof=K, kind="step", shop=True, sign="KINO", glow=0.9)
    for i in range(9): P(1555 + i * 6, p2(1555) + 2 + (i % 2) * 3, pose="stand", face=-1)
    P(1500, p3(1500) - 6, pose="reach", coat=K, hat="top", face=1)
    for x, y in ((1300, 349), (1470, 322)): add(y, rowboat, x, s=sc(y) * 0.9, n=2)
    # --- panel 5: night
    add(428, tents, 1652); add(p2(1797) - 11, dancehall, 1797)
    for i in range(13): Kd(1690 + i * 11, p2(1690 + i * 11) + 3 + (i % 2) * 3, pose="walk", face=1, prop="lantern", night=True)
    for x, y in ((1625, 270), (1668, 284), (1712, 266)): add(y, deer, x, s=sc(y), face=r.choice([-1, 1]))
    for x, y in ((1640, 262), (1700, 250)): add(y, owl, x, s=sc(y))
    add(394, steamer, 1893, s=0.9, name="LUNA", L=30, night=True)
    for x, y in ((1960, 330), (1876, 352), (1936, 396), (1990, 260)): add(y, rowboat, x, s=sc(y), n=2, night=True, rod=True)
    for i in range(22): P(1835 + i * 6 + r.uniform(-2, 2), 512 + r.uniform(0, 26), pose=r.choice(["wave", "reach", "stand"]), night=True, face=1)
    P(1765, p1(1765) + 3, pose="stand", coat=B, hat="top", prop="lantern", night=True)
    add(rail(1838) + 0.6, train, 1838, s=0.62, face=1, cars=4, night=True)
    # rooftops along the bottom edge
    for x, k in ((500, dict(coat=K, legs=K, hat="top", prop="broom", pose="stand")), (140, dict(coat=K, legs=K, hat="top", prop="ladder", pose="walk")), (1010, dict(coat=B, hat="cap", prop="scope", pose="stand")),
                 (1688, dict(coat=K, legs=K, hat="cap", pcol=K, prop="sack", pose="run", face=1, night=True)), (1650, dict(coat=B, legs=B, hat="helmet", prop="lantern", pose="run", face=1, night=True)),
                 (1832, dict(coat=WH, legs=WH, hat="bobble", pcol=WH, pose="carry", face=1, night=True, dress=True)), (1880, dict(coat=G, hat="hair", prop="scope", pose="stand", face=1, night=True))):
        add(640, person, x, s=1.25, **{**k, "night": k.get("night", False)}); items[-1] = (640, items[-1][1], lambda cv, x, y, r, **kw: person(cv, x, 589, r, **kw), items[-1][3], (), items[-1][5])
    for i in range(3): add(641, lambda cv, x, y, r, i=i: cat(cv, x, 590, r, 1.2, face=-1, night=True, col=NAVY), 1750 + i * 9)
    # --- the five who recur
    for x, y, f in ((352, 456, 1), (530, 474, 1), (938, 474, -1), (1262, 478, 1)): add(y, sausage_dog, x, face=f)
    add(476, sausage_dog, 1690, rest=True)
    for x, y, f in ((262, 478, 1), (712, 248, -1), (1152, 480, 1), (1462, 250, -1), (1870, 560, 1)): add(y, postie, x, face=f)
    for x, y, f in ((388, 560, 1), (452, 476, 1), (1016, 560, -1), (1478, 562, 1), (1934, 560, -1)): add(y, ladder_man, x, face=f)
    for x, y, f in ((230, 458, 1), (990, 372, 1), (1742, p2(1742) + 14, 1)): add(y, the_goose, x, face=f)
    Kd(300, 404, pose="reach", coat=Y, hat="hair")
    return n

def overlay(cv):
    r = random.Random(99)
    for _ in range(34): x, y = r.gauss(190, 90), r.uniform(60, 420); wrap(gull, cv, x, y, r, r.uniform(0.5, 1.0))
    for _ in range(40): x, y = r.uniform(430, 1180), r.uniform(12, 96); bird(cv, x, y, r, r.uniform(0.5, 0.9))
    for _ in range(30): x, y = r.gauss(600, 60), r.uniform(330, 400); bird(cv, x, y, r, 0.7, GREY)
    for i in range(11): bird(cv, 1380 + abs(i - 5) * 7, 44 + (i - 5) * 4, r, 0.9)                       # geese going home
    for _ in range(30): x, y = r.gauss(1330, 70), r.uniform(110, 190); bird(cv, x, y, r, 0.6)
    for _ in range(16): x, y = r.gauss(1640, 50), r.uniform(20, 90); bird(cv, x, y, r, 0.6, ICE)       # bats
    balloon(cv, 716, 52, r, 0.85); balloon(cv, 1052, 44, r, 0.6); balloon(cv, 1262, 36, r, 0.5, cols=[R, Y, K]); balloon(cv, 356, 50, r, 0.6)
    px, py = 500, 70                                                                                     # banner plane
    cv.ell(px, py, 9, 2.6, R, K); cv.poly([(px - 3, py - 1), (px + 3, py - 8), (px + 5, py - 1)], R, K); cv.poly([(px - 9, py), (px - 12, py - 5), (px - 7, py - 1)], R, K); cv.circ(px + 9, py, 3.2, None, K, 0.4)
    cv.line([(px - 11, py), (px - 20, py)], K, 0.4); cv.rect(px - 76, py - 5, px - 20, py + 5, WH, K, 0.5); cv.text(px - 48, py, "GUTEN TAG", 6.2, R)
    for x, y, rad, c in ((1862, 36, 24, R), (1915, 62, 20, Y), (1950, 28, 22, G), (1986, 66, 17, WH), (1890, 80, 13, ICE), (1838, 70, 14, Y), (1975, 88, 10, R)):
        firework(cv, x, y, r, rad, c, WH if c != WH else Y)
        for _ in range(26):
            wx, wy = x + r.gauss(0, 9), r.uniform(105, 500)
            if water(wx, wy, -2): cv.line([(wx - 2, wy), (wx + 2, wy)], c, 0.5)
    beams(cv)
    for x, y, s in ((304, 384, 0.9), (628, 268, 1.0), (880, 132, 1.0), (1392, 56, 1.0), (1826, 36, 1.0)): red_balloon(cv, x, y, s)

_cache = {}
def build():
    if "im" not in _cache:
        cv = C(base_image()); sky(cv); skyline(cv); water_marks(cv); ground_marks(cv)
        _cache["n"] = compose(); flush(cv); overlay(cv); _cache["im"] = cv.im
    return _cache["im"]
def panel(n):
    im = build().crop(((n - 1) * 400 * S, 0, n * 400 * S, PH * S))
    im.save(os.environ.get("OUT_RAW", f"panel{n}.png"))

if __name__ == "__main__":
    out = os.environ.get("PANO_OUT", "pano_preview.png")
    im = build(); print("figures in the crowd:", _cache["n"], "queued items:", len(items))
    im.resize((PW, PH), Image.LANCZOS).save(out)
