"""Evening: the tent at the Pole, against a low sun wearing its halo and sun dogs."""
import math, random
from common import *
random.seed(14)
DR = mix(R, K, 0.45); OR = mix(Y, R, 0.5); PINK = mix(R, WH, 0.72); SH = mix(B, K, 0.25); LSH = mix(B, WH, 0.35); BUFF = mix(Y, WH, 0.5)
HZ, SX, SY, HR = 418, 200, 306, 152
c = C(vgrad([(0, mix(R, K, 0.62)), (0.14, DR), (0.3, R), (0.52, R), (0.62, mix(R, Y, 0.55)), (0.695, Y), (0.7, PINK), (1, WH)]))
# cloud bars
for _ in range(90):
    y = random.uniform(4, HZ - 12); x = random.uniform(-60, 400); L = random.uniform(40, 220)
    col = random.choice([DR, DR, mix(R, K, 0.25), OR]) if y < 330 else random.choice([R, OR, R])
    w = random.choice([0.8, 1.2, 2.0, 3.0])
    c.line([(x + L * t, y + 1.5 * math.sin(t * 9 + x)) for t in [i / 14 for i in range(15)]], col, w)
# diamond dust
for _ in range(700):
    x, y = random.uniform(0, 400), random.uniform(0, HZ); c.circ(x, y, random.choice([0.3, 0.4, 0.6]), random.choice([Y, Y, WH, OR]))
# halo: 22-degree ring, parhelic circle, pillar, upper tangent arc, two sun dogs
for i in range(720):
    a = 2 * math.pi * i / 720
    for dr, col, w in ((-2.5, OR, 0.6), (0, Y, 1.1), (2.5, WH, 0.7), (5.5, mix(Y, R, 0.25), 0.4)):
        if random.random() < 0.8:
            r = HR + dr + random.uniform(-0.8, 0.8); x, y = SX + r * math.cos(a), SY + r * math.sin(a)
            if y < HZ - 2: c.circ(x, y, w * 0.6, col)
for x in range(0, 400, 3): c.line([(x, SY + random.uniform(-0.6, 0.6)), (x + 1.6, SY)], Y if abs(x - SX) > 60 else WH, 0.7)
for i in range(160):
    t = (i - 80) / 80; x = SX + 96 * t; y = SY - HR - 2 - 26 * t * t * (1 + 0.6 * t * t) * -1 * -1
    c.circ(x, SY - HR - 1 - 30 * abs(t) ** 1.7, 1.1 * (1 - abs(t)) + 0.4, WH if abs(t) < 0.35 else Y)
for yy in range(120, HZ, 2):
    w = 5 + 9 * math.exp(-((yy - SY) / 70) ** 2); c.line([(SX - w / 2, yy), (SX + w / 2, yy)], mix(Y, R, 0.3) if abs(yy - SY) > 110 else Y, 0.8)
for s in (-1, 1):
    dx = SX + s * (HR + 4)
    for i in range(34):
        t = i / 33; c.circ(dx + s * 46 * t, SY, 6.5 * (1 - t) ** 1.4 + 0.4, mix(WH, Y, min(1, t * 2.2)))
    c.circ(dx - s * 6, SY, 4.2, OR); c.circ(dx, SY, 5.5, WH)
for r, col in ((58, mix(R, Y, 0.75)), (48, Y), (38, mix(Y, WH, 0.5)), (27, WH)): c.circ(SX, SY, r, col)
for i in range(48):
    a = 2 * math.pi * i / 48; L = 74 if i % 2 else 92
    c.line([(SX + 50 * math.cos(a), SY + 50 * math.sin(a)), (SX + L * math.cos(a), SY + L * math.sin(a))], Y, 0.6)
# snow: bands of wind crust, lit along the sun path
c.line([(0, HZ), (400, HZ)], DR, 1.2)
y = HZ + 3
while y < 604:
    f = (y - HZ) / (600 - HZ); x = random.uniform(-30, 0)
    while x < 400:
        L = (10 + 70 * f) * random.uniform(0.6, 1.4); hgt = 1.2 + 7.5 * f
        lit = abs(x + L / 2 - SX) < 30 + 90 * f
        pts = [(x + L * i / 10, y - hgt * math.sin(math.pi * (i / 10) ** 0.6)) for i in range(11)]
        c.poly(pts + [(x + L * i / 10, y + hgt * 0.7 * math.sin(math.pi * (i / 10) ** 1.5)) for i in range(10, -1, -1)], LSH if not lit else mix(R, WH, 0.45))
        c.poly(pts + [(x + L * i / 10, y - hgt * 0.15) for i in range(10, -1, -1)], Y if lit else WH)
        c.line(pts, R if lit else B, 0.5 + 0.5 * f)
        x += L * random.uniform(1.0, 1.7)
    y += 3 + 15 * f
