"""Midday — Papel picado. Seven strings of cut-paper flags against a noon sky."""
import math, random
from PIL import Image, ImageDraw
from lib import *
rnd = random.Random(1886)
im, d = canvas(B)

def reg(n, r, cx, cy, a0=0):
    return [(cx + r * math.cos(a0 + i * 2 * math.pi / n), cy + r * math.sin(a0 + i * 2 * math.pi / n)) for i in range(n)]

def petal(m, cx, cy, a, r0, r1, wd):
    """teardrop hole pointing outward from (cx,cy) at angle a"""
    pts = []
    for i in range(13):
        t = i / 12; rr = r0 + (r1 - r0) * t; w = wd * math.sin(t * math.pi) ** .8
        pts.append((cx + rr * math.cos(a) - w * math.sin(a), cy + rr * math.sin(a) + w * math.cos(a)))
    for i in range(12, -1, -1):
        t = i / 12; rr = r0 + (r1 - r0) * t; w = -wd * math.sin(t * math.pi) ** .8
        pts.append((cx + rr * math.cos(a) - w * math.sin(a), cy + rr * math.sin(a) + w * math.cos(a)))
    m.polygon(pts, fill=0)

def m_sun(m, cx, cy, r):
    for i in range(16):
        a = i * math.pi / 8
        m.polygon([(cx + r * .5 * math.cos(a - .13), cy + r * .5 * math.sin(a - .13)), (cx + r * (1 if i % 2 == 0 else .8) * math.cos(a), cy + r * (1 if i % 2 == 0 else .8) * math.sin(a)), (cx + r * .5 * math.cos(a + .13), cy + r * .5 * math.sin(a + .13))], fill=0)
    m.ellipse([cx - r * .4, cy - r * .4, cx + r * .4, cy + r * .4], fill=0)
    m.ellipse([cx - r * .3, cy - r * .3, cx + r * .3, cy + r * .3], fill=255)
    for sx in (-1, 1):
        m.ellipse([cx + sx * r * .12 - r * .05, cy - r * .1, cx + sx * r * .12 + r * .05, cy], fill=0)
    m.arc([cx - r * .16, cy - r * .1, cx + r * .16, cy + r * .18], 20, 160, fill=0, width=max(2, int(r * .05)))

def m_flower(m, cx, cy, r):
    for i in range(8):
        petal(m, cx, cy, i * math.pi / 4, r * .22, r, r * .17)
    for i in range(8):
        petal(m, cx, cy, i * math.pi / 4 + math.pi / 8, r * .6, r * .98, r * .06)
    m.ellipse([cx - r * .14, cy - r * .14, cx + r * .14, cy + r * .14], fill=0)

def m_star(m, cx, cy, r):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * .42
        pts.append((cx + rr * math.cos(-math.pi / 2 + i * math.pi / 5), cy + rr * math.sin(-math.pi / 2 + i * math.pi / 5)))
    m.polygon(pts, fill=0)
    m.polygon([(cx + (x - cx) * .55, cy + (y - cy) * .55) for x, y in pts], fill=255)
    m.ellipse([cx - r * .12, cy - r * .12, cx + r * .12, cy + r * .12], fill=0)
    for i in range(5):
        a = -math.pi / 2 + math.pi / 5 + i * 2 * math.pi / 5
        petal(m, cx, cy, a, r * .62, r * 1.0, r * .09)

def m_heart(m, cx, cy, r):
    def heart(k):
        return [(cx + k * r * .062 * 16 * math.sin(t) ** 3, cy - k * r * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) - r * .05) for t in [i * math.pi / 30 for i in range(60)]]
    m.polygon(heart(1), fill=0); m.polygon(heart(.72), fill=255); m.polygon(heart(.42), fill=0)
    for i in range(7):
        petal(m, cx, cy + r * .1, math.pi + i * math.pi / 6, r * 1.12, r * 1.4, r * .06)

def m_dove(m, cx, cy, r):
    body = [(-1, -.1), (-.6, -.3), (-.2, -.25), (.2, -.5), (.55, -.55), (.75, -.4), (1.0, -.38), (.78, -.28), (.6, 0), (.3, .3), (-.2, .35), (-.6, .2), (-1.05, .45), (-.8, .1)]
    m.polygon([(cx + x * r, cy + y * r) for x, y in body], fill=0)
    wing = [(-.35, -.2), (-.1, -1.0), (.15, -.85), (.1, -.6), (.3, -.55), (.2, -.2)]
    m.polygon([(cx + x * r, cy + y * r) for x, y in wing], fill=0)
    m.polygon([(cx + x * r * .6 - .02 * r, cy + y * r * .6 - .12 * r) for x, y in wing], fill=255)
    m.ellipse([cx + .56 * r, cy - .47 * r, cx + .66 * r, cy - .37 * r], fill=255)
    for i in range(5):
        petal(m, cx, cy + r * .2, math.pi * .15 + i * math.pi * .175, r * .75, r * 1.05, r * .06)

