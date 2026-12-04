"""Midday — 'Das Karussell' (Rilke, Jardin du Luxembourg, 1906). A fairground-painted
carousel: horses, the wicked red lion, a stag with a girl in blue, 'und dann und wann
ein weisser Elefant'."""
import math, random
import numpy as np
from common import *

random.seed(1906)
img = np.zeros((H, W, 3), np.uint8); img[:] = Y
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

L, d = layer()
def poly(pts, fill, outline=None, w=1):
    if fill is not None: d.polygon(P(*pts), fill=fill)
    if outline: d.line(P(*pts, pts[0]), fill=outline, width=max(1, int(w * S)), joint="curve")
def rect(x0, y0, x1, y1, fill): d.rectangle([x0 * S, y0 * S, x1 * S - 1, y1 * S - 1], fill=fill)
def circ(cx, cy, r, fill): d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=fill)
def line(pts, fill, w=1):
    d.line(P(*pts), fill=fill, width=max(1, int(round(w * S))), joint="curve")
    if w >= 2:
        for x, y in (pts[0], pts[-1]): circ(x, y, w / 2, fill)
def ell(cx, cy, rx, ry, rot=0, n=40):
    c, s = math.cos(rot), math.sin(rot)
    return [(cx + rx * math.cos(a) * c - ry * math.sin(a) * s, cy + rx * math.cos(a) * s + ry * math.sin(a) * c)
            for a in (2 * math.pi * i / n for i in range(n))]

# ---------- chestnut foliage, top and sides
def leaf(x, y, a, ln, c):
    wd = ln * 0.25
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for i in range(13):
        u = i / 12; v = math.sin(u * math.pi) ** 0.8 * wd * (0.6 + 0.8 * u)
        pts.append((u * ln, v))
    for i in range(12, -1, -1):
        u = i / 12; v = math.sin(u * math.pi) ** 0.8 * wd * (0.6 + 0.8 * u)
        pts.append((u * ln, -v))
    pts = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]
    poly(pts, c, K, 0.7)
    line([(x, y), (x + ln * ca, y + ln * sa)], K, 0.34)
    for u in (0.3, 0.5, 0.7):
        bx, by = x + u * ln * ca, y + u * ln * sa
        for sg in (-1, 1):
            line([(bx, by), (bx + 0.2 * ln * math.cos(a + sg * 0.9), by + 0.2 * ln * math.sin(a + sg * 0.9))], K, 0.34)
def spray(x, y, base, r):
    for k in range(7):                                 # palmate: seven leaflets
        leaf(x, y, base + (k - 3) * 0.42, r * (1 - 0.1 * abs(k - 3)), G)
    circ(x, y, 1.6, K)
def candle(x, y):                                      # chestnut blossom
    for i in range(9):
        circ(x + random.uniform(-3, 3) * (1 - i / 10), y - i * 3, 2.2, Wh)
        circ(x + random.uniform(-2, 2), y - i * 3 + 1, 0.7, R)
pts = []
for _ in range(900):
    x, y = random.uniform(-10, W + 10), random.uniform(-10, 330)
    edge = min(x, W - x)
    lim = 150 - 95 * math.sin(max(0, min(1, x / W)) * math.pi) + (60 if edge < 60 else 0) + (y > 200) * (-60 + 0)
    if y < lim or (edge < 46 and y < 330):
        if all((x - a) ** 2 + (y - b) ** 2 > 19 ** 2 for a, b in pts): pts.append((x, y))
pts.sort(key=lambda p: p[1])
for i, (x, y) in enumerate(pts):
    spray(x, y, random.uniform(0.9, 2.2), random.uniform(20, 27))
for i, (x, y) in enumerate(pts):
    if i % 6 == 0: candle(x + 6, y + 6)

# ---------- carousel
CX, EY, RX, RY = 200, 232, 176, 20       # eave ellipse
PY = 478                                  # platform ellipse centre y
def eave(a): return (CX + RX * math.cos(a), EY + RY * math.sin(a))

