"""Evening — Zhang Heng's seismoscope (AD 132): a bronze jar, eight dragons each holding
a ball, eight toads waiting underneath. We stand to the south, so west is on the left —
and the west dragon has just let go. (In 138 it did exactly this; days later a rider came
in from Longxi, to the west, with news of the earthquake nobody in Luoyang had felt.)"""
import math, random
from common import *
random.seed(132)
CREAM = mix(Y, WH, 0.72)
img, d = canvas(WH)
CX = 200
FLOOR = 452

# ------------------------------------------------------------ wall: the shock arriving, ring after ring, from the west
EX, EY = -150, 690
for i, r in enumerate(range(120, 900, 11)):
    pts = []
    for k in range(0, 200):
        a = -math.pi / 2 - 0.5 + k * 0.011
        rr = r + 1.6 * math.sin(k * 0.55 + i) * (1 if i % 3 else 2.2)
        pts.append((EX + rr * math.cos(a), EY + rr * math.sin(a)))
    d.line(pts, fill=R if i % 3 == 0 else mix(R, WH, 0.45))
# wainscot
d.rectangle([0, 404, W, FLOOR], fill=mix(R, K, 0.55))
for x in range(0, W, 16):
    d.rectangle([x + 2, 410, x + 13, FLOOR - 6], outline=R)
    d.line([(x + 7, 414), (x + 7, FLOOR - 10)], fill=R)
d.line([(0, 404), (W, 404)], fill=K, width=2)

# ------------------------------------------------------------ west window: dusk over the Qinling, where the shock came from
wx0, wy0, wx1, wy1 = 14, 34, 104, 168
d.rectangle([wx0 - 5, wy0 - 5, wx1 + 5, wy1 + 5], fill=mix(R, K, 0.55), outline=K)
vgrad(img, (wx0, wy0, wx1 + 1, wy1 + 1), [(0, B), (0.35, mix(B, R, 0.5)), (0.6, R), (0.85, mix(R, Y, 0.6)), (1, Y)])
d.pieslice([44, 136, 80, 172], 180, 360, fill=Y)
for base, amp, col, sd in [(wy1, 34, mix(B, K, 0.3), 1), (wy1, 18, K, 5)]:
    pts = [(wx0, wy1)]
    for x in range(wx0, wx1 + 1, 2):
        pts.append((x, base - amp * (0.45 + 0.3 * math.sin(x / 13 + sd) + 0.25 * math.sin(x / 5.1 + sd * 2))))
    pts.append((wx1, wy1)); d.polygon(pts, fill=col)
for x in (wx0 + 30, wx0 + 60):                               # lattice
    d.line([(x, wy0), (x, wy1)], fill=K, width=2)
for y in (wy0 + 45, wy0 + 90):
    d.line([(wx0, y), (wx1, y)], fill=K, width=2)
for x in range(wx0, wx1, 30):
    for y in range(wy0, wy1 - 1, 45):
        d.rectangle([x + 9, y + 15, x + 21, y + 30], outline=K)
d.rectangle([wx0, wy0, wx1, wy1], outline=K)
put_glyph(img, "西", 59, 184, 15, R)

# ------------------------------------------------------------ floor / dais
d.rectangle([0, FLOOR, W, H], fill=R)
for i, y in enumerate([FLOOR, 462, 476, 496, 524, 562]):
    d.line([(0, y), (W, y)], fill=mix(R, K, 0.6))
for x in range(-300, 720, 40):
    d.line([(200 + (x - 200) * 0.55, FLOOR), (x, H)], fill=mix(R, K, 0.6))
