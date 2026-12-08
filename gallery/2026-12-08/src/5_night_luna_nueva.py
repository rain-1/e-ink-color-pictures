"""Night — Luna nueva sobre Guanajuato. New moon: the town supplies its own stars; Orion overhead."""
import math, random
from lib import *
rnd = random.Random(128)
im, d = canvas(K)
NAVY = mix(B, K, .72); DUSK = mix(B, K, .45); WINE = mix(R, K, .7); MOSS = mix(G, K, .7); LAMP = mix(Y, K, .55)

# --- sky --------------------------------------------------------------------------------
for i in range(70):   # Milky Way, a faint diagonal river
    t = rnd.uniform(0, 1); x = 20 + 150 * t + rnd.gauss(0, 16); y = -10 + 210 * t + rnd.gauss(0, 10)
    circ(d, x, y, rnd.uniform(.4, .7), fill=PALE)
for i in range(260):
    t = rnd.uniform(0, 1)
    if i < 120: x = 20 + 150 * t + rnd.gauss(0, 22); y = -10 + 210 * t + rnd.gauss(0, 14)
    else: x = rnd.uniform(0, 400); y = rnd.uniform(0, 215)
    circ(d, x, y, rnd.choice([.5, .5, .7, .7, .9, 1.2]), fill=rnd.choice([Wh, Wh, Wh, PALE, CREAM]))
ox, oy, sc = 205, 92, 1.5
ORI = {"bet": (-22, -30), "bel": (18, -34), "alt": (-8, 2), "aln": (0, -1), "min": (8, -4), "sai": (-14, 34), "rig": (24, 30), "hd": (-2, -46)}
st = {k: (ox + x * sc, oy + y * sc) for k, (x, y) in ORI.items()}
for a_, b_ in [("bet", "alt"), ("bel", "min"), ("alt", "sai"), ("min", "rig"), ("bet", "hd"), ("bel", "hd"), ("alt", "aln"), ("aln", "min"), ("sai", "rig")]:
    line(d, [st[a_], st[b_]], DUSK, .8)
def star(x, y, r, col):
    for a in range(4):
        line(d, [(x, y), (x + r * 2.6 * math.cos(a * math.pi / 2), y + r * 2.6 * math.sin(a * math.pi / 2))], col, .8)
    circ(d, x, y, r, fill=col)
star(*st["bet"], 2.6, R); star(*st["rig"], 2.8, Wh); star(*st["bel"], 2, Wh); star(*st["sai"], 1.8, Wh)
for k in ("alt", "aln", "min"): circ(d, *st[k], 1.7, fill=Wh)
circ(d, *st["hd"], 1.2, fill=Wh)
for j in range(3): circ(d, ox + (3 + j * 2) * sc, oy + (10 + j * 5) * sc, .8, fill=PINK)   # the sword and its nebula
star(92, 176, 3.2, Wh)                         # Sirius, low
star(318, 40, 2.2, ORANGE)                     # Aldebaran
for px, py in [(0, 0), (5, -3), (9, 1), (4, 4), (12, -4), (-3, 5), (8, 7)]: circ(d, 356 + px, 22 + py, .9, fill=PALE)   # Pleiades

# --- the hill ---------------------------------------------------------------------------
def ytop(x):
    return 205 + 34 * math.sin(x / 70 + 1.0) + 16 * math.sin(x / 31) + (x - 240) ** 2 / 1500
poly(d, [(x, ytop(x)) for x in range(0, 401, 4)] + [(400, 600), (0, 600)], fill=NAVY)
for x in range(0, 400, 9):   # scrub and cactus on the ridge
    y = ytop(x)
    if rnd.random() < .5: line(d, [(x, y), (x, y - rnd.uniform(3, 9))], NAVY, 1.6)