# flag + finial
line([(CX, 62), (CX, 112)], K, 1.4)
poly([(CX, 62), (CX + 30, 68), (CX + 20, 74), (CX + 30, 80), (CX, 82)], R, K, 0.6)
circ(CX, 98, 5, Y); circ(CX, 98, 5, None); d.ellipse([(CX - 5) * S, 93 * S, (CX + 5) * S, 103 * S], outline=K, width=2)
# roof: striped cone
APEX = (CX, 108)
N = 14
angs = [math.pi - math.pi * i / N for i in range(N + 1)]     # left (pi) -> right (0), front half
for i in range(N):
    a0, a1 = angs[i], angs[i + 1]
    arc = [eave(a0 + (a1 - a0) * k / 6) for k in range(7)]
    c = R if i % 2 == 0 else Wh
    poly([APEX] + arc, c, K, 0.5)
    if c == Wh:                                       # painted flourish on the white gores
        mx_, my_ = eave((a0 + a1) / 2)
        for u in (0.55, 0.72, 0.88):
            circ(APEX[0] + (mx_ - APEX[0]) * u, APEX[1] + (my_ - APEX[1]) * u, 1.2 + 2.2 * u, B)
    else:
        mx_, my_ = eave((a0 + a1) / 2)
        for u in (0.5, 0.66, 0.82, 0.94):
            circ(APEX[0] + (mx_ - APEX[0]) * u, APEX[1] + (my_ - APEX[1]) * u, 0.8 + 1.3 * u, Y)
poly([(CX - 14, 124), (CX, 104), (CX + 14, 124), (CX, 130)], B, K, 0.6)   # cap
for k in (-7, 0, 7): circ(CX + k, 122 - abs(k) * 0.2, 1.4, Y)

# interior shadow + underside of canopy
inner = [eave(math.pi - math.pi * k / 40) for k in range(41)]
poly([(CX - RX + 6, EY)] + [(x, y - 2) for x, y in inner] + [(CX + RX - 6, EY), (CX + RX - 16, PY), (CX - RX + 16, PY)], K)
for k in range(1, 24):                                # rafters fanning under the roof
    a = math.pi * k / 24
    line([(CX, EY - 8), (CX + (RX - 8) * math.cos(a), EY + 14 * math.sin(a) + 6)], B, 0.6)
# back-rim lamps
for k in range(1, 16):
    a = math.pi + math.pi * k / 16
    circ(CX + (RX - 16) * math.cos(a), EY + 36 + 9 * math.sin(a), 1.6, Y)

# central drum with painted panels and mirrors
DX0, DX1 = 150, 250
rect(DX0, EY + 6, DX1, PY - 8, B)
for i in range(5):
    x0 = DX0 + 3 + i * 19.4; x1 = x0 + 16.5
    rect(x0, EY + 26, x1, PY - 16, R if i % 2 else Wh)
    rect(x0 + 1.5, EY + 27.5, x1 - 1.5, PY - 17.5, K if i % 2 else B)
    cxp = (x0 + x1) / 2
    for cy in range(EY + 44, PY - 30, 40):
        poly([(cxp, cy - 13), (cxp + 5.5, cy), (cxp, cy + 13), (cxp - 5.5, cy)], Wh if i % 2 else Y)   # mirrors
        poly([(cxp, cy - 8), (cxp + 3, cy), (cxp, cy + 8), (cxp - 3, cy)], B if i % 2 else R)
        circ(cxp, cy + 20, 1.6, Y)
rect(DX0 - 3, EY + 8, DX1 + 3, EY + 22, Y)
for x in range(DX0, DX1, 8):
    poly([(x, EY + 22), (x + 4, EY + 10), (x + 8, EY + 22)], R)
rect(DX0 - 3, EY + 7, DX1 + 3, EY + 9, K); rect(DX0 - 3, EY + 21, DX1 + 3, EY + 23, K)

# platform
top = ell(CX, PY, RX + 4, RY + 4)
poly([(CX - RX - 4, PY)] + [(CX + (RX + 4) * math.cos(a), PY + 26 + (RY + 4) * math.sin(a)) for a in (math.pi - math.pi * k / 30 for k in range(31))] + [(CX + RX + 4, PY)], R, K, 0.8)
poly(top, Wh, K, 0.8)
for k in range(36):                                   # floor boards
    a = 2 * math.pi * k / 36
    line([(CX + 50 * math.cos(a), PY + 6 * math.sin(a)), (CX + (RX + 3) * math.cos(a), PY + (RY + 3) * math.sin(a))], K, 0.34)