# round black-lacquer dais, fret on its edge
DY = 492
d.ellipse([CX - 186, DY - 34 + 14, CX + 186, DY + 34 + 14], fill=mix(R, K, 0.8))
d.ellipse([CX - 186, DY - 34 + 10, CX + 186, DY + 34 + 10], fill=K)
d.rectangle([CX - 186, DY, CX + 186, DY + 10], fill=K)
d.ellipse([CX - 186, DY - 34, CX + 186, DY + 34], fill=K, outline=Y)
d.ellipse([CX - 176, DY - 30, CX + 176, DY + 30], outline=R)
for a in range(185, 356, 6):
    x = CX + 186 * math.cos(math.radians(a)); y = DY + 34 * math.sin(math.radians(a)) * -1
    d.line([(x, y + 3), (x, y + 8)], fill=Y) if y > DY else None
for k in range(-22, 23):
    x = CX + k * 8
    yy = DY + 34 * math.sqrt(max(0, 1 - (k * 8 / 186) ** 2))
    d.line([(x, yy + 2), (x, yy + 8), (x + 4, yy + 8), (x + 4, yy + 4)], fill=Y)

# ------------------------------------------------------------ the vessel
TOPB, BOT = 212, 432
def hw(y):
    if y < 205:
        return 68 * math.sqrt(max(0.0, 1 - ((205 - y) / 58.0) ** 2))
    if y < TOPB:
        return 72
    if y <= BOT:
        return 70 + 40 * math.sin(math.pi * (y - TOPB) / 220.0 * 0.92) ** 0.85
    return 80 + (y - BOT) * 0.9
def bx(theta, y):
    return CX + hw(y) * math.sin(math.radians(theta))
LG = mix(G, WH, 0.45); DG = mix(G, K, 0.5); DDG = mix(G, K, 0.78)
for y in range(148, 446):
    h_ = hw(y)
    for (t0, t1, col) in [(-90, -62, DG), (-62, -48, G), (-48, -30, LG), (-30, 28, G), (28, 55, DG), (55, 90, DDG)]:
        d.line([(bx(t0, y), y), (bx(t1, y), y)], fill=col)
# silhouette outline
left = [(CX - hw(y), y) for y in range(148, 446)]; right = [(CX + hw(y), y) for y in range(148, 446)]
d.line(left, fill=K, width=2); d.line(right, fill=K, width=2)
d.line([left[-1], right[-1]], fill=K, width=2)
# knob on the lid: a small coiled dragon reduced to a finial
d.polygon([(CX - 9, 150), (CX - 6, 136), (CX + 6, 136), (CX + 9, 150)], fill=G, outline=K)
d.ellipse([CX - 13, 118, CX + 13, 140], fill=Y, outline=K)
d.ellipse([CX - 7, 123, CX + 7, 135], outline=R); d.ellipse([CX - 2, 127, CX + 2, 131], fill=R)

def band(y0, y1, fill=None):
    if fill:
        for y in range(y0, y1 + 1):
            d.line([(CX - hw(y) + 1, y), (CX + hw(y) - 1, y)], fill=fill)
    d.line([(CX - hw(y0), y0), (CX + hw(y0), y0)], fill=K)
    d.line([(CX - hw(y1), y1), (CX + hw(y1), y1)], fill=K)
def cell_line(th0, th1, y0, y1, uv, fill, width=1):
    pts = [(bx(th0 + (th1 - th0) * u, y0 + (y1 - y0) * v), y0 + (y1 - y0) * v) for u, v in uv]
    d.line(pts, fill=fill, width=width)
SPIRAL = [(0.05, 0.95), (0.05, 0.08), (0.92, 0.08), (0.92, 0.78), (0.3, 0.78), (0.3, 0.36), (0.66, 0.36), (0.66, 0.56), (0.48, 0.56)]
def leiwen(y0, y1, step, fill, flip=False):
    th = -90; i = 0
    while th < 90:
        uv = SPIRAL if (i % 2 == 0) != flip else [(1 - u, 1 - v) for u, v in SPIRAL]
        if math.cos(math.radians(th + step / 2)) > 0.16:
            cell_line(th, th + step, y0 + 2, y1 - 2, uv, fill)
        th += step; i += 1
