"""Afternoon: a cutaway through the ice — a sledge on a snow bridge, and everything underneath it."""
import math, random
from common import *
random.seed(85)
ICE = mix(B, WH, 0.6); PALE = mix(B, WH, 0.82); DEEP = mix(B, K, 0.55); INK = mix(B, K, 0.8); BR = mix(R, K, 0.6); OR = mix(Y, R, 0.4); BUFF = mix(Y, WH, 0.5)
SURF = 104
c = C(vgrad([(0, WH), (0.17, WH), (0.26, PALE), (0.38, ICE), (0.5, B), (0.74, B), (0.9, DEEP), (1, INK)]))
surf = lambda x: SURF + 3 * math.sin(x * 0.03) + 1.5 * math.sin(x * 0.11)
# the crevasse geometry
def cl(y): return 222 + 22 * math.sin((y - SURF) / 105) - 0.06 * (y - SURF)
def hw(y):
    t = (y - SURF) / 372
    return max(0, 37 * (1 - t) ** 1.25 + 2.5 * math.sin(y * 0.21) * (1 - t) + 1.8 * math.sin(y * 0.083 + 1))
YS = [SURF - 2 + i * 2 for i in range(188)]
Lw = [(cl(y) - hw(y), y) for y in YS]; Rw = [(cl(y) + hw(y), y) for y in YS]
def dip(x, y):          # layers sag toward the crack and step across it
    d = x - cl(min(max(y, SURF), 470)); return 9 * math.exp(-abs(d) / 45) * (1 if d < 0 else 0.3) + (5 if d > 0 else 0)
# annual layers: wide near the top, thinning with depth
y = SURF + 7; k = 0
while y < 548:
    f = (y - SURF) / 440
    col = ICE if f < 0.2 else (B if f < 0.36 else (ICE if f < 0.78 else B))
    ph = k * 1.7
    pts = [(x, y + 4 * math.sin(x * 0.018 + ph * 0.13) + 1.6 * math.sin(x * 0.07 + ph) + dip(x, y)) for x in range(0, 404, 4)]
    c.line(pts, col, 0.9 if k % 5 == 0 else 0.5)
    if k in (17, 31):                                       # two ash bands from far-off eruptions
        c.line([(px, py + 1.4) for px, py in pts], BR, 1.5); c.line([(px, py + 2.8) for px, py in pts], OR, 0.7)
    y += max(3.6, 10 - 9 * f); k += 1
# firn grains above, air bubbles in the blue ice, fracture hatching in the depths
for _ in range(900):
    x, y = random.uniform(0, 400), random.uniform(SURF + 3, SURF + 95); c.circ(x, y, random.uniform(0.35, 0.7), random.choice([ICE, B, ICE]))
for _ in range(520):
    x, y = random.uniform(0, 400), random.uniform(230, 520); r = random.uniform(0.6, 1.7)
    c.ell(x, y, r, r * 1.5, 0.3, None, WH if y < 430 else ICE, 0.4)
for _ in range(240):
    x, y = random.uniform(0, 400), random.uniform(330, 540); L = random.uniform(5, 16)
    c.line([(x, y), (x + L * 0.5, y + L)], random.choice([DEEP, INK, ICE]), 0.5)
# bedrock with strata and boulders; stones plucked up into the basal ice; a meltwater lens
bed = lambda x: 556 + 9 * math.sin(x * 0.025 + 1) + 5 * math.sin(x * 0.09) + 3 * math.sin(x * 0.23)
c.poly([(x, bed(x)) for x in range(-2, 404, 3)] + [(402, 602), (-2, 602)], K)
for i in range(9):
    c.line([(x, bed(x) + 5 + i * 5.5 + 3 * math.sin(x * 0.05 + i)) for x in range(0, 404, 5)], BR if i % 2 else mix(R, K, 0.3), 0.9)
for _ in range(70):
    x = random.uniform(0, 400); y = bed(x) + random.uniform(-26, 30); r = random.uniform(1.5, 5) * (0.6 if y < bed(x) else 1)
    a0 = random.uniform(0, 6)
    c.poly([(x + r * random.uniform(0.7, 1.2) * math.cos(a0 + i), y + r * 0.75 * random.uniform(0.7, 1.2) * math.sin(a0 + i)) for i in range(6)], mix(K, WH, 0.35) if random.random() < 0.5 else BR, K, 0.5)