d.polygon(P(*ell(CX, PY - 2, 52, 7)), fill=K)
for k in range(1, 30):                                # skirt ornament
    a = math.pi - math.pi * k / 30
    x, y = CX + (RX + 4) * math.cos(a), PY + 13 + (RY + 4) * math.sin(a)
    if k % 2: poly([(x, y - 7), (x + 4.5, y), (x, y + 7), (x - 4.5, y)], Y, K, 0.34); circ(x, y, 1.4, B)
    else: circ(x, y, 2.6, Wh); circ(x, y, 1.1, B)

# ---------- animals: primitives drawn twice (black, grown) then in colour => even outline
class Beast:
    def __init__(s, ox, oy, sc=1.0, flip=1): s.ox, s.oy, s.sc, s.f, s.pr = ox, oy, sc, flip, []
    def T(s, p): return (s.ox + s.f * p[0] * s.sc, s.oy + p[1] * s.sc)
    def line(s, pts, w, c): s.pr.append(("l", [s.T(p) for p in pts], w * s.sc, c))
    def ell(s, cx, cy, rx, ry, c, rot=0): s.pr.append(("p", [s.T(p) for p in ell(cx, cy, rx, ry, rot)], 0, c))
    def poly(s, pts, c): s.pr.append(("p", [s.T(p) for p in pts], 0, c))
    def draw(s, o=1.0):
        for kind, pts, w, c in s.pr:
            if kind == "l": line(pts, K, w + 2 * o)
            else: poly(pts, K, K, 2 * o)
        for kind, pts, w, c in s.pr:
            if kind == "l": line(pts, c, w)
            else: poly(pts, c)
        s.pr = []

def pole(x, y0, y1, c=Y):
    rect(x - 2.5, y0, x + 2.5, y1, K); rect(x - 1.5, y0, x + 1.5, y1, c)
    y = y0
    while y < y1 - 4:
        line([(x - 1.5, y + 4), (x + 1.5, y)], K, 0.5); y += 5

def horse(ox, oy, sc, body, mane, blanket, flip=1):
    b = Beast(ox, oy, sc, flip)
    b.line([(-25, -6), (-36, -2), (-40, 12), (-37, 20)], 5, mane)             # tail
    b.line([(-20, 4), (-30, 18), (-24, 31)], 5, body); b.line([(16, 4), (30, 12), (27, 26)], 5, body)   # far legs
    b.ell(0, 0, 27, 13, body)
    b.poly([(8, -8), (22, -34), (33, -32), (26, 2), (14, 8)], body)             # neck
    b.poly([(21, -37), (31, -40), (47, -22), (45, -15), (37, -17), (29, -22)], body)   # head
    b.poly([(24, -38), (25, -47), (30, -39)], body)
    b.line([(-16, 6), (-12, 20), (-19, 32)], 5.5, body); b.line([(18, 6), (20, 20), (12, 30)], 5.5, body)
    b.draw()
    for p in ((-24, 31), (27, 26), (-19, 32), (12, 30)):                         # hooves
        x, y = b.T(p); rect(x - 3 * sc, y, x + 3 * sc, y + 3 * sc, K)
    for i in range(7):                                                           # mane
        u = i / 6; x, y = b.T((21 - 13 * u, -36 + 27 * u))
        poly([(x, y), (x - flip * 7 * sc, y + 1 * sc), (x - flip * 1 * sc, y + 5 * sc)], mane, K, 0.34)
    x, y = b.T((37, -27)); circ(x, y, 1.3 * sc, K)
    line([b.T((33, -34)), b.T((40, -18))], R, 0.8); line([b.T((40, -18)), b.T((18, -6))], R, 0.6)   # bridle + rein
    poly([b.T(p) for p in ((-13, -13), (11, -13), (15, 3), (-17, 3))], blanket, K, 0.5)
    for i in range(6): circ(*b.T((-15 + i * 5.6, 5)), 1.3 * sc, Y)
    poly([b.T(p) for p in ((-8, -15), (-5, -19), (5, -19), (9, -15))], K)        # saddle
    x, y = b.T((-1, -6)); poly([(x, y - 4), (x + 3, y), (x, y + 4), (x - 3, y)], Y)
    return b

