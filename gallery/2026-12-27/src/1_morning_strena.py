"""Morning: a New Year's gift of nothing — forty six-cornered snow crystals, no two generated alike."""
import math, random
from common import *
random.seed(1611)
c = C(B)
PALE = mix(B, WH, 0.32); SH = mix(B, K, 0.42)
# a ghost of the hexagonal packing Kepler suspected underneath it all
for j in range(-1, 42):
    for i in range(-1, 26):
        x, y = i * 17.3 + (8.65 if j % 2 else 0), j * 15
        c.circ(x, y, 0.55, mix(B, WH, 0.22))
placed = []
def room(x, y, r, pad=3):
    return all(math.hypot(x - a, y - b) > r + q + pad for a, b, q in placed)
for r0, tries in ((66, 40), (52, 80), (42, 200), (33, 400), (25, 800), (18, 1500), (12, 2500), (7.5, 4000)):
    for _ in range(tries):
        r = r0 * random.uniform(0.86, 1.1); x, y = random.uniform(-r * 0.4, 400 + r * 0.4), random.uniform(-r * 0.4, 572 + r * 0.2)
        if room(x, y, r * 0.93): placed.append((x, y, r))
gold = max((p for p in placed if 26 < p[2] < 38 and 60 < p[0] < 340 and 80 < p[1] < 500), key=lambda p: p[1])
for n, (x, y, r) in enumerate(placed):
    if r > 15: crystal(c, x, y, r, n, SH, SH, None, dx=2.2, dy=3.2)                         # cast shadow first
for n, (x, y, r) in enumerate(placed):
    if (x, y, r) == gold: crystal(c, x, y, r, n, Y, mix(Y, WH, 0.5), mix(Y, R, 0.3))
    else: crystal(c, x, y, r, n, WH, ICE if n % 3 else WH, PALE if n % 4 else mix(B, WH, 0.5))
# the finest dust between them
for _ in range(260):
    x, y = random.uniform(0, 400), random.uniform(0, 575)
    if room(x, y, 2, 1):
        for k in range(3):
            a = k * math.pi / 3 + x; c.line([(x - 2.2 * math.cos(a), y - 2.2 * math.sin(a)), (x + 2.2 * math.cos(a), y + 2.2 * math.sin(a))], ICE, 0.5)
c.poly([(0, 578), (400, 578), (400, 600), (0, 600)], B); c.line([(0, 578), (400, 578)], WH, 0.8); c.line([(0, 581), (400, 581)], ICE, 0.4)
c.text(200, 590.5, "STRENA  ·  DE NIVE SEXANGULA  ·  1611", 9.6, WH, SERB, spacing=1.2)
c.save()