c.poly([(96 + 44 * math.cos(a), bed(96) - 1 + 5.5 * math.sin(a)) for a in [i * 0.3 for i in range(21)]], WH, B, 0.7)
for i in range(4): c.line([(68 + i * 6, bed(96) - 3 + i * 1.6), (124 - i * 6, bed(96) - 3 + i * 1.6)], B, 0.5)
# the crevasse itself: black throat, lit east wall with the layers showing in section, icicles and ledges
c.poly(Lw + Rw[::-1], INK)
face = [(x - min(9, hw(y) * 0.55), y) for x, y in Rw]
c.poly(Rw + face[::-1], ICE)
for i in range(4, 180, 3):
    x, y = Rw[i]; c.line([(x, y), (face[i][0], y + 2.5)], B if i % 2 else WH, 0.5)
c.line(Lw, WH, 1.0); c.line(Rw, K, 0.8); c.line(face, WH, 0.6)
for i in range(6, 150, 7):                                  # blue reflected light down the west wall
    x, y = Lw[i]; c.line([(x + 1.2, y), (x + 1.2 + min(7, hw(y) * 0.4), y + 5)], B, 0.8)
for (y0, side, L) in ((180, -1, 15), (236, 1, 12), (300, -1, 10), (352, 1, 8)):
    x0 = cl(y0) + side * hw(y0)
    c.poly([(x0, y0 - 4), (x0 - side * L, y0), (x0 - side * L * 0.7, y0 + 4), (x0, y0 + 9)], PALE, B, 0.6)
    for j in range(3):
        ix = x0 - side * L * (0.25 + 0.25 * j); c.poly([(ix - 1.3, y0 + 3), (ix + 1.3, y0 + 3), (ix, y0 + 10 + 5 * random.random())], WH)
# snow bridge with icicles
top = [(x, surf(x) - 0.5) for x in range(176, 270, 4)]
under = [(x, SURF + 5 + 6 * math.sin((x - 176) / 94 * math.pi) * -0.4 + 4) for x in range(268, 174, -4)]
c.poly(top + under, WH, B, 0.7)
for x in range(186, 262, 5):
    L = random.uniform(6, 22); c.poly([(x - 1.5, SURF + 7), (x + 1.5, SURF + 7), (x + 0.3, SURF + 7 + L)], WH, ICE, 0.3)
# ---- above ground
c.poly([(0, 0), (400, 0)] + [(x, surf(x)) for x in range(400, -4, -4)], mix(Y, WH, 0.35))
for i, (bx, bh, col) in enumerate(((60, 30, ICE), (150, 44, PALE), (250, 26, ICE), (340, 40, PALE), (400, 30, ICE))):
    pts = [(bx - bh * 2.4, 96), (bx - bh * 1.1, 96 - bh * 0.55), (bx - bh * 0.6, 96 - bh * 0.42), (bx, 96 - bh), (bx + bh * 0.7, 96 - bh * 0.5), (bx + bh * 1.2, 96 - bh * 0.62), (bx + bh * 2.5, 96)]
    c.poly(pts, col, B, 0.6)
    for j in range(7): c.line([(bx + j * 3, 96 - bh + j * 4), (bx + j * 3 + 7, 96 - bh + j * 4 + 9)], B, 0.5)
c.circ(52, 34, 15, WH, OR, 0.7)
for i in range(24):
    a = i * math.pi / 12; c.line([(52 + 19 * math.cos(a), 34 + 19 * math.sin(a)), (52 + (27 + 6 * (i % 2)) * math.cos(a), 34 + (27 + 6 * (i % 2)) * math.sin(a))], OR, 0.7)
c.poly([(x, surf(x)) for x in range(-4, 404, 4)] + [(400, 97), (0, 97)], WH)
c.line([(x, surf(x)) for x in range(-4, 176, 4)], B, 0.9); c.line([(x, surf(x)) for x in range(268, 404, 4)], B, 0.9)
# the team is across; the sledge is on the bridge; the driver has gone down on the rope to look
sc = 0.62
for i in range(6):
    dx = 148 - i * 21 - (6 if i % 2 else 0); c.line([(194, surf(194) - 5), (dx + 5, surf(dx) - 6)], K, 0.5)
