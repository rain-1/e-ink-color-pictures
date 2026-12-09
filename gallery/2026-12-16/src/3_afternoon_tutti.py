"""Afternoon: a full orchestra and chorus seen from the lighting rig — every desk, every instrument."""
import math, random
from common import *
random.seed(125)
OR = mix(R, Y, 0.5); BR = mix(R, K, 0.62); WOOD = mix(Y, R, 0.38); GREY = mix(K, WH, 0.6); DR = mix(R, K, 0.2)
CREAM = mix(WH, Y, 0.12)
HAIR = [BR, BR, K, K, OR, Y, GREY, WH, mix(B, K, 0.6)]
CX, CY = 200, 575
c = C(R)
# risers, far to near, each with a lit edge and a shadow
for r, col in ((640, DR), (440, R), (378, DR), (330, R), (250, R)):
    c.circ(CX, CY, r, col)
    if r < 640:
        c.arc(CX, CY, r - 2.2, math.pi, 2 * math.pi, K, 3.4, n=120)
        c.arc(CX, CY, r, math.pi, 2 * math.pi, K, 0.8, n=120); c.arc(CX, CY, r + 1.4, math.pi, 2 * math.pi, OR, 1.2, n=120)
for r in range(468, 620, 22): c.arc(CX, CY, r, math.pi, 2 * math.pi, K, 0.7, n=120)   # chorus steps
for y in range(4, 600, 8):                                                # floorboards
    c.line([(0, y), (400, y)], mix(R, K, 0.38), 0.4)
    for x in range((y * 7) % 46, 400, 46): c.line([(x, y), (x, y + 8)], mix(R, K, 0.38), 0.4)

def frame(r, th):
    x, y = CX + r * math.cos(th), CY + r * math.sin(th)
    fx, fy = -math.cos(th), -math.sin(th)
    P = lambda u, v: (x + u * fx - v * fy, y + u * fy + v * fx)
    return x, y, P, math.atan2(fx, -fy)
def tube(p, q, col, w, edge=K):
    c.line([p, q], edge, w + 1.1); c.line([p, q], col, w)
def stand(P, u=15, w=5, d=3.2):
    c.line([P(u - 4, 0), P(u, 0)], K, 0.7)
    c.poly([P(u - d, -w), P(u + d, -w), P(u + d, w), P(u - d, w)], WH, K, 0.5)
    c.line([P(u - d, 0), P(u + d, 0)], K, 0.4)
    for s in (-1, 1): c.line([P(u - 1, s * 1.2), P(u - 1, s * (w - 1))], GREY, 0.4); c.line([P(u + 1, s * 1.2), P(u + 1, s * (w - 1))], GREY, 0.4)
