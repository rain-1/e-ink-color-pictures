"""Midday: looking straight down into a grand piano with the lid off — plate, strings, dampers, pins."""
import math, random
from common import *
random.seed(88)
OR = mix(R, Y, 0.5); BR = mix(R, K, 0.6); BUFF = mix(Y, WH, 0.55); COP = mix(R, Y, 0.38); STEEL = mix(K, B, 0.25)
DB = mix(B, K, 0.5)
c = C(DB)
# workshop floor: herringbone parquet
for col_i, x0 in enumerate(range(-10, 410, 17)):
    for y in range(-20, 620, 6):
        d = 17 if col_i % 2 else -17
        c.line([(x0, y), (x0 + 17, y + d)], B, 0.5)
    c.line([(x0, 0), (x0, 600)], K, 0.5)

def shape(d, bottom=600):
    return ([(6 + d, bottom), (6 + d, 40)] + bez((6 + d, 40), (6 + d, 8 + d), (60, 8 + d), (110, 8 + d))
            + bez((110, 8 + d), (240 - d, 8 + d), (230 - d, 150 + d * 0.3), (300 - d * 0.8, 230 + d * 0.6))
            + bez((300 - d * 0.8, 230 + d * 0.6), (350 - d * 0.5, 290 + d * 0.8), (394 - d, 300 + d), (394 - d, 380)) + [(394 - d, bottom)])
c.poly([(x + 9, y + 9) for x, y in shape(0)], K)                       # shadow on the floor
c.poly(shape(0), K); c.line(shape(2.5)[1:60], WH, 0.5)                 # lacquered case, one long highlight
c.poly(shape(8), BR); c.poly(shape(11), Y, K, 0.6)                     # inner rim, cast plate
# the soundboard seen through the plate: spruce grain, two bridges
sb = C(BUFF)
for i in range(-60, 140):
    x = i * 5.2 + random.uniform(-1, 1)
    sb.line([(x, 0), (x + 250, 600)], OR if i % 3 else mix(OR, BR, 0.4), 0.45 if i % 3 else 0.7)
LONG = bez((378, 452), (330, 440), (200, 330), (70, 190), 80)
BASS = bez((112, 70), (140, 80), (170, 100), (196, 135), 40)
for br in (LONG, BASS):
    sb.line(br, K, 7.5); sb.line(br, BR, 6); sb.line([(x - 1.2, y - 1.2) for x, y in br], mix(BR, OR, 0.5), 1.4)
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).polygon([(x * S, y * S) for x, y in shape(38, 470)], fill=255)
c.im.paste(sb.im, mask=mask); c.line(shape(38, 470) + [shape(38, 470)[0]], K, 1.1)
c.line([(x + 1.3, y + 1.3) for x, y in shape(38, 470)[1:70]], BR, 1.2)   # the plate casts a shadow
# holes and bolts along the plate's curved flank
band = shape(24)[14:68]
for i, (x, y) in enumerate(band):
    if i % 5 == 2:
        c.circ(x, y, 7, K); c.circ(x + 0.8, y + 0.8, 5.6, BUFF); c.arc(x, y, 6.2, 3.3, 5.6, BR, 1.3, n=12)
    elif i % 5 == 0:
        c.circ(x, y, 2.2, K); c.circ(x - 0.5, y - 0.5, 1.0, WH)
for i, (x, y) in enumerate(shape(15)[1:70]):
    if i % 3 == 0: c.circ(x, y, 1.0, BR)
# action gap, hammers, pin block
c.rect(44, 470, 356, 487, K)
c.rect(17, 487, 383, 546, Y, K, 0.6); c.rect(17, 484.5, 383, 488, R, K, 0.4)
courses = []                                                            # (pin x, slope, kind)
courses += [(22 + i * 4.3, 0, "bass") for i in range(20)]
courses += [(122 + i * 4.6, -0.12, "tenor") for i in range(17)]
courses += [(214 + i * 4.6, 0, "treble") for i in range(16)]
courses += [(299 + i * 4.65, 0, "treble") for i in range(18)]
def end(xp, sl, curve):
    return min(curve, key=lambda p: abs(p[0] - (xp + sl * (488 - p[1]))))
plan = []
for i, (xp, sl, kind) in enumerate(courses):
    if kind == "bass":
        bx, by = BASS[int(i / 19 * 40)]; ux, uy = bx - xp, by - 488; L = math.hypot(ux, uy)
        hx, hy = bx + ux / L * 16, by + uy / L * 16
    else:
        bx, by = end(xp, sl, LONG); hx, hy = bx + sl * 20, by - 20 - (i % 2) * 5
    plan.append((xp, kind, bx, by, hx, hy, 500 + 9 * (i % 3)))
for xp, kind, bx, by, hx, hy, py in plan:                                # hammers under the strings
    if 44 < xp < 356: c.ell(xp, 479, 1.7, 5, 0, WH, None); c.circ(xp, 481, 1.0, R)