def lion(ox, oy, sc, flip=1):
    b = Beast(ox, oy, sc, flip)
    b.line([(-24, -2), (-36, -6), (-40, -22), (-33, -30)], 3.5, R)
    b.line([(-18, 4), (-26, 18), (-21, 28)], 6.5, R); b.line([(16, 4), (28, 14), (25, 26)], 6.5, R)
    b.ell(-2, 0, 27, 12, R)
    b.line([(-14, 6), (-11, 20), (-16, 29)], 7, R); b.line([(15, 6), (17, 20), (11, 28)], 7, R)
    b.draw()
    for p in ((-21, 28), (25, 26), (-16, 29), (11, 28)):
        x, y = b.T(p); d.ellipse([(x - 5 * sc) * S, (y - 1) * S, (x + 5 * sc) * S, (y + 5 * sc) * S], fill=R, outline=K, width=2)
        for k in (-2, 0, 2): line([(x + k * sc, y + 2 * sc), (x + k * sc, y + 4.5 * sc)], K, 0.34)
    x, y = b.T((-33, -31)); circ(x, y, 4.5 * sc, K); circ(x, y, 3.5 * sc, Y)                          # tail tuft
    mx_, my_ = b.T((22, -14))
    star = []
    for i in range(32):                                                          # flame mane
        a = 2 * math.pi * i / 32; r = (19 if i % 2 == 0 else 13.5) * sc
        star.append((mx_ + r * math.cos(a), my_ + r * math.sin(a)))
    poly(star, Y, K, 0.6)
    for i in range(16):
        a = 2 * math.pi * i / 16
        line([(mx_ + 9 * sc * math.cos(a), my_ + 9 * sc * math.sin(a)), (mx_ + 15 * sc * math.cos(a), my_ + 15 * sc * math.sin(a))], K, 0.34)
    fx, fy = b.T((25, -13))
    circ(fx - 7 * sc, fy - 8 * sc, 3.2 * sc, K); circ(fx + 7 * sc, fy - 8 * sc, 3.2 * sc, K)
    circ(fx - 7 * sc, fy - 8 * sc, 2.2 * sc, R); circ(fx + 7 * sc, fy - 8 * sc, 2.2 * sc, R)
    circ(fx, fy, 10.5 * sc, K); circ(fx, fy, 9.5 * sc, R)
    for sg in (-1, 1):                                                           # wicked eyes
        poly([(fx + sg * 2 * sc, fy - 3 * sc), (fx + sg * 7 * sc, fy - 6 * sc), (fx + sg * 6.5 * sc, fy - 2 * sc)], Wh, K, 0.34)
        circ(fx + sg * 5 * sc, fy - 3.4 * sc, 0.9 * sc, K)
    poly([(fx - 2.2 * sc, fy - 0.5 * sc), (fx + 2.2 * sc, fy - 0.5 * sc), (fx, fy + 2 * sc)], K)
    poly([(fx - 5.5 * sc, fy + 3 * sc), (fx + 5.5 * sc, fy + 3 * sc), (fx + 3.5 * sc, fy + 7.5 * sc), (fx - 3.5 * sc, fy + 7.5 * sc)], K)   # mouth
    for k in (-3.6, -1.2, 1.2, 3.6): poly([(fx + (k - 1) * sc, fy + 3 * sc), (fx + (k + 1) * sc, fy + 3 * sc), (fx + k * sc, fy + 5.2 * sc)], Wh)  # teeth
    poly([(fx - 1.8 * sc, fy + 5.5 * sc), (fx + 1.8 * sc, fy + 5.5 * sc), (fx + 1.4 * sc, fy + 10 * sc), (fx - 1.4 * sc, fy + 10 * sc)], R, K, 0.34)  # tongue
    poly([b.T(p) for p in ((-16, -12), (4, -12), (7, 1), (-19, 1))], B, K, 0.5)
    for i in range(5): circ(*b.T((-16 + i * 5.2, 3)), 1.2 * sc, Y)
    return b