def player(r, th, kind, body=K, music=True):
    x, y, P, ang = frame(r, th)
    if x < -14 or x > 414 or y < -14 or y > 598: return
    if music: stand(P)
    c.ell(x, y, 6.8, 3.7, ang, body, K, 0.5)
    hair = random.choice(HAIR)
    if kind in ("violin", "viola"):
        big = kind == "viola"; bc = WOOD if not big else mix(WOOD, BR, 0.45)
        bx, by = P(6.5, -5.5); c.ell(bx, by, 5.4 + big, 2.7 + 0.3 * big, ang + 2.36 - math.pi / 2, bc, K, 0.5)
        c.line([P(9, -8), P(14, -13)], K, 1.2); c.line([P(4.5, -3.5), P(9, -8)], K, 0.5)
        c.line([P(0, 6), P(5, 2)], body, 2.2); c.line([P(3, 4), P(13, -9)], WH, 0.55)
    elif kind == "cello":
        bx, by = P(9, 0); c.ell(bx, by, 4.6, 7.2, ang, mix(WOOD, BR, 0.3), K, 0.5); c.ell(*P(12.5, 0), 5.2, 3.4, ang, mix(WOOD, BR, 0.3), None)
        c.line([P(1, -2), P(13, 0)], K, 1.0); c.line([P(8, -9), P(10, 9)], WH, 0.6); c.line([P(0, 6), P(8, 7)], body, 2.2)
        for s in (-1.6, 1.6): c.line([P(9, s), P(11, s)], K, 0.5)
    elif kind == "bass":
        bx, by = P(11, -1); c.ell(bx, by, 7, 10.5, ang, BR, K, 0.6); c.ell(*P(15, -1), 7.8, 5, ang, BR, None); c.ell(*P(14, -1), 3, 2, ang, mix(BR, OR, 0.5), None)
        c.line([P(1, -3), P(17, -1)], K, 1.5); c.line([P(9, -12), P(12, 11)], WH, 0.7); c.line([P(0, 6), P(10, 9)], body, 2.2)
    elif kind == "flute": tube(P(3, -3), P(4, 13), WH, 1.2); c.line([P(0, 6), P(4, 8)], body, 2)
    elif kind in ("oboe", "clarinet"):
        tube(P(3, 0), P(14, 0), K, 1.6, WH if kind == "clarinet" else OR); c.circ(*P(14, 0), 1.6 if kind == "clarinet" else 1.1, K, WH, 0.4)
        for u in (6, 8.5, 11): c.circ(*P(u, 0), 0.55, WH)
    elif kind == "bassoon": tube(P(-5, 7), P(15, -4), BR, 2.2); tube(P(-5, 7), P(4, 2), R, 1.2); c.circ(*P(15, -4), 1.5, WH, K, 0.4)
    elif kind == "horn":
        c.circ(*P(3, 6), 5.6, Y, K, 0.6); c.circ(*P(3, 6), 3.2, R, K, 0.5); c.circ(*P(-1, 9), 3.4, Y, K, 0.6); c.circ(*P(-1, 9), 1.8, BR)
    elif kind == "trumpet": tube(P(3, 0), P(16, 0), Y, 1.8); c.circ(*P(17, 0), 2.7, Y, K, 0.6); c.circ(*P(17, 0), 1.1, BR); tube(P(6, 1.8), P(11, 1.8), Y, 0.9)
    elif kind == "trombone":
        for v in (-3.6, -1.6): tube(P(2, v), P(25, v), Y, 0.7)
        c.line([P(25, -3.6), P(25, -1.6)], K, 1.4); tube(P(-6, -4.5), P(12, -4.5), Y, 1.3); c.circ(*P(13, -4.5), 3.6, Y, K, 0.6); c.circ(*P(13, -4.5), 1.7, BR)
    elif kind == "tuba": c.circ(*P(5, 0), 8, Y, K, 0.7); c.circ(*P(5, 0), 5.4, OR, K, 0.5); c.circ(*P(5, 0), 2.6, K); c.arc(*P(5, 0), 6.7, 3.4, 5.2, WH, 0.8, n=10)
    elif kind == "choir":
        c.poly([P(4, -4.6), P(8.4, -4.6), P(8.4, 4.6), P(4, 4.6)], WH, K, 0.5); c.line([P(4, 0), P(8.4, 0)], K, 0.5)
        for s in (-1, 1): c.line([P(0, s * 5.6), P(5, s * 4)], body, 1.8)
    elif kind == "sticks":
        for s in (-1, 1): c.line([P(0, s * 5.5), P(7, s * 3)], body, 2); c.line([P(7, s * 3), P(16, s * 5)], CREAM, 0.7); c.circ(*P(16, s * 5), 1.2, WH, K, 0.3)
    hx, hy = P(1.2, 0); c.circ(hx, hy, 3.4, hair, K, 0.5)
    if hair != K: c.arc(hx, hy, 2.0, ang + 2.4, ang + 4.6, K if hair in (Y, WH, GREY) else OR, 0.5, n=6)   # a parting
    else: c.arc(hx, hy, 2.0, ang + 2.4, ang + 4.6, GREY, 0.6, n=6)

