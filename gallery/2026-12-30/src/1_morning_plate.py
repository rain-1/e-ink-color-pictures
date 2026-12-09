"""Morning: the plate read by daylight — the forms of the nebulae, drawn star by star as a photographic negative."""
import math, random
from common import *
rnd = random.Random(1924)
INK = mix(B, K, 0.55); BR = mix(R, K, 0.55); OR = mix(Y, R, 0.5); PALE = mix(B, WH, 0.6); GREY = mix(K, WH, 0.55)
c = C(WH)
# plate edge: emulsion border, scale ticks, clip marks
c.poly([(0, 0), (400, 0), (400, 600), (0, 600)], INK)
c.poly([(9, 9), (391, 9), (391, 591), (9, 591)], WH)
for i in range(0, 77):
    x = 9 + i * 5.03; L = 5 if i % 5 else 9
    c.line([(x, 9), (x, 9 + L)], INK, 0.5); c.line([(x, 591), (x, 591 - L)], INK, 0.5)
for i in range(0, 117):
    y = 9 + i * 5.02; L = 5 if i % 5 else 9
    c.line([(9, y), (9 + L, y)], INK, 0.5); c.line([(391, y), (391 - L, y)], INK, 0.5)
# faint reseau grid
for gx in range(34, 391, 50):
    for gy in range(34, 591, 50):
        c.line([(gx - 3, gy), (gx + 3, gy)], PALE, 0.45); c.line([(gx, gy - 3), (gx, gy + 3)], PALE, 0.45)
# field stars of our own galaxy, negative: black on white, the bright ones with their spikes
for _ in range(950):
    x, y = rnd.uniform(20, 380), rnd.uniform(20, 580)
    c.circ(x, y, rnd.choice([0.35, 0.35, 0.45, 0.6, 0.8]), rnd.choice([K, INK, INK, GREY, B]))
for _ in range(16):
    x, y = rnd.uniform(24, 376), rnd.uniform(24, 560); r = rnd.uniform(1.3, 2.3)
    c.line([(x - r * 3.5, y), (x + r * 3.5, y)], K, 0.45); c.line([(x, y - r * 3.5), (x, y + r * 3.5)], K, 0.45)
    c.circ(x, y, r + 1.2, WH, INK, 0.4); c.circ(x, y, r, K)
# the far background: dozens of nameless smudges
for _ in range(70):
    x, y = rnd.uniform(22, 378), rnd.uniform(22, 578); a = rnd.uniform(0, 3.14); L = rnd.uniform(2, 5)
    c.ell(x, y, L, L * rnd.uniform(0.25, 0.8), a, rnd.choice([PALE, PALE, mix(OR, WH, 0.4), GREY]))
    c.circ(x, y, 0.6, rnd.choice([INK, BR]))
# the fork
FORK = PALE
c.line([(72, 142), (200, 142), (328, 142)], FORK, 0.8)
for x in (72, 200, 328): c.line([(x, 136), (x, 148)], FORK, 0.8)
c.line([(200, 142), (200, 172)], FORK, 0.8)
c.line([(200, 248), (200, 262), (104, 262), (104, 560)], FORK, 0.8); c.line([(200, 262), (296, 262), (296, 560)], FORK, 0.8)

def galaxy(cx, cy, R, kind, q, pa, n, label, lab=None):
    P = proj(cx, cy, R, q, pa)
    k_ = 0.7 if kind == "E" else 1.12; c.ell(cx, cy, R * k_, R * k_ * max(q, 0.25), pa, WH)                    # clear the grid under it
    pts = galpts(kind, n, rnd)
    for u, v, tag in pts:
        r = math.hypot(u, v)
        if r > 1.12 or (kind == 'E' and r > 0.85): continue
        x, y = P(u, v)
        if tag == "core":
            col = K if r < 0.12 else rnd.choice([K, BR, BR, OR]); rad = rnd.choice([0.5, 0.6, 0.75])
        elif tag == "disc":
            col = rnd.choice([OR, BR, GREY, INK]); rad = rnd.choice([0.35, 0.45, 0.55])
        elif tag == "knot":
            col = R; rad = rnd.choice([0.8, 1.0, 1.25])
        else:
            col = rnd.choice([B, B, INK, K, PALE]); rad = rnd.choice([0.4, 0.5, 0.6, 0.75])
        c.circ(x, y, rad, col)
    if kind[0] != "E" and kind != "Irr":                                         # nucleus
        c.ell(cx, cy, R * 0.07, R * 0.07 * max(q, 0.6), pa, K)
    if lab is None: lab = (cx, cy + R * max(q, 0.42) + 11)
    c.text(lab[0], lab[1], label, 10.5, K, font="DejaVuSerif-Bold.ttf")

galaxy(72, 86, 54, "E", 1.0, 0, 2200, "E0", (72, 128))
galaxy(200, 86, 60, "E", 0.62, 0.35, 2200, "E4", (200, 128))
galaxy(328, 86, 66, "E", 0.32, -0.4, 2200, "E7", (328, 128))
galaxy(200, 208, 62, "S0", 0.42, 0.2, 2600, "S0")
for i, (k, q, pa) in enumerate((("Sa", 0.62, -0.5), ("Sb", 0.74, 0.3), ("Sc", 0.9, 1.1))):
    galaxy(104, 314 + i * 98, 52, k, q, pa, 2800 + 400 * i, k, (40, 356 + i * 98))
for i, (k, q, pa) in enumerate((("SBa", 0.8, 0.6), ("SBb", 0.78, -0.3), ("SBc", 0.88, 2.0))):
    galaxy(296, 314 + i * 98, 52, k, q, pa, 2800 + 400 * i, k, (364, 356 + i * 98))
galaxy(200, 404, 22, "Irr", 0.8, 0.4, 520, "Irr")
# an edge-on spindle with its dust lane, bottom centre
P = proj(200, 528, 36, 0.13, -0.5)
for u, v, tag in galpts("Sb", 1500, rnd):
    x, y = P(u, v); c.circ(x, y, 0.5, rnd.choice([K, BR, OR, B]) if tag != "knot" else R)
c.line([P(-0.95, 0), P(0.95, 0)], WH, 1.5); c.line([P(-0.8, 0.1), P(0.8, 0.1)], PALE, 0.5)
# astronomer's marks: a ringed variable, an arrow north, the day's pinwheel stamped small
c.circ(346, 180, 6, None, R, 0.9); c.circ(346, 180, 1.0, K)
c.line([(352, 174), (364, 162)], R, 0.9); c.text(372, 156, "V", 11, R, font="DejaVuSerif-Bold.ttf")
c.line([(40, 250), (40, 212)], K, 0.8); c.poly([(40, 206), (36.5, 216), (43.5, 216)], K); c.text(40, 198, "N", 10, K, font="DejaVuSerif-Bold.ttf")
c.line([(40, 250), (64, 250)], K, 0.8); c.text(71, 250, "E", 10, K, font="DejaVuSerif-Bold.ttf")
c.spiral(356, 246, 11, B, R, 0.4, 0.75, 0.3)
c.text(200, 24, "ISLAND UNIVERSES", 11, K, font="DejaVuSerif-Bold.ttf", spacing=3)
c.text(200, 579, "PLATE I  ·  NEGATIVE  ·  30 DEC", 9, INK, font="DejaVuSerif-Bold.ttf", spacing=1.5)
c.save()