def elephant(ox, oy, sc, flip=1):
    b = Beast(ox, oy, sc, flip)
    b.line([(33, -8), (40, 4), (38, 14)], 2.2, Wh)                               # tail
    for x in (-18, 22): b.line([(x, 8), (x, 38)], 13, Wh)                        # far legs
    b.ell(2, -2, 35, 24, Wh)
    b.ell(-32, -14, 17, 17, Wh)                                                  # head
    b.line([(-44, -6), (-52, 8), (-51, 22), (-58, 28)], 8, Wh)                   # trunk
    for x in (-8, 30): b.line([(x, 10), (x, 40)], 14, Wh)
    b.draw()
    b.line([(-58, 28), (-62, 26)], 5.5, Wh); b.draw()
    for x in (-18, 22, -8, 30):                                                  # toenails
        fx, fy = b.T((x, 44 if x in (-8, 30) else 42))
        for k in (-4, 0, 4): d.arc([(fx + (k - 2) * sc) * S, (fy - 3 * sc) * S, (fx + (k + 2) * sc) * S, (fy + 1 * sc) * S], 180, 360, fill=K, width=2)
    for i in range(5):                                                           # trunk creases
        u = i / 4; x, y = b.T((-48 - 4 * u, 0 + 22 * u)); line([(x - 3.5 * sc, y), (x + 3.5 * sc, y + sc)], K, 0.34)
    poly([b.T(p) for p in ((-40, -1), (-52, 6), (-56, 3), (-55, 8), (-40, 5))], Y, K, 0.45)       # tusk
    ear = [b.T(p) for p in ell(-22, -12, 11, 17, 0.2)]
    poly(ear, Wh, K, 1.0); poly([b.T(p) for p in ell(-21, -11, 6, 11, 0.2)], None, B, 0.34)
    x, y = b.T((-37, -17)); circ(x, y, 1.8 * sc, K); line([(x - 3 * sc, y - 4 * sc), (x + 3 * sc, y - 5 * sc)], K, 0.4)
    # caparison: red cloth, yellow border, blue lozenges, tassels
    cloth = [(-10, -27), (22, -27), (28, 8), (-16, 8)]
    poly([b.T(p) for p in cloth], R, K, 0.6)
    poly([b.T(p) for p in ((-15, 3), (27, 3), (28, 8), (-16, 8))], Y, K, 0.4)
    for i in range(4):
        for j in range(3):
            x, y = b.T((-7 + i * 9 + j * 0.8, -20 + j * 9)); poly([(x, y - 3.4 * sc), (x + 3 * sc, y), (x, y + 3.4 * sc), (x - 3 * sc, y)], B if (i + j) % 2 else Y)
    for i in range(8):
        x, y = b.T((-14 + i * 5.7, 8)); line([(x, y), (x, y + 5 * sc)], Y, 0.6); circ(x, y + 6 * sc, 1.4 * sc, R)
    poly([b.T(p) for p in ((-44, -26), (-30, -31), (-20, -24), (-30, -22))], R, K, 0.45)            # head cloth
    circ(*b.T((-32, -26)), 2 * sc, Y)
    # little howdah
    hx, hy = b.T((6, -27))
    poly([(hx - 15 * sc, hy), (hx - 13 * sc, hy - 10 * sc), (hx + 13 * sc, hy - 10 * sc), (hx + 15 * sc, hy)], Y, K, 0.5)
    for k in range(-2, 3): circ(hx + k * 5.5 * sc, hy - 5 * sc, 1.5 * sc, R)
    return b

def stag(ox, oy, sc, flip=1):
    b = horse(ox, oy, sc, Y, K, B, flip)
    for sg, dx in ((1, 0), (1, 5)):
        base = b.T((24 + dx, -44))
        prev = base
        for i, (ax, ay) in enumerate(((3, -10), (9, -19), (13, -28))):
            p = b.T((24 + dx + ax, -44 + ay)); line([prev, p], K, 1.3); 
            tip = b.T((24 + dx + ax - 7, -44 + ay - 7)); line([p, tip], K, 1.0); prev = p
        line([prev, b.T((24 + dx + 20, -44 - 34))], K, 1.0)
    return b

def child(b, lx, ly, dress, hair, hat=None):
    x, y = b.T((lx, ly)); sc, f = b.sc, b.f
    poly([(x - 5 * sc, y), (x - 3 * sc, y - 14 * sc), (x + 3 * sc, y - 14 * sc), (x + 6 * sc, y)], dress, K, 0.5)
    line([(x + f * 2 * sc, y - 11 * sc), (x + f * 9 * sc, y - 8 * sc)], dress, 2.2)       # arm to the pole
    line([(x + f * 1 * sc, y - 1 * sc), (x + f * 5 * sc, y + 9 * sc)], Wh, 2.4)
    circ(x + f * 5 * sc, y + 10 * sc, 1.8 * sc, K)
    circ(x, y - 18 * sc, 5 * sc, K); circ(x, y - 18 * sc, 4.1 * sc, Wh)
    d.pieslice([(x - 5 * sc) * S, (y - 23.5 * sc) * S, (x + 5 * sc) * S, (y - 13 * sc) * S], 180 if f > 0 else 270, 300 if f > 0 else 360 + 30, fill=hair)
    circ(x + f * 1.8 * sc, y - 18 * sc, 0.7 * sc, K)
    if hat: poly([(x - 6 * sc, y - 21 * sc), (x + 6 * sc, y - 21 * sc), (x + 3 * sc, y - 25 * sc), (x - 3 * sc, y - 25 * sc)], hat, K, 0.4)