def m_calla(m, cx, cy, r):
    rim = []
    for i in range(48):
        th = i / 48 * 2 * math.pi
        dl = (th - 1.5 * math.pi + math.pi) % (2 * math.pi) - math.pi
        rr = (.62 + .1 * math.cos(dl)) * (1 + .6 * math.exp(-(dl / .3) ** 2))
        rim.append((cx + r * rr * math.cos(th), cy + r * (rr * math.sin(th) - .1)))
    m.polygon(rim, fill=0)
    m.polygon([(cx - r * .45, cy + r * .35), (cx, cy + r * 1.05), (cx + r * .45, cy + r * .35), (cx, cy + r * .6)], fill=0)
    m.rounded_rectangle([cx - r * .08, cy - r * .5, cx + r * .08, cy + r * .3], radius=r * .08, fill=255)
    for sx in (-1, 1):
        petal(m, cx + sx * r * .1, cy + r * .95, math.pi / 2 - sx * 1.05, r * .1, r * .85, r * .16)

MOTIFS = [m_sun, m_flower, m_star, m_heart, m_dove, m_calla]

def banner(w, h, col, motif):
    """returns RGBA image (3x) of one flag"""
    Wp, Hp = int(w * S), int(h * S)
    m = Image.new("L", (Wp, Hp), 255); md = ImageDraw.Draw(m)
    u = Wp / 100
    # scalloped foot
    n = 7; sw = Wp / n
    md.rectangle([0, Hp - sw * .5, Wp, Hp], fill=0)
    for i in range(n):
        md.ellipse([i * sw + u * .6, Hp - sw * 1.0, (i + 1) * sw - u * .6, Hp - 1], fill=255)
        md.ellipse([(i + .5) * sw - 2.2 * u, Hp - sw * .62, (i + .5) * sw + 2.2 * u, Hp - sw * .62 + 4.4 * u], fill=0)
    # diamond border
    top, bot = 11 * u, Hp - sw * 1.15
    k = 9
    for i in range(k):
        x = 8 * u + i * (Wp - 16 * u) / (k - 1)
        for y in (top, bot):
            md.polygon(reg(4, 3.6 * u, x, y), fill=0)
    kk = max(3, int((bot - top) / (10.5 * u)))
    for j in range(1, kk):
        y = top + j * (bot - top) / kk
        for x in (8 * u, Wp - 8 * u):
            md.polygon(reg(4, 3.6 * u, x, y), fill=0)
    # inner rule of slits
    for i in range(k - 1):
        x = 8 * u + (i + .5) * (Wp - 16 * u) / (k - 1)
        for y in (top + 6.5 * u, bot - 6.5 * u):
            md.rounded_rectangle([x - 3.2 * u, y - .9 * u, x + 3.2 * u, y + .9 * u], radius=u, fill=0)
    cx, cy = Wp / 2, (top + bot) / 2
    r = min(Wp * .27, (bot - top) * .33)
    motif(md, cx, cy, r)
    # corner fans + side leaves
    for sx in (-1, 1):
        for sy in (-1, 1):
            ox, oy = cx + sx * (Wp / 2 - 14 * u), cy + sy * ((bot - top) / 2 - 12 * u)
            base = math.atan2(-sy, -sx)
            for q in (-.5, 0, .5):
                petal(md, ox, oy, base + q, 2 * u, 11 * u, 2.2 * u)
        petal(md, cx + sx * (r + 5 * u), cy, math.pi / 2, -9 * u, 9 * u, 2.4 * u) if Wp / 2 - r > 24 * u else None
    out = Image.new("RGBA", (Wp, Hp), col + (255,))
    # folded-over top hem, a shade darker
    ImageDraw.Draw(out).rectangle([0, 0, Wp, 4.2 * u], fill=mix(col, K, .3) + (255,))
    out.putalpha(m)
    return out

COLS = [R, Y, G, Wh, PINK, ORANGE, LIME]
rows = [(10, 38), (50, 48), (100, 60), (164, 74), (244, 90), (342, 108), (462, 132)]
ci = 0; mi = 0
for ri, (y0, bw) in enumerate(rows):
    bh = bw * .92; sag = bw * .22; tilt = (-1) ** ri * bw * .06
    def sy(x):
        return y0 + sag * (1 - ((x - 200) / 250) ** 2) + tilt * (x - 200) / 200
    line(d, [(x, sy(x)) for x in range(-10, 411, 6)], Wh, max(.8, bw / 70))
    gap = bw * 1.07; x = -rnd.uniform(.1, .9) * bw
    ci += 2
    while x < 400:
        col = COLS[ci % len(COLS)]; ci += 1
        b = banner(bw, bh, col, MOTIFS[mi % len(MOTIFS)]); mi += 1 + (ri % 2)
        slope = (sy(x + bw) - sy(x)) / bw
        b = b.rotate(-math.degrees(math.atan(slope)) + rnd.uniform(-2.5, 2.5), expand=True, resample=Image.BICUBIC)
        # faint shadow so overlapping papers separate
        im.paste(b, (int(x * S), int((sy(x + bw / 2) - 1) * S) - (b.height - int(bh * S)) // 2), b)
        x += gap
save(im)