WALLS = [NAVY, NAVY, DUSK, DUSK, WINE, WINE, MOSS, mix(K, Wh, .22), mix(Y, K, .75), B, DKR, DKG, mix(B, K, .25)]
def house(x, yb, w, h, depth):
    col = rnd.choice(WALLS); side = mix(col, K, .55)
    sw = w * .22
    poly(d, [(x + w, yb), (x + w + sw, yb - sw * .5), (x + w + sw, yb - h - sw * .5), (x + w, yb - h)], fill=side, outline=K, w=.8)
    poly(d, [(x, yb - h), (x + w, yb - h), (x + w + sw, yb - h - sw * .5), (x + sw, yb - h - sw * .5)], fill=mix(col, K, .3), outline=K, w=.8)
    rect(d, x, yb - h, x + w, yb, fill=col, outline=K, w=.9)
    line(d, [(x, yb - h + 1.5), (x + w, yb - h + 1.5)], mix(col, Wh, .25), .9)       # parapet catches starlight
    # windows
    ww = max(3.5, w * .16); wh = ww * 1.45
    nx = max(1, int(w / (ww * 2.2))); ny = max(1, int((h - ww) / (wh * 1.9)))
    for j in range(ny):
        for i in range(nx):
            if j == ny - 1 and i == 0 and depth > .3: continue       # the door goes here
            wx = x + (i + .5) * w / nx - ww / 2; wy = yb - h + 4 + ww * .4 + j * (h - 4) / ny
            p = rnd.random()
            if p < .4:
                glow = rnd.choice([Y, Y, Y, ORANGE, CREAM, SKY])
                rect(d, wx, wy, wx + ww, wy + wh, fill=glow, outline=K, w=.8)
                if ww > 5:
                    line(d, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], K, .8); line(d, [(wx, wy + wh * .45), (wx + ww, wy + wh * .45)], K, .8)
                if ww > 9 and rnd.random() < .4:      # somebody home
                    circ(d, wx + ww * .5, wy + wh * .55, ww * .17, fill=K); rect(d, wx + ww * .28, wy + wh * .68, wx + ww * .72, wy + wh, fill=K)
            else:
                rect(d, wx, wy, wx + ww, wy + wh, fill=K, outline=mix(col, Wh, .2), w=.7)
                if ww > 6 and rnd.random() < .5:      # shutters
                    line(d, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], mix(col, Wh, .2), .7)
            if ww > 7 and rnd.random() < .35:         # little balcony
                rect(d, wx - 2, wy + wh, wx + ww + 2, wy + wh + 1.5, fill=K)
                for k in range(int(ww // 2) + 3): line(d, [(wx - 2 + k * 2, wy + wh), (wx - 2 + k * 2, wy + wh - 5)], K, .7)
                line(d, [(wx - 2, wy + wh - 5), (wx + ww + 2, wy + wh - 5)], K, .7)
    if depth > .3:
        dw = ww * 1.2; dh = min(h * .42, wh * 1.7); dx = x + .5 * w / nx - dw / 2
        rect(d, dx, yb - dh, dx + dw, yb, fill=rnd.choice([K, WINE, MOSS, DKB]), outline=K, w=.8)
        if rnd.random() < .3:
            circ(d, dx + dw / 2, yb - dh - 4, 5, fill=LAMP); circ(d, dx + dw / 2, yb - dh - 4, 1.6, fill=Y)
    # roof life
    ry = yb - h - sw * .25; q = rnd.random()
    if q < .22:        # water tank
        rect(d, x + w * .5, ry - 7 - w * .08, x + w * .5 + w * .2, ry, fill=K, outline=mix(K, Wh, .3), w=.7)
    elif q < .42:      # laundry
        x0, x1 = x + sw + 2, x + w - 1
        line(d, [(x0, ry), (x0, ry - 9)], K, 1); line(d, [(x1, ry), (x1, ry - 9)], K, 1)
        line(d, [(x0, ry - 9), ((x0 + x1) / 2, ry - 7.5), (x1, ry - 9)], GREY, .6)
        k = x0 + 2
        while k < x1 - 4:
            cw = rnd.uniform(2.5, 5); rect(d, k, ry - 8, k + cw, ry - 8 + rnd.uniform(3.5, 6.5), fill=rnd.choice([Wh, Wh, PALE, PINK, SKY, CREAM])); k += cw + 1.5
    elif q < .55:      # antenna
        ax = x + w * rnd.uniform(.3, .8)
        line(d, [(ax, ry), (ax, ry - 14)], GREY, .7)
        for k in (0, 3, 6): line(d, [(ax - 4 + k * .4, ry - 14 + k), (ax + 4 - k * .4, ry - 14 + k)], GREY, .7)
    elif q < .66:      # pots
        for k in range(3):
            px = x + sw + 3 + k * 6; rect(d, px, ry - 3, px + 3.4, ry, fill=DKR); circ(d, px + 1.7, ry - 5, 2.3, fill=G)

def church(cx, yb, u):
    stone = ORANGE; lit = Y
    for sx in (-1, 1):   # towers
        tx = cx + sx * 30 * u
        rect(d, tx - 9 * u, yb - 78 * u, tx + 9 * u, yb, fill=stone, outline=K, w=1)
        for k, (yy, hh) in enumerate([(70, 14), (50, 14)]):
            rect(d, tx - 4 * u, yb - yy * u, tx + 4 * u, yb - (yy - hh) * u, fill=K); d.pieslice([(tx - 4 * u) * S, (yb - yy * u - 4 * u) * S, (tx + 4 * u) * S, (yb - yy * u + 4 * u) * S], 180, 360, fill=K)
            line(d, [(tx - 9 * u, yb - (yy - hh - 3) * u), (tx + 9 * u, yb - (yy - hh - 3) * u)], K, .9)
        rect(d, tx - 7 * u, yb - 88 * u, tx + 7 * u, yb - 78 * u, fill=lit, outline=K, w=1)
        d.pieslice([(tx - 7 * u) * S, (yb - 98 * u) * S, (tx + 7 * u) * S, (yb - 78 * u) * S], 180, 360, fill=R, outline=K, width=S)
        line(d, [(tx, yb - 98 * u), (tx, yb - 110 * u)], Wh, 1); line(d, [(tx - 3 * u, yb - 106 * u), (tx + 3 * u, yb - 106 * u)], Wh, 1)
    # dome behind the nave
    d.pieslice([(cx - 22 * u) * S, (yb - 100 * u) * S, (cx + 22 * u) * S, (yb - 44 * u) * S], 180, 360, fill=lit, outline=K, width=S)
    for k in range(-3, 4):
        d.arc([(cx - abs(k) * 7 * u) * S - 1, (yb - 100 * u) * S, (cx + abs(k) * 7 * u) * S + 1, (yb - 44 * u) * S], 180, 360, fill=ORANGE, width=S)
    rect(d, cx - 5 * u, yb - 108 * u, cx + 5 * u, yb - 99 * u, fill=lit, outline=K, w=.9); line(d, [(cx, yb - 108 * u), (cx, yb - 118 * u)], Wh, 1); line(d, [(cx - 3 * u, yb - 114 * u), (cx + 3 * u, yb - 114 * u)], Wh, 1)
    # façade
    poly(d, [(cx - 21 * u, yb), (cx - 21 * u, yb - 56 * u), (cx - 12 * u, yb - 66 * u), (cx, yb - 72 * u), (cx + 12 * u, yb - 66 * u), (cx + 21 * u, yb - 56 * u), (cx + 21 * u, yb)], fill=lit, outline=K, w=1.1)
    rect(d, cx - 6 * u, yb - 24 * u, cx + 6 * u, yb, fill=K); d.pieslice([(cx - 6 * u) * S, (yb - 30 * u) * S, (cx + 6 * u) * S, (yb - 18 * u) * S], 180, 360, fill=K)
    circ(d, cx, yb - 48 * u, 6 * u, fill=SKY, outline=K, w=1)
    for a in range(8): line(d, [(cx, yb - 48 * u), (cx + 6 * u * math.cos(a * math.pi / 4), yb - 48 * u + 6 * u * math.sin(a * math.pi / 4))], K, .7)
    for sx in (-1, 1):
        for xx in (10, 16): line(d, [(cx + sx * xx * u, yb), (cx + sx * xx * u, yb - 38 * u)], ORANGE, 1.4)
        rect(d, cx + sx * 13 * u - 2.4 * u, yb - 34 * u, cx + sx * 13 * u + 2.4 * u, yb - 22 * u, fill=K)
    line(d, [(cx - 21 * u, yb - 38 * u), (cx + 21 * u, yb - 38 * u)], ORANGE, 1.4)

# rows back to front
y = 232; base = 17; first = True
while y < 640:
    depth = (y - 232) / 400
    x = -rnd.uniform(0, base)
    drew_church = False
    while x < 410:
        w = base * rnd.uniform(.8, 1.5); h = base * rnd.uniform(.9, 1.9)
        yb = y + 7 * math.sin(x / 55 + y / 40) * (1 - depth)
        if not drew_church and 258 <= y < 258 + base * .9 and x > 150:
            church(215, yb + 4, .72); drew_church = True; x = 215 + 30
            continue
        if yb - h * .5 > ytop(x + w / 2):
            house(x, yb, w, h, depth)
        x += w * 1.24 + (rnd.uniform(2, base * .5) if rnd.random() < .2 else 0)
    # street lamps between rows
    for k in range(int(3 + depth * 2)):
        lx = rnd.uniform(0, 400)
        if y + 3 > ytop(lx) + 12:
            circ(d, lx, y + 2 - base * .5, 2.5 + base * .12, fill=LAMP); circ(d, lx, y + 2 - base * .5, 1 + base * .04, fill=Y)
            line(d, [(lx, y + 2 - base * .5), (lx, y + 3)], K, .9)
    y += base * .95; base *= 1.155

# --- foreground terrace: parapet, lilies, cat ------------------------------------------------
rect(d, 0, 566, 400, 600, fill=K); line(d, [(0, 566), (400, 566)], DUSK, 1.6)
for x in range(0, 400, 16):
    rect(d, x + 1, 572, x + 15, 596, outline=NAVY, w=.9)
# pot of calla lilies
poly(d, [(300, 566), (332, 566), (327, 538), (305, 538)], fill=DKR, outline=K, w=1.2); rect(d, 302, 534, 330, 540, fill=R, outline=K, w=1)
for tx, ty, an in [(296, 478, -.5), (318, 462, 0), (340, 484, .5)]:
    line(d, bez((316, 536), (316, 516), (tx, ty + 34), (tx, ty + 14)), G, 2.2)
    cup = rot([(tx - 9, ty + 2), (tx - 6, ty - 8), (tx + 4, ty - 17), (tx + 9, ty + 1), (tx + 4, ty + 12), (tx, ty + 17), (tx - 5, ty + 11)], an, (tx, ty))
    poly(d, cup, fill=Wh, outline=K, w=1); line(d, rot([(tx, ty + 8), (tx + 1, ty - 6)], an, (tx, ty)), Y, 2)
for tx, ty in [(286, 520), (348, 516)]:
    poly(d, bez((316, 538), (300 if tx < 316 else 332, 520), (tx, ty + 6), (tx, ty), 10) + bez((tx, ty), (tx + (8 if tx < 316 else -8), ty + 14), (316, 530), (316, 538), 10), fill=G, outline=K, w=.9)
# cat on the wall
cx, cy = 96, 566
poly(d, bez((cx - 22, cy), (cx - 26, cy - 30), (cx - 2, cy - 40), (cx + 6, cy - 34), 14) + [(cx + 4, cy - 50), (cx + 10, cy - 43), (cx + 18, cy - 43), (cx + 24, cy - 50), (cx + 23, cy - 36)] + bez((cx + 23, cy - 36), (cx + 26, cy - 24), (cx + 16, cy - 20), (cx + 18, cy), 10), fill=K, outline=DUSK, w=1.3)
line(d, bez((cx - 20, cy - 3), (cx - 44, cy - 2), (cx - 46, cy - 20), (cx - 36, cy - 26), 12), DUSK, 5); line(d, bez((cx - 20, cy - 3), (cx - 44, cy - 2), (cx - 46, cy - 20), (cx - 36, cy - 26), 12), K, 3)
circ(d, cx + 10, cy - 37, 1.7, fill=Y); circ(d, cx + 18, cy - 37, 1.7, fill=Y)
save(im)