# chorus: sopranos and altos in white on the left, tenors and basses in black
for r in range(590, 440, -22):
    n = int(math.pi * r / 16.5)
    for i in range(n):
        th = math.pi + math.pi * (i + 0.5 * ((r // 22) % 2)) / n
        player(r + 0.0, th, "choir", WH if math.cos(th) < 0.02 * math.sin(r) else K, music=False)
# percussion shelf
def at(r, th): return frame(r, th)
x, y, P, a = at(398, 1.5 * math.pi)
for k, v in enumerate((-48, -17, 15, 45)):                                # four timpani
    px, py = P(0 + abs(v) * 0.12, v); rr = (15, 14, 13, 12)[k]
    c.circ(px, py, rr + 1.6, mix(R, Y, 0.4), K, 0.7); c.circ(px, py, rr - 1, CREAM, K, 0.5); c.arc(px, py, rr - 4, 3.5, 5.0, GREY, 0.6, n=10)
    for j in range(8): c.circ(px + (rr + 0.6) * math.cos(j * 0.785 + 0.3), py + (rr + 0.6) * math.sin(j * 0.785 + 0.3), 1.0, K)
player(424, 1.5 * math.pi, "sticks", music=False)
x, y, P, a = at(402, 1.372 * math.pi)                                    # bass drum, cymbals, snare
c.poly([P(-7, -15), P(7, -15), P(7, 15), P(-7, 15)], CREAM, K, 0.7)
for v in (-13, 13): c.line([P(-7, v), P(7, v)], BR, 2)
for v in (-8, -3, 2, 7): c.line([P(-7, v), P(7, v + 4)], K, 0.4)
player(424, 1.372 * math.pi, "sticks", music=False)
for (r, th, rr) in ((392, 1.415 * math.pi, 8.5), (412, 1.424 * math.pi, 7)):
    x, y, P, a = at(r, th); c.circ(x, y, rr, Y, K, 0.6)
    for q in (0.7, 0.45): c.circ(x, y, rr * q, Y, OR, 0.5)
    c.circ(x, y, 1.2, K); c.line([(x, y), (x + rr * 0.9, y - rr * 0.4)], WH, 0.6)
x, y, P, a = at(396, 1.345 * math.pi); c.circ(x, y, 6.5, CREAM, K, 0.6); c.circ(x, y, 7.4, None, R, 1.0); c.circ(x, y, 8, None, K, 0.4)
x, y, P, a = at(398, 1.6 * math.pi)                                      # xylophone
c.poly([P(-3, -17), P(9, -17), P(5, 17), P(-3, 17)], K)
for k in range(15):
    v = -15.5 + k * 2.2; c.line([P(-2, v), P(8 - k * 0.27, v)], WOOD if k % 2 else Y, 1.5)
player(420, 1.6 * math.pi, "sticks", music=False)
x, y, P, a = at(404, 1.648 * math.pi)                                    # tubular bells, tam-tam
c.line([P(0, -12), P(0, 12)], K, 4)
for k in range(8): c.circ(*P(0, -10.5 + k * 3), 1.3, Y)
c.line([P(-14, -22), P(-14, -2)], K, 3.2); c.line([P(-14, -21), P(-14, -3)], OR, 1.4)
player(412, 1.637 * math.pi + 0.085, "tuba")
player(416, 1.42 * math.pi, None, music=False); player(418, 1.338 * math.pi, None, music=False)
# brass, then woodwind
for i in range(4):
    player(352, (1.325 + i * 0.03) * math.pi, "horn"); player(352, (1.455 + i * 0.03) * math.pi, "trumpet")
    player(352, (1.585 + i * 0.03) * math.pi, "trombone")
for i in range(5):
    player(306, (1.48 - i * 0.036) * math.pi, "clarinet"); player(306, (1.52 + i * 0.036) * math.pi, "bassoon")
    player(274, (1.478 - i * 0.04) * math.pi, "flute"); player(274, (1.522 + i * 0.04) * math.pi, "oboe")
# harp (left) and a celesta (right) at the stage edges
x, y, P, a = at(284, 1.292 * math.pi)
c.poly([P(-6, -9), P(20, -2), P(18, 2), P(-6, 9)], Y, K, 0.7)
for k in range(9): c.line([P(-4 + k * 2.6, -8 + k * 0.6), P(-4 + k * 2.6, 8 - k * 0.6)], K if k % 3 else R, 0.45)
c.circ(*P(20, 0), 2.6, Y, K, 0.6); player(301, 1.289 * math.pi, None, music=False)
x, y, P, a = at(284, 1.708 * math.pi)
c.poly([P(-2, -13), P(10, -13), P(10, 13), P(-2, 13)], K, WH, 0.5); c.poly([P(-2, -11), P(2, -11), P(2, 11), P(-2, 11)], WH)
for k in range(11): c.line([P(-2, -10 + k * 2), P(0.5, -10 + k * 2)], K, 0.7)
player(299, 1.708 * math.pi, None, music=False)
# strings: firsts, seconds, violas, cellos by angle; basses on the right flank
for r in (222, 184, 146, 108, 72):
    n = int(math.pi * r / 24.5)
    for i in range(n):
        f = (i + 0.5) / n
        if r == 222 and f > 0.74: continue
        player(r, math.pi * (1 + f), "violin" if f < 0.52 else "viola" if f < 0.74 else "cello")
    if n and r > 72: c.line([frame(r - 14, math.pi * 1.52)[:2], frame(r - 14, math.pi * 1.515)[:2]], R, 0.1)
for i in range(7): player(228, math.pi * (1.762 + i * 0.043), "bass")
c.poly([(118, 246), (131, 243), (133, 252), (120, 255)], WH, K, 0.4)    # a dropped page
# conductor on the podium, score open at the tune
c.rect(184, 536, 216, 566, WOOD, K, 0.8); c.rect(187, 539, 213, 563, mix(WOOD, BR, 0.4))
c.poly([(176, 512), (224, 512), (226, 531), (174, 531)], WH, K, 0.7); c.line([(200, 512), (200, 531)], K, 0.7)
for yy in (516, 520, 524, 528):
    c.line([(179, yy), (197, yy)], GREY, 0.45); c.line([(203, yy), (213, yy)], GREY, 0.45)
quaver(c, 215.5, 526.5, 11, R)
c.line([(190, 548), (171, 536)], K, 3); c.line([(210, 548), (228, 538)], K, 3); c.line([(228, 538), (246, 522)], WH, 0.9)
c.circ(171, 536, 1.8, WOOD, K, 0.3); c.circ(228, 538, 1.8, WOOD, K, 0.3)
c.ell(200, 550, 9, 4.6, 0, K, WH, 0.4)
for a in range(14):                                                       # unruly grey hair
    c.line([(200, 548), (200 + 5.6 * math.cos(a * 0.449 + 0.2), 548 + 5.2 * math.sin(a * 0.449 + 0.2))], GREY, 1.2)
c.circ(200, 548, 3.8, GREY, K, 0.5)
# stage lip and the first row of the audience
c.rect(0, 584, 400, 600, K); c.line([(0, 584), (400, 584)], Y, 0.9)
for x in range(8, 400, 15):
    if abs(x - 200) > 20: c.circ(x + random.uniform(-2, 2), 599, 5, random.choice(HAIR[:2] + HAIR[4:]), GREY, 0.4)
c.save()