# lid: radiating petals and a ring of studs
for th in range(-84, 90, 12):
    d.line([(bx(th * 0.25, 152), 152), (bx(th, 200), 200)], fill=K)
    d.line([(bx(th * 0.25 + 1.5, 152), 153), (bx(th + 5, 198), 198)], fill=Y)
for y_, n in [(176, 9), (192, 13)]:
    for i in range(n):
        th = -80 + i * 160 / (n - 1)
        x = bx(th, y_); 
        d.ellipse([x - 2, y_ - 2, x + 2, y_ + 2], fill=Y, outline=K)
# rim
band(205, TOPB, Y)
for th in range(-88, 90, 4):
    d.line([(bx(th, 206), 206), (bx(th, 211), 211)], fill=K)
# band A: thunder-pattern
band(218, 238, DDG); leiwen(218, 238, 11.25, Y)
# band of direction characters over each dragon — 南 faces us
band(238, 239)
# band B: hanging blades
band(338, 372, None)
th = -90
while th < 90:
    c = math.cos(math.radians(th + 5.6))
    if c > 0.12:
        pts = [(bx(th, 339), 339), (bx(th + 11.25, 339), 339), (bx(th + 5.6, 371), 371)]
        d.polygon(pts, fill=DDG, outline=K)
        if c > 0.3:
            d.line([(bx(th + 5.6, 344), 344), (bx(th + 5.6, 362), 362)], fill=Y)
            d.line([(bx(th + 3, 344), 344), (bx(th + 8.2, 344), 344)], fill=Y)
    th += 11.25
# band C: thunder-pattern again, red-inlaid
band(380, 398, DDG); leiwen(380, 398, 9, R, flip=True)
# belly: fish-scale ground between the dragons, and the lower body
for row, y in enumerate(range(404, 430, 7)):
    for th in range(-86 + (row % 2) * 5, 88, 10):
        if math.cos(math.radians(th)) > 0.2:
            x = bx(th, y); w = 5 * math.cos(math.radians(th)) + 1
            d.arc([x - w, y - 5, x + w, y + 5], 0, 180, fill=K)
band(432, 445, Y)
for th in range(-88, 90, 6):
    d.line([(bx(th, 433), 433), (bx(th + 3, 444), 444)], fill=K)
# vertical flanges between the dragons
for th in (-67.5, -22.5, 22.5, 67.5):
    pts = [(bx(th, y), y) for y in range(240, 338, 3)]
    d.line(pts, fill=K, width=3); d.line(pts, fill=Y, width=1)
    for (x, y) in pts[2::5]:
        d.line([(x - 3, y), (x + 3, y)], fill=K)

# ------------------------------------------------------------ toads (behind first, front last)
def toad_profile(x, y, face, s=1.0):
    """squat toad seen side-on, head thrown back, mouth open to the sky. face = +1 looks right."""
    f = face
    d.ellipse([x - 24 * s, y - 15 * s, x + 20 * s, y + 9 * s], fill=G, outline=K)                      # body
    d.polygon([(x - f * 20 * s, y + 2 * s), (x - f * 30 * s, y + 9 * s), (x - f * 14 * s, y + 10 * s)], fill=G, outline=K)  # haunch
    d.ellipse([x - f * 26 * s - 7 * s, y + 4 * s, x - f * 26 * s + 9 * s, y + 11 * s], fill=DG, outline=K)
    d.line([(x + f * 8 * s, y + 4 * s), (x + f * 13 * s, y + 11 * s)], fill=K, width=2)                # foreleg
    d.ellipse([x + f * 13 * s - 5 * s, y + 8 * s, x + f * 13 * s + 5 * s, y + 12 * s], fill=G, outline=K)
    # head: two jaws opening upward
    hx, hy = x + f * 12 * s, y - 10 * s
    d.polygon([(hx - f * 6 * s, hy + 4 * s), (hx - f * 9 * s, hy - 15 * s), (hx - f * 1 * s, hy - 4 * s)], fill=G, outline=K)
    d.polygon([(hx - f * 2 * s, hy + 2 * s), (hx + f * 15 * s, hy - 9 * s), (hx + f * 10 * s, hy + 5 * s)], fill=G, outline=K)
    d.polygon([(hx - f * 7 * s, hy - 11 * s), (hx - f * 1 * s, hy - 3 * s), (hx + f * 12 * s, hy - 7 * s)], fill=R, outline=K)  # the mouth
    d.ellipse([hx - f * 11 * s - 3, hy - 9 * s - 3, hx - f * 11 * s + 3, hy - 9 * s + 3], fill=Y, outline=K); d.point((hx - f * 11 * s, hy - 9 * s), fill=K)
    for (wx_, wy_) in [(-10, -6), (-2, -9), (-14, 0), (2, -2), (-6, 2), (8, -7), (-18, -5)]:           # warts
        d.point((x + f * wx_ * s, y + wy_ * s), fill=Y); d.point((x + f * wx_ * s + 1, y + wy_ * s), fill=K)