# back row (smaller, between the front animals)
for x, y, kind in ((134, 372, "bh"), (270, 370, "st")):
    pole(x, EY + 4, PY - 2)
    if kind == "bh": b = horse(x, y, 0.95, B, Wh, R, -1)
    else:
        b = stag(x, y, 0.95, 1); child(b, -2, -16, B, K)              # ein kleines blaues Maedchen
# front row
pole(62, EY + 10, PY + 8); pole(206, EY + 16, PY + 14); pole(338, EY + 10, PY + 8)
hb = horse(64, 424, 1.32, Wh, K, R, 1); child(hb, -2, -17, R, Y, B)
elephant(206, 412, 1.3, 1)
lb = lion(334, 430, 1.3, -1); child(lb, -4, -14, Wh, K)               # the boy in white

# valance: scallops + bulbs along the eave (drawn last, in front of the poles)
for k in range(0, 31):
    a = math.pi - math.pi * k / 30
    x, y = eave(a)
    wv = 6.2 * (0.35 + 0.65 * math.sin(a))
    d.pieslice([(x - wv) * S, (y - 2) * S, (x + wv) * S, (y + 22) * S], 0, 180, fill=B, outline=K, width=2)
    circ(x, y + 14, 1.8, Y)
band = [eave(math.pi - math.pi * k / 40) for k in range(41)]
poly([(x, y - 3) for x, y in band] + [(x, y + 6) for x, y in reversed(band)], B, K, 0.6)
for k in range(1, 40):
    x, y = band[k]; circ(x, y + 1.5, 2.3, Y if k % 2 else Wh); 

img = flatten(img, L)

# ---------- ground: gravel, shadow, pigeons, a lost balloon
g0 = 512
gy, gx = yy[g0:], xx[g0:]
ground = np.zeros(gy.shape + (3,), np.uint8); ground[:] = Wh
rs = np.random.RandomState(7)
ground[rs.rand(*gy.shape) < 0.035] = K
ground[rs.rand(*gy.shape) < 0.02] = Y
sh = ((gx - CX) / 190) ** 2 + ((gy - 514) / 22) ** 2
ground[(sh < 1) & (BAYER[g0:] < 0.8 * (1 - sh))] = K
img[g0:] = ground
L, d = layer()
poly([(CX - RX - 4, PY)] + [(CX + (RX + 4) * math.cos(a), PY + 26 + (RY + 4) * math.sin(a)) for a in (math.pi - math.pi * k / 30 for k in range(31))] + [(CX + RX + 4, PY)], None, K, 0.8)
def pigeon(x, y, f=1):
    poly(ell(x, y, 8, 5, -0.2 * f), B, K, 0.5); circ(x + f * 7, y - 5, 3.2, K); circ(x + f * 7, y - 5, 2.4, B)
    poly([(x + f * 9.5, y - 5.5), (x + f * 13, y - 4.5), (x + f * 9.5, y - 3.5)], Y)
    poly([(x - f * 6, y - 1), (x - f * 15, y + 1), (x - f * 6, y + 3)], K)
    line([(x - 4 * f, y - 1), (x + 3 * f, y + 1)], Wh, 0.8); line([(x - 1, y + 5), (x - 1, y + 9)], R, 0.6); line([(x + 2, y + 5), (x + 2, y + 9)], R, 0.6)
pigeon(40, 548); pigeon(72, 556, -1); pigeon(350, 550, -1)
# balloon drifting up through the leaves
line([(352, 196), (349, 180), (354, 164), (350, 150)], K, 0.4)
poly(ell(350, 132, 13, 16), R, K, 0.7); poly([(347, 149), (353, 149), (350, 145)], R, K, 0.4)
d.arc([(341) * S, 120 * S, 353 * S, 136 * S], 180, 260, fill=Wh, width=3)
img = flatten(img, L)

f = font("serif-i", 15)
text_native(img, (200, 588), "Und dann und wann ein weißer Elefant.", f, K, "ms")
save(img)