TEX = Image.new("RGB", (W, H), SH); _td = ImageDraw.Draw(TEX)          # shadow texture: the crust still shows inside the shade
_y = HZ
while _y < 610:
    _f = (_y - HZ) / 182; _x = random.uniform(-40, 0)
    while _x < 400:
        _L = (12 + 60 * _f) * random.uniform(0.6, 1.3)
        _td.line([((_x + _L * i / 6) * S, (_y - (1 + 4 * _f) * math.sin(math.pi * i / 6)) * S) for i in range(7)], fill=LSH if random.random() < 0.7 else B, width=round((0.6 + 0.9 * _f) * S))
        _x += _L * random.uniform(1.1, 1.6)
    _y += 3 + 9 * _f
def shadow(x, y, wd, L):            # long shadows thrown toward us, fanning from the sun's foot
    dx, dy = x - SX, y - (HZ - 40); n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon([(px * S, py * S) for px, py in [(x - wd, y), (x + wd, y), (x + wd * 2.2 + dx * L, y + dy * L), (x - wd * 2.2 + dx * L, y + dy * L)]], fill=255)
    c.im.paste(TEX, (0, 0), m)
# ski tracks converging on the tent
for off in (-60, -52, 96, 104, 290, 298):
    c.line([(SX + 4 + (off - 100) * 0.04 * t * 0 + (off * 2.0 - 190) * t ** 1.6, 472 + 130 * t) for t in [i / 20 for i in range(21)]], B, 0.8)
TB = 470                                                   # tent base line
shadow(SX, TB, 44, 118)
# the men, bare-headed, in a row; one at the instrument
def fig(x, y, h, arm=0, d=1):
    s = h / 60; shadow(x, y, 4 * s, h * 1.5)
    c.line([(x - 3 * s, y - 26 * s), (x - 4 * s, y)], K, 5 * s); c.line([(x + 3 * s, y - 26 * s), (x + 4 * s, y)], K, 5 * s)
    c.poly([(x - 8 * s, y - 50 * s), (x + 8 * s, y - 50 * s), (x + 9.5 * s, y - 22 * s), (x - 9.5 * s, y - 22 * s)], K)
    c.circ(x, y - 55.5 * s, 5.4 * s, K)
    c.poly([(x - 7 * s, y - 50 * s), (x - 5 * s, y - 57 * s), (x + 5 * s, y - 57 * s), (x + 7 * s, y - 50 * s)], K)   # thrown-back hood
    if arm == 0: c.line([(x + d * 8 * s, y - 47 * s), (x + d * 11 * s, y - 34 * s), (x + d * 3 * s, y - 30 * s)], K, 4 * s); c.ell(x + d * 2 * s, y - 29 * s, 5 * s, 3 * s, 0, DR, K, 0.4)
    else: c.line([(x + d * 8 * s, y - 47 * s), (x + d * 16 * s, y - 40 * s), (x + d * 22 * s, y - 46 * s)], K, 4 * s)
    c.line([(x - d * 8 * s, y - 47 * s), (x - d * 10.5 * s, y - 26 * s)], K, 4 * s)
    c.line([(x + d * 8.4 * s, y - 50 * s), (x + d * 9.8 * s, y - 23 * s)], Y, 0.8); c.line([(x + d * 4 * s, y - 59.5 * s), (x + d * 5.8 * s, y - 53 * s)], Y, 0.8)   # rim light