def toad_back(x, y, s=1.0):
    """the south toad, seen from behind, mouth a red O"""
    d.ellipse([x - 26 * s, y - 12 * s, x + 26 * s, y + 14 * s], fill=G, outline=K)
    for sx in (-1, 1):
        d.ellipse([x + sx * 24 * s - 9 * s, y + 4 * s, x + sx * 24 * s + 9 * s, y + 16 * s], fill=DG, outline=K)
        d.ellipse([x + sx * 11 * s - 4, y - 21 * s - 4, x + sx * 11 * s + 4, y - 21 * s + 4], fill=Y, outline=K)
    d.ellipse([x - 16 * s, y - 24 * s, x + 16 * s, y - 4 * s], fill=G, outline=K)
    d.ellipse([x - 11 * s, y - 22 * s, x + 11 * s, y - 10 * s], fill=R, outline=K)
    d.line([(x, y - 3 * s), (x, y + 12 * s)], fill=DG)
    for (wx_, wy_) in [(-12, 2), (-6, 8), (7, 3), (14, 8), (-18, 7), (3, 10), (11, -1), (-9, -2)]:
        d.point((x + wx_ * s, y + wy_ * s), fill=Y); d.point((x + wx_ * s + 1, y + wy_ * s), fill=K)
TR = 150
tpos = {th: (CX + TR * math.sin(math.radians(th)), DY - 6 + 26 * math.cos(math.radians(th))) for th in (-90, -45, 0, 45, 90)}
toad_profile(*tpos[-90], face=1, s=0.9); toad_profile(*tpos[90], face=-1, s=0.9)