def strings(kinds):
    for xp, kind, bx, by, hx, hy, py in plan:
        if kind not in kinds: continue
        if kind == "bass":
            c.line([(xp, py), (xp, 488), (bx, by), (hx, hy)], K, 2.3)
            c.line([(xp, 488), (bx, by)], COP, 1.4)
            c.line([(xp - 0.4, 480), (xp - 0.4 + (bx - xp) * 0.93, 480 + (by - 480) * 0.93)], Y, 0.4)
        else:
            for o in (-0.85, 0.85):
                c.line([(xp + o, py), (xp + o, 488), (bx + o, by), (hx + o * 0.4, hy)], STEEL, 0.5)
        c.circ(bx, by, 0.9, WH); c.circ(hx, hy, 1.5, K); c.circ(hx - 0.3, hy - 0.3, 0.6, Y)
strings(("tenor", "treble"))
# a tuner's red felt strip woven through the tenor strings
fs = [(118 + i * 2.3 - 0.12 * 60, 404 + 2.6 * math.sin(i * 1.37) - i * 0.25) for i in range(36)]
c.line(fs, K, 4.2); c.line(fs, R, 3)
strings(("bass",))
# dampers
for xp, kind, bx, by, hx, hy, py in plan:
    if xp > 296: continue
    if kind == "bass": t = 34 / (488 - by); x, y, w, h = xp + (bx - xp) * t, 454, 1.9, 9
    else: x, y, w, h = xp - (0.12 * 34 if kind == "tenor" else 0), 454, 1.7, 7.5
    c.rect(x - w, y - h, x + w, y + h, K); c.rect(x - w, y + h - 2.2, x + w, y + h, R)
    c.line([(x - w + 0.7, y - h + 1), (x - w + 0.7, y + h - 3)], WH, 0.45)
# struts over everything
def strut(p, q, w=9):
    c.line([p, q], K, w + 1.6); c.line([p, q], Y, w)
    c.line([(p[0] - w * 0.28, p[1]), (q[0] - w * 0.28, q[1])], WH, 0.9)
    c.line([(p[0] + w * 0.3, p[1]), (q[0] + w * 0.3, q[1])], OR, 1.2)
    for t in (0.0, 1.0): c.circ(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, w * 0.75, Y, K, 0.6)
    for t in (0.0, 1.0): c.circ(p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, 2.2, K)
strut((112, 492), (226, 126)); strut((206, 492), (206, 150)); strut((291, 492), (291, 276))
# agraffes and tuning pins
for xp, kind, bx, by, hx, hy, py in plan:
    c.rect(xp - 1.5, 488.5, xp + 1.5, 492, OR, K, 0.35)
    c.circ(xp, py, 1.9, K); c.circ(xp - 0.5, py - 0.5, 0.75, WH)
c.text(200, 535, "B O N N   ·   1 7 7 0", 9.5, K, font="DejaVuSerif-Bold.ttf")
quaver(c, 54, 539, 13, R); quaver(c, 337, 539, 13, R)
# the tuner's tools: lever on a pin, fork on the plate
tx, ty = plan[62][0], plan[62][6]
c.line([(tx, ty), (tx + 30, ty + 30)], K, 3.4); c.line([(tx, ty), (tx + 30, ty + 30)], WH, 1.6)
c.line([(tx + 26, ty + 26), (tx + 52, ty + 52)], K, 7.5); c.line([(tx + 27, ty + 27), (tx + 51, ty + 51)], BR, 5.5)
c.line([(tx + 27, ty + 25.5), (tx + 50, ty + 48.5)], OR, 1.2); c.circ(tx, ty, 3.6, K); c.circ(tx, ty, 1.6, WH)
for o in (-2.2, 2.2): c.line([(96, 531 + o), (128, 531 + o)], K, 2.4)
c.line([(128, 531), (146, 531)], K, 2.6); c.arc(128, 531, 2.2, -1.57, 1.57, K, 2.4, n=8)
for o in (-2.2, 2.2): c.line([(97, 531 + o), (128, 531 + o)], WH, 1.0)
c.line([(129, 531), (145, 531)], WH, 1.1)
# fallboard and keys
c.rect(6, 546, 394, 600, K); c.line([(20, 554), (380, 554)], Y, 0.8); c.line([(20, 557), (380, 557)], OR, 0.5)
kw = 372 / 52
for i in range(52):
    c.rect(14 + i * kw, 563, 14 + (i + 1) * kw - 0.9, 600, WH)
    if "ABCDEFG"[i % 7] in "ACDFG" and i < 51:
        x = 14 + (i + 1) * kw - 0.45; c.rect(x - 2.3, 563, x + 2.3, 588, K); c.line([(x - 1.2, 565), (x - 1.2, 585)], STEEL, 0.5)
c.rect(14, 560, 386, 563.5, R)
c.save()