for i in range(6):
    dx = 148 - i * 21 - (6 if i % 2 else 0)
    c.dog(dx, surf(dx) + (1.5 if i % 2 else 0), sc, -1, i * 1.3, [K, mix(K, WH, 0.5), BR, K, WH, K][i], K)
c.sledge(224, surf(224) - 1, sc); c.flag(238, surf(238) - 15, 22, R, K, d=1, wave=0.5)
c.man(296, surf(296), sc, -1, pole=False); c.man(326, surf(326), sc * 0.95, -1, coat=mix(B, K, 0.4))
c.line([(289, surf(289) - 14), (262, surf(262) - 1), (cl(128) + 20, 112), (cl(250) + 4, 232)], Y, 0.9)      # the rope
hx, hy = cl(250) + 2, 250
for r, t in ((34, 0.75), (26, 0.55), (18, 0.3), (10, 0.0)):
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in Lw + Rw[::-1]], fill=255)
    lay = Image.new("RGB", (W, H), INK); ImageDraw.Draw(lay).ellipse([(hx - 9 - r) * S, (hy + 2 - r) * S, (hx - 9 + r) * S, (hy + 2 + r) * S], fill=mix(Y, INK, t))
    m2 = Image.new("L", (W, H), 0); ImageDraw.Draw(m2).ellipse([(hx - 9 - r) * S, (hy + 2 - r) * S, (hx - 9 + r) * S, (hy + 2 + r) * S], fill=255)
    c.im.paste(lay, (0, 0), Image.fromarray(np.minimum(np.array(m), np.array(m2))))
c.line([(cl(128) + 20, 112), (hx + 2, hy - 16)], Y, 0.9)
c.poly([(hx - 4, hy - 14), (hx + 4, hy - 14), (hx + 5, hy + 2), (hx - 5, hy + 2)], BR, K, 0.5); c.circ(hx, hy - 18, 4, K); c.circ(hx - 1, hy - 17.6, 2.1, mix(R, Y, 0.6))
c.line([(hx - 3, hy + 2), (hx - 5, hy + 14)], K, 2.6); c.line([(hx + 3, hy + 2), (hx + 6, hy + 10), (hx + 3, hy + 16)], K, 2.6)
c.line([(hx - 4, hy - 10), (hx - 10, hy - 3)], K, 2.0); c.poly([(hx - 12, hy - 2), (hx - 7, hy - 2), (hx - 7, hy + 5), (hx - 12, hy + 5)], Y, K, 0.5)
c.line([(hx + 4, hy - 11), (hx + 9, hy - 16), (hx + 2, hy - 16)], K, 1.8)
# labels on plates, with leaders and a depth scale
def plate(x, y, t, tx, ty, anchor="lm"):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", int(9.5 * S)); w = c.d.textlength(t, font=f) / S + 8
    x0 = x if anchor == "lm" else x - w
    c.line([(x0 + w / 2, y), (tx, ty)], K, 0.6); c.circ(tx, ty, 1.5, K)
    c.poly([(x0, y - 7.5), (x0 + w, y - 7.5), (x0 + w, y + 7.5), (x0, y + 7.5)], WH, K, 0.7); c.text(x0 + 4, y, t, 9.5, K, anchor="lm")
plate(300, 142, "snow bridge", 258, 111); plate(14, 150, "firn: old snow", 60, 176); plate(292, 318, "blue ice", 280, 350)
plate(14, 268, "ash band", 70, 291 + 0); plate(292, 438, "crevasse closes", cl(468) + 2, 468); plate(14, 512, "meltwater", 84, bed(96) - 3); plate(300, 580, "bedrock", 280, 574)
for i in range(0, 46):
    y = SURF + i * 10; L = 9 if i % 5 == 0 else 4
    c.line([(400 - L, y), (400, y)], K if y < 250 else WH, 0.8)
    if i % 10 == 0 and 0 < i: c.text(388, y, f"{i * 2} m", 8.5, K if y < 250 else WH, anchor="rm")
c.save()