# ------------------------------------------------------------ dragons
def dragon(theta, label, holding=True):
    c = math.cos(math.radians(theta)); s_ = math.sin(math.radians(theta))
    wide = 0.45 + 0.55 * c                    # foreshortening of things lying on the surface
    out = s_                                  # how far the head leans out past the wall
    x0 = bx(theta, 246)
    # label plaque
    px = bx(theta, 228)
    if c > 0.3:
        d.rectangle([px - 8 * wide - 1, 220, px + 8 * wide + 1, 237], fill=Y, outline=K)
        m = glyph_mask(label, 14)
        m2 = m.resize((max(4, int(m.width * wide)), m.height), Image.NEAREST)
        img.paste(K, (int(px - m2.width / 2), int(228.5 - m2.height / 2)), m2)
    # body: a wavy ridge down the wall with scales, then the neck swinging outward
    spine = []
    for i in range(0, 21):
        t = i / 20.0
        y = 244 + t * 62
        x = bx(theta, y) + 5 * wide * math.sin(t * 9) + out * 10 * t ** 2
        spine.append((x, y))
    hx, hy = spine[-1]
    hx += out * 6
    d.line(spine, fill=K, width=int(9 * wide) + 5)
    d.line(spine, fill=Y, width=int(9 * wide) + 2)
    d.line(spine, fill=G, width=max(1, int(9 * wide) - 1))
    for (x, y) in spine[1:-1:2]:               # dorsal fins
        d.line([(x - 4 * wide - 2, y), (x + 4 * wide + 2, y)], fill=K)
    # legs gripping the wall
    for (yy, sg) in [(258, -1), (258, 1), (286, -1), (286, 1)]:
        xx = bx(theta, yy) + 5 * wide * math.sin((yy - 244) / 62 * 9)
        d.line([(xx, yy), (xx + sg * 12 * wide, yy - 5), (xx + sg * 15 * wide, yy + 2)], fill=K, width=2)
        for k in (-2, 0, 2):
            d.line([(xx + sg * 15 * wide, yy + 2), (xx + sg * 15 * wide + k, yy + 6)], fill=Y)
    # head: direction of the snout
    vx, vy = out * 0.75, 1.0
    n = math.hypot(vx, vy); vx, vy = vx / n, vy / n
    nx, ny = vy, -vx                           # across the head
    hwid = 8 + 5 * wide
    def Pt(along, across):
        return (hx + vx * along + nx * across, hy + vy * along + ny * across)
    if abs(theta) < 80:
        # seen from in front / three-quarter: a wedge with two eyes, horns sweeping back, jaws gaping at us
        d.line([Pt(-2, -hwid * 0.7), Pt(-16, -hwid * 1.3)], fill=K, width=3); d.line([Pt(-2, hwid * 0.7), Pt(-16, hwid * 1.3)], fill=K, width=3)
        d.line([Pt(-2, -hwid * 0.7), Pt(-15, -hwid * 1.25)], fill=Y); d.line([Pt(-2, hwid * 0.7), Pt(-15, hwid * 1.25)], fill=Y)
        d.polygon([Pt(-5, -hwid), Pt(-5, hwid), Pt(10, hwid * 0.95), Pt(24, hwid * 0.6), Pt(24, -hwid * 0.6), Pt(10, -hwid * 0.95)], fill=G, outline=K)
        d.polygon([Pt(13, -hwid * 0.72), Pt(13, hwid * 0.72), Pt(23, hwid * 0.5), Pt(23, -hwid * 0.5)], fill=R, outline=K)      # open mouth
        for a_ in (-0.5, -0.17, 0.17, 0.5):                                                                                    # teeth
            d.line([Pt(13, hwid * a_ * 1.2), Pt(16, hwid * a_ * 1.2)], fill=WH)
        for sg in (-1, 1):
            ex, ey = Pt(3, sg * hwid * 0.5)
            d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=Y, outline=K); d.point((ex, ey), fill=K)
            d.line([Pt(8, sg * hwid * 0.3), Pt(11, sg * hwid * 0.3)], fill=K)                                                  # nostrils
            wsk = bez(Pt(10, sg * hwid), Pt(16, sg * (hwid + 8)), Pt(26, sg * (hwid + 10)), Pt(30, sg * (hwid + 3)), 8)        # whiskers
            d.line(wsk, fill=K)
        bxy = Pt(21, 0)
    else:
        # in profile on the silhouette: upper and lower jaw, wide open
        sg = 1 if theta > 0 else -1
        d.line([Pt(-2, -sg * 6), Pt(-18, -sg * 12)], fill=K, width=3); d.line([Pt(-2, -sg * 6), Pt(-17, -sg * 12)], fill=Y)
        d.polygon([Pt(-6, -sg * 8), Pt(-6, sg * 8), Pt(8, sg * 8), Pt(8, -sg * 8)], fill=G, outline=K)
        d.polygon([Pt(6, -sg * 8), Pt(28, -sg * 10), Pt(24, -sg * 4), Pt(8, -sg * 1)], fill=G, outline=K)                      # upper jaw (outer side)
        d.polygon([Pt(6, sg * 8), Pt(24, sg * 10), Pt(21, sg * 5), Pt(8, sg * 2)], fill=G, outline=K)                          # lower jaw
        d.polygon([Pt(8, -sg * 1), Pt(23, -sg * 4), Pt(20, sg * 5), Pt(8, sg * 2)], fill=R)
        ex, ey = Pt(2, -sg * 3)
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=Y, outline=K); d.point((ex, ey), fill=K)
        d.line(bez(Pt(26, -sg * 10), Pt(34, -sg * 16), Pt(40, -sg * 10), Pt(38, -sg * 4), 8), fill=K)
        bxy = Pt(17, sg * 1)
    if holding:
        d.ellipse([bxy[0] - 6, bxy[1] - 6, bxy[0] + 6, bxy[1] + 6], fill=Y, outline=K)
        d.arc([bxy[0] - 4, bxy[1] - 4, bxy[0] + 3, bxy[1] + 3], 180, 280, fill=WH)
    return bxy
