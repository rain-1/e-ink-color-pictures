"""Evening — 'Die Fensterrose' (Rilke, Neue Gedichte). The cathedral rose window as a
cat's eye that takes a glance in and pulls it under. Pure per-pixel geometry at native
resolution: polar coordinates, diamond quarries, hashed glass colours, black lead."""
import numpy as np
from common import *

_K, _W, _R, _Y, _B, _G, NAVY, SKY, ORNG, CRIM, PALE, LIME, DKG, WALL = range(1, 15)
FILL = {_K: (K, K, 0), _W: (Wh, Wh, 0), _R: (R, R, 0), _Y: (Y, Y, 0), _B: (B, B, 0), _G: (G, G, 0),
        NAVY: (B, K, .35), SKY: (B, Wh, .3), ORNG: (R, Y, .4), CRIM: (R, K, .3), PALE: (Wh, Y, .35),
        LIME: (G, Y, .45), DKG: (G, K, .35), WALL: (K, B, .0)}
BLUES = [_B, _B, _B, NAVY, SKY, _B, NAVY]
REDS = [_R, _R, _R, CRIM, ORNG, _R]
GOLDS = [_Y, _Y, PALE, ORNG, _Y]
GREENS = [_G, _G, LIME, DKG]
WHITES = [_W, PALE, _W, _W, SKY]

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
ids = np.full((H, W), _K, np.int32)

def pick(i, j, seed, choices):
    h = (i.astype(np.int64) * 7349 + j.astype(np.int64) * 3251 + seed * 977) % 9973 % 97
    return np.asarray(choices)[h % len(choices)]
def quarry(u, v, su, sv):
    a, b = u / su + v / sv, u / su - v / sv
    i, j = np.floor(a), np.floor(b)
    fa, fb = a - i, b - j
    edge = np.minimum(np.minimum(fa, 1 - fa), np.minimum(fb, 1 - fb)) * min(su, sv) * 0.5 < 0.42
    return i.astype(np.int32), j.astype(np.int32), edge
def put(mask, val):
    ids[mask] = val[mask] if isinstance(val, np.ndarray) else val
def wrap(a): return (a + np.pi) % (2 * np.pi) - np.pi