for i, x in enumerate((38, 68, 100, 131)): fig(x, 492 + (i % 2) * 5, 64 + 3 * math.sin(i * 2), 0, 1)
# the tent with its flag and pennant, in front of the sun
c.poly([(SX - 46, TB), (SX - 20, TB - 96), (SX - 3, TB - 128), (SX + 3, TB - 128), (SX + 20, TB - 96), (SX + 46, TB)], K)
for u in (-0.72, -0.36, 0, 0.36, 0.72): c.line([(SX + u * 3, TB - 126), (SX + u * 26, TB - 96), (SX + u * 60, TB - 2)], DR, 0.6)
c.line([(SX - 20, TB - 96), (SX + 20, TB - 96)], DR, 0.6)
c.poly([(SX - 8, TB), (SX - 1, TB - 44), (SX + 9, TB)], DR, mix(R, K, 0.2), 0.5); c.line([(SX - 1, TB - 44), (SX + 2, TB)], K, 0.6)
for s in (-1, 1):
    c.line([(SX + s * 20, TB - 96), (SX + s * 78, TB + 6)], K, 0.6); c.line([(SX + s * 78, TB + 8), (SX + s * 80, TB - 3)], K, 1.4)
    c.line([(SX + s * 3, TB - 128), (SX + s * 96, TB + 12)], K, 0.45)
c.line([(SX, TB - 126), (SX, TB - 222)], K, 1.6)
fx, fy = SX + 1, TB - 220                                    # the flag: red, blue cross edged white
wave = lambda u: 2.2 * math.sin(u * 0.16)
def band(u0, u1, v0, v1, col):
    us = [u0 + (u1 - u0) * i / 12 for i in range(13)]
    c.poly([(fx + u, fy + v0 + wave(u)) for u in us] + [(fx + u, fy + v1 + wave(u)) for u in us[::-1]], col)
band(0, 50, 0, 36, R); band(13, 23, 0, 36, WH); band(0, 50, 13.5, 22.5, WH); band(15.5, 20.5, 0, 36, B); band(0, 50, 16, 20, B)
c.line([(fx + u, fy + wave(u)) for u in range(0, 51, 5)] + [(fx + u, fy + 36 + wave(u)) for u in range(50, -1, -5)] + [(fx, fy)], K, 0.6)
c.poly([(fx, fy + 42), (fx + 38, fy + 46), (fx + 30, fy + 50), (fx + 40, fy + 55), (fx, fy + 54)], K, K, 0.4); c.line([(fx + 5, fy + 48), (fx + 26, fy + 50)], Y, 0.8)
# sledges, planted skis, instrument on its tripod, sleeping dogs
for sx, sy, sc, d in ((300, 500, 0.85, 1), (336, 474, 0.6, -1)):
    shadow(sx, sy, 34 * sc, 60 * sc); c.sledge(sx, sy, sc, d)
c.flag(318, 480, 34, R, K, d=1, wave=0.3)
for x, y, h, lean in ((246, 482, 64, 0.08), (254, 484, 66, -0.06), (370, 492, 58, 0.1), (377, 493, 60, 0.02), (160, 480, 50, -0.05)):
    shadow(x, y, 1.2, h); c.line([(x, y), (x + lean * h, y - h), (x + lean * h + 1.5, y - h - 4)], K, 2.0); c.line([(x + 1, y), (x + lean * h + 1, y - h)], Y, 0.5)
tx, ty = 268, 540
shadow(tx, ty, 9, 60)
for dx in (-13, 0, 12): c.line([(tx, ty - 38), (tx + dx, ty)], K, 1.5)
c.poly([(tx - 7, ty - 46), (tx + 7, ty - 46), (tx + 7, ty - 38), (tx - 7, ty - 38)], K); c.line([(tx - 12, ty - 50), (tx + 9, ty - 40)], K, 2.6); c.circ(tx, ty - 42, 2.2, Y)
fig(294, 548, 70, 1, -1)
for i in range(13):
    x = [22, 60, 112, 150, 178, 226, 342, 384, 96, 30, 210, 352, 140][i]; y = [528, 548, 536, 560, 524, 574, 538, 560, 580, 584, 520, 586, 592][i]
    sc = 0.75 + (y - 510) / 110
    c.ell(x + 5, y + 3, 14 * sc, 3 * sc, 0.1, SH)
    c.dog(x, y, sc, 1 if i % 3 else -1, 0, K if i % 4 else mix(K, WH, 0.35), K, lying=i % 5 != 0)
    c.line([(x - 6 * sc, y - 8.6 * sc), (x + 5 * sc, y - 8.8 * sc)], Y, 0.6)
c.save()