dragon(-90, "西", holding=False)
dragon(90, "東")
dragon(-45, "坤"); dragon(45, "巽")
mouth = dragon(0, "南")

# ------------------------------------------------------------ front toads, and the ball that fell
toad_profile(*tpos[-45], face=1, s=1.05); toad_profile(*tpos[45], face=-1, s=1.05)
toad_back(tpos[0][0], tpos[0][1] + 6, s=1.1)
# west ball: in the air between the dragon's jaw and the toad's mouth
tx_, ty_ = tpos[-90]
fx, fy = tx_ + 14, ty_ - 92
for k in range(1, 5):
    d.arc([fx - 6, fy - 6 - k * 13, fx + 6, fy + 6 - k * 13], 200, 340, fill=K if k % 2 else R)
d.ellipse([fx - 7, fy - 7, fx + 7, fy + 7], fill=Y, outline=K, width=2)
d.arc([fx - 4, fy - 4, fx + 3, fy + 3], 180, 280, fill=WH)
for a in (200, 230, 310, 340):
    ca, sa = math.cos(math.radians(a)), -math.sin(math.radians(a))
    d.line([(fx + 10 * ca, fy + 10 * sa), (fx + 16 * ca, fy + 16 * sa)], fill=K)

# ------------------------------------------------------------ lamp, right: evening
lx = 364
d.line([(lx, 300), (lx, 478)], fill=K, width=3); d.line([(lx - 1, 300), (lx - 1, 478)], fill=Y)
d.polygon([(lx - 16, 486), (lx - 5, 474), (lx + 5, 474), (lx + 16, 486)], fill=K)
for y in (340, 390, 440):
    d.ellipse([lx - 4, y - 3, lx + 4, y + 3], fill=Y, outline=K)
d.polygon([(lx - 15, 290), (lx + 15, 290), (lx + 9, 302), (lx - 9, 302)], fill=Y, outline=K)
d.polygon([(lx, 262), (lx + 6, 280), (lx, 290), (lx - 6, 280)], fill=R, outline=K)
d.polygon([(lx, 272), (lx + 3, 282), (lx, 288), (lx - 3, 282)], fill=Y)
for r in (22, 30, 38):
    for a in range(200, 341, 10):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.point((lx + r * ca, 278 + r * sa), fill=R)

# ------------------------------------------------------------ slip, seal, caption
d.rectangle([346, 26, 374, 178], fill=WH, outline=K); d.rectangle([348, 28, 372, 176], outline=G)
vtext(img, "候風地動儀", 360, 34, 24, K, gap=4)
seal(img, 349, 186, size=11)
d.rectangle([0, 546, W, H], fill=K)
d.line([(0, 549), (W, 549)], fill=Y)
tracked(d, (200, 555), "THE EARTHQUAKE WEATHERCOCK", font(12, "serifb"), Y, track=2)
d.text((200, 572), "Zhang Heng, Luoyang, AD 132.  A ball has dropped:", font=font(11, "serifi"), fill=WH, anchor="ma")
d.text((200, 584), "somewhere to the west, the ground has moved.", font=font(11, "serifi"), fill=WH, anchor="ma")
finish(img)