# ---------------- wall: faint masonry joints
row = (yy // 22).astype(np.int32)
joint = ((yy % 22) < 1) | ((((xx + (row % 2) * 24) % 48) < 1))
dots = ((xx + yy) % 3 == 0)
put(joint & dots, _B)

# ---------------- the rose
CX, CY = 200.0, 206.0
x, y = xx - CX, yy - CY
r = np.hypot(x, y); th = np.arctan2(y, x)
put(r < 192, _K)

def sectors(n, offset):
    w = 2 * np.pi / n
    k = np.floor((th - offset + w / 2) / w).astype(np.int32) % n
    phi = wrap(th - offset - k * w)
    return k, phi
k12, p12 = sectors(12, -np.pi / 2)            # petals: one points straight up
k12b, p12b = sectors(12, -np.pi / 2 + np.pi / 12)
k24, p24 = sectors(24, -np.pi / 2)
v = p12 * r; vb = p12b * r; v24 = p24 * r

# -- petals (ring 1)
hw = r * np.tan(np.pi / 12) - 2.5
hw = np.where(r > 82, 19.5 * (1 - np.clip((r - 82) / 23, 0, 1) ** 1.8), hw)
pet = (r >= 33) & (r <= 105) & (np.abs(v) < hw)
inner = pet & (hw - np.abs(v) > 4.5) & (r > 37)
bi = np.floor(r / 7).astype(np.int32)
put(pet, pick(bi, k12, 3, REDS))                                   # border of red blocks
put(pet & ((r % 7) < 1), _K)
put(pet & (np.abs(hw - np.abs(v) - 4.5) < 0.6), _K)
i, j, e = quarry(r, v, 11, 9)
put(inner, pick(i, j + k12 * 5, 1, BLUES)); put(inner & e, _K)
put(inner & (np.abs(v) < 1.2) & ((r % 7.5) > 3), _Y)               # a bead line up the middle
for rc, rad in ((66, 9.5), (90, 5.5)):
    dd = np.hypot(r - rc, v)
    m = pet & (dd < rad)
    put(m, _K); put(m & (dd < rad - 1), _Y)
    put(m & (dd < rad - 3), _K); put(m & (dd < rad - 4), pick(k12, k12, 9, REDS) if rc == 66 else _W)
    if rc == 66:
        ang = np.arctan2(v, r - rc)
        put(m & (dd < rad - 4) & (np.cos(4 * ang) > 0.3), _W); put(m & (dd < 1.8), _Y)
# -- small trefoil eyes between the petal heads
dd = np.hypot(r - 98, vb)
m = dd < 8
put(m, _K); put(m & (dd < 7), pick(k12b, k12b, 4, GREENS)); put(m & (dd < 3.2), _K); put(m & (dd < 2.2), _Y)
ang = np.arctan2(vb, r - 98)
put(m & (dd > 3.2) & (dd < 7) & (np.abs(np.sin(1.5 * ang)) < 0.14), _K)

# -- ring 2: twelve roundels with quatrefoils, lozenges between
a2, b2 = r - 127, v
dd = np.hypot(a2, b2)
m = dd < 15.5
put(m, _K); put(m & (dd < 14.5), pick(k12, k12 * 0, 5, GOLDS))
put(m & (dd < 14.5) & (dd > 12) & ((np.arctan2(b2, a2) * 6 / np.pi) % 1 < 0.5), _W)   # pearled rim
put(m & (dd < 12), _K)
i, j, e = quarry(a2, b2, 7, 7)
g = m & (dd < 11)
put(g, pick(i, j + k12, 6, BLUES)); put(g & e, _K)
lobe = np.minimum(np.minimum(np.hypot(a2 - 5.5, b2), np.hypot(a2 + 5.5, b2)), np.minimum(np.hypot(a2, b2 - 5.5), np.hypot(a2, b2 + 5.5)))
put(g & (lobe < 5.2), _K); put(g & (lobe < 4.2), np.where(k12 % 2 == 0, _R, ORNG))
put(g & (dd < 3.3), _K); put(g & (dd < 2.3), _Y)
a2b, b2b = r - 127, vb
loz = np.abs(a2b) / 13 + np.abs(b2b) / 8.5
put(loz < 1, _K); put(loz < 0.86, pick(k12b, k12b, 7, GREENS))
put((loz < 0.86) & (loz > 0.5) & ((np.abs(a2b) < 0.6) | (np.abs(b2b) < 0.6)), _K)
put(loz < 0.5, _K); put(loz < 0.36, _R)

# -- ring 3: twenty-four round-headed lights
hw3 = r * np.tan(np.pi / 24) - 2.2
hw3 = np.where(r > 168, 19.9 * np.sqrt(np.clip(1 - ((r - 168) / 13.5) ** 2, 0, 1)), hw3)
lit = (r >= 149) & (r <= 181.5) & (np.abs(v24) < hw3)
put(lit, _Y)
put(lit & ((r % 6) < 1) , _K)
core = lit & (hw3 - np.abs(v24) > 3.6) & (r > 152.5)
put(lit & (np.abs(hw3 - np.abs(v24) - 3.6) < 0.6), _K); put(lit & (np.abs(r - 152.5) < 0.6) & (hw3 - np.abs(v24) > 3.6), _K)
i, j, e = quarry(r, v24, 9, 9)
ground = np.where(k24 % 2 == 0, pick(i, j + k24 * 3, 8, BLUES), pick(i, j + k24 * 3, 8, REDS))
put(core, ground); put(core & e, _K)
for rc in (159, 170):
    dd = np.hypot(r - rc, v24)
    put(core & (dd < 4.2), _K); put(core & (dd < 3.2), np.where(k24 % 2 == 0, _W, _Y))
    put(core & (dd < 1.2), _K)
# -- outermost bead ring
k48, p48 = sectors(48, -np.pi / 2 + np.pi / 48)
dd = np.hypot(r - 186.5, p48 * r)
put(dd < 2.6, np.where(k48 % 2 == 0, _W, _Y))

# -- the eye
put(r < 30, _K)
iris = r < 27
streak = (np.floor((th + np.pi) * 40 / np.pi).astype(np.int32))
put(iris, pick(streak, streak * 0, 2, [_Y, LIME, _Y, _G, _Y, LIME, _Y, ORNG]))
put(iris & (r > 22) & (r < 23.2), _K); put(iris & (r >= 23.2), np.where(streak % 2 == 0, _G, DKG))
put(iris & (r < 12) & (streak % 3 == 0), _G)
slit = np.abs(x) < 6.5 * np.sqrt(np.clip(1 - (y / 24.5) ** 2, 0, 1))
put(slit & (r < 27), _K)
put(np.hypot(x + 9, y + 10) < 3.2, _W); put(np.hypot(x + 4, y + 15) < 1.4, _W)

# ---------------- corner roundels beside the rose
for cx, cy in ((26, 26), (374, 26), (22, 392), (378, 392)):
    dx, dy = xx - cx, yy - cy; dd = np.hypot(dx, dy); ang = np.arctan2(dy, dx)
    m = dd < 19
    put(m, _K); put(m & (dd < 17.5), _R); put(m & (dd < 17.5) & (dd > 14.5) & ((ang * 8 / np.pi) % 1 < 0.5), _W)
    put(m & (dd < 14.5), _K)
    tre = np.minimum(np.minimum(np.hypot(dx, dy + 6), np.hypot(dx - 5.2, dy + -3)), np.hypot(dx + 5.2, dy - 3))
    put(m & (dd < 13.5), _B); put(m & (dd < 13.5) & (tre < 6.4), _K); put(m & (dd < 13.5) & (tre < 5.4), _G)
    put(m & (dd < 2.6), _Y)

# ---------------- five lancets
TOP, SPR, BOT = 420, 456, 592
for n, cx in enumerate((44, 122, 200, 278, 356)):
    lx = xx - cx
    hwl = np.where(yy < SPR, 33 * (1 - np.clip((SPR - yy) / (SPR - TOP), 0, 1) ** 1.9), 33.0)
    lan = (yy >= TOP) & (yy <= BOT) & (np.abs(lx) < hwl)
    put(lan, pick((yy // 9).astype(np.int32), (lx > 0).astype(np.int32) + n, 11, [_R, _B, _R, _B, CRIM, NAVY] if n % 2 == 0 else [_B, _R, _B, _R, NAVY, ORNG]))
    put(lan & ((yy % 9) < 1), _K)
    inn = lan & (hwl - np.abs(lx) > 5.5) & (yy < BOT - 5)
    put(lan & (np.abs(hwl - np.abs(lx) - 5.5) < 0.6), _K); put(lan & (np.abs(yy - (BOT - 5)) < 0.6) & (np.abs(lx) < 28), _K)
    i, j, e = quarry(yy, lx, 13, 13)
    put(inn, pick(i, j + n * 7, 12, WHITES)); put(inn & e, _K)
    put(inn & e & (((yy + lx) % 9 < 1.5) | ((yy - lx) % 9 < 1.5)) & False, _Y)
    for m_i, my in enumerate((480, 522, 564)):
        dx, dy = lx, yy - my; dd = np.hypot(dx, dy); ang = np.arctan2(dy, dx)
        A, Bc = (_B, _R) if (n + m_i) % 2 == 0 else (_R, _B)
        if m_i == 1:                                   # lozenge with a star
            dm = np.abs(dx) / 20 + np.abs(dy) / 20
            m = inn & (dm < 1)
            put(m, _K); put(m & (dm < 0.93), _Y); put(m & (dm < 0.8), _K); put(m & (dm < 0.74), A)
            star = dd < 6 + 5.5 * np.cos(4 * ang) ** 2 * (np.cos(4 * ang) > 0)
            put(m & (dm < 0.74) & (dd < 12.5) & (np.abs(np.cos(4 * ang)) ** 0.5 * 12.5 > dd), _K)
            put(m & (dm < 0.74) & (dd < 11.5) & (np.abs(np.cos(4 * ang)) ** 0.5 * 11.5 > dd + 1), _W if n % 2 else _Y)
            put(m & (dd < 2.5), _K); put(m & (dd < 1.6), Bc)
        else:                                          # roundel with an eight-petalled rose
            m = inn & (dd < 17)
            put(m, _K); put(m & (dd < 16), _G if (n + m_i) % 3 == 0 else _Y); put(m & (dd < 13.5), _K); put(m & (dd < 12.6), A)
            pet_ = (dd < 4 + 7.5 * np.abs(np.cos(4 * ang)) ** 0.7)
            put(m & (dd < 12.6) & pet_, _K)
            put(m & (dd < 12.6) & (dd < 3 + 7.5 * np.abs(np.cos(4 * ang)) ** 0.7) & (np.abs(np.cos(4 * ang)) > 0.18), Bc if Bc != _B else SKY)
            put(m & (dd < 3.6), _K); put(m & (dd < 2.6), _Y)
# little trefoil lights in the spandrels between lancet heads
for cx in (83, 161, 239, 317):
    dx, dy = xx - cx, yy - 430; dd = np.hypot(dx, dy)
    put(dd < 9.5, _K); put(dd < 8.5, _Y if cx in (83, 317) else _G)
    tre = np.minimum(np.minimum(np.hypot(dx, dy + 3.6), np.hypot(dx - 3.2, dy - 1.9)), np.hypot(dx + 3.2, dy - 1.9))
    put((dd < 8.5) & (tre < 3.6), _K); put((dd < 8.5) & (tre < 2.7), _R)

img = np.zeros((H, W, 3), np.uint8)
for i_, (c0, c1, tone) in FILL.items():
    m = ids == i_
    pat = BAYER < tone
    img[m & ~pat] = c0; img[m & pat] = c1
save(img)
