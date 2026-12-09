"""Morning: a page of invented graphic score in five voices — sound written down before anyone plays it."""
import math, random
from common import *
random.seed(1770)
c = C(WH)
OR = mix(R, Y, 0.5); ICE = mix(B, WH, 0.5); GR = mix(K, WH, 0.45)
BOLD = "DejaVuSerif-Bold.ttf"; OBL = "DejaVuSansMono-BoldOblique.ttf"
c.rect(7, 7, 393, 593, None, K, 1.3); c.rect(11, 11, 389, 589, None, K, 0.5)
c.text(200, 27, "MORGENMUSIK", 14, K, font=BOLD, spacing=5)
c.text(200, 44, "Partitur in fünf Stimmen  ·  16. XII.", 9.5, K)
c.line([(40, 54), (360, 54)], K, 0.6)
for i, y in enumerate((98, 205, 308, 420, 520)):
    c.circ(25, y, 8, K); c.text(25, y, "I II III IV V".split()[i], 9, WH, font=BOLD)

# ---- I: a stave that starts straight and learns to swing
def amp(x): return 15 * max(0, (x - 120) / 260) ** 1.4
def sy(j, x): return 98 + (j - 2) * 6.5 + amp(x) * math.sin(x * 0.045 + j * 0.55)
for j in range(5):
    c.line([(44, sy(j, 44))] + [(x, sy(j, x)) for x in range(46, 383, 2)], K, 0.8)
sp = [(54 + (1.2 + 1.25 * t) * math.cos(t * 1.9), 98 + (1.2 + 1.9 * t) * math.sin(t * 1.9)) for t in [i / 8 for i in range(70)]]
c.taper(sp, 0.7, 2.0, K)                                              # a clef that is just a spiral
x = 76; k = 0
while x < 376:
    j = [2, 3, 4, 3, 1, 0, 2, 4, 1, 3][k % 10]; y = sy(j, x) + random.gauss(0, amp(x) * 0.35)
    col = K if k % 7 else B
    if k == 9: quaver(c, x, y, 21, R)                                   # the day's quaver
    else:
        r = 2.6 + amp(x) * 0.12
        c.ell(x, y, r * 1.25, r * 0.9, -0.4, col if k % 3 else WH, col, 0.9)
        up = j < 2
        if k % 4: c.line([(x + (r if not up else -r), y), (x + (r if not up else -r), y + (18 if up else -18))], col, 0.9)
        if k % 5 == 2: c.circ(x + r + 3, y, 0.9, col)
    x += 14 - amp(x) * 0.35; k += 1
for x in range(120, 380, 65): c.line([(x, sy(0, x)), (x, sy(4, x))], K, 0.7)
c.line([(62, 134), (368, 126)], R, 1.6); c.line([(62, 134), (368, 142)], R, 1.6)
c.text(50, 134, "pp", 10, R, font=BOLD); c.text(380, 134, "ff", 10, R, font=BOLD)

# ---- II: a struck bell and its wavefronts
bx, by = 92, 205
for i, r in enumerate(range(280, 60, -11)):
    half = 0.42 - 0.0006 * r
    c.arc(bx, by, r, -half, half, B if i % 2 else ICE, 0.5 + 1.6 * (280 - r) / 220, n=60)
for r, col in ((48, K), (42, Y), (36, K), (30, WH), (24, K), (18, Y), (12, K), (6, R)):
    c.circ(bx, by, r, col, K, 0.8)
for i in range(36):
    a = 2 * math.pi * i / 36
    c.line([(bx + 51 * math.cos(a), by + 51 * math.sin(a)), (bx + (58 if i % 3 else 62) * math.cos(a), by + (58 if i % 3 else 62) * math.sin(a))], K, 0.8)
for _ in range(46):
    r = random.choice(range(82, 280, 11)); a = random.uniform(-0.36, 0.36)
    s = random.uniform(1.2, 4.2) * (1 - r / 420)
    c.circ(bx + r * math.cos(a), by + r * math.sin(a), s, random.choice([R, R, K, OR]), K, 0.4)
c.line([(bx, by), (384, by)], K, 0.5)
c.text(360, 160, "lasciar", 9, K, font=OBL); c.text(360, 171, "vibrare", 9, K, font=OBL)

# ---- III: a piano roll (the tune is one everybody knows)
X0, BEAT = 44, 10.5
for ln in range(13): c.line([(X0, 272 + ln * 6), (X0 + 32 * BEAT, 272 + ln * 6)], GR, 0.35)
tune = [2, 2, 3, 4, 4, 3, 2, 1, 0, 0, 1, 2]; durs = [1] * 12 + [1.5, 0.5, 2]
t = 0
for ph, tail in enumerate(([2, 1, 1], [1, 0, 0])):
    for p, d in zip(tune + tail, durs):
        y = 296 - p * 6
        c.rect(X0 + t * BEAT + 0.6, y, X0 + (t + d) * BEAT - 0.6, y + 6, R, K, 0.5); t += d
for bar, p in enumerate([0, 0, 4, 0, 0, 0, 4, 0]):
    y = 332 - p * 3
    c.rect(X0 + bar * 4 * BEAT + 0.6, y, X0 + (bar + 1) * 4 * BEAT - 0.6, y + 6, B, K, 0.5)
    c.rect(X0 + bar * 4 * BEAT + 0.6, 308, X0 + (bar * 4 + 2) * BEAT - 0.6, 314, Y if bar % 2 else G, K, 0.5)
    for y in range(270, 352, 4): c.line([(X0 + bar * 4 * BEAT, y), (X0 + bar * 4 * BEAT, y + 2)], K, 0.6)
for h in range(64):
    c.rect(X0 + h * BEAT / 2 + 0.8, 344, X0 + h * BEAT / 2 + (3.6 if h % 4 else 4.6), 350 if h % 4 else 352, K)
c.line([(X0 + 32 * BEAT, 270), (X0 + 32 * BEAT, 352)], K, 1.6)

# ---- IV: breaths — nested arcs over a ground of gathering dots
for cx, col, n in ((84, K, 6), (150, B, 7), (228, R, 8), (310, G, 6), (190, Y, 3)):
    for i in range(n):
        c.arc(cx, 448, 14 + i * 9.5, math.pi, 2 * math.pi, col, 1.5 - 0.12 * i, n=50, ry=(14 + i * 9.5) * 0.78)
c.line([(44, 448), (384, 448)], K, 0.8)
for _ in range(520):
    x = 44 + 340 * random.random() ** 0.55; y = 452 + abs(random.gauss(0, 3 + 9 * (x - 44) / 340))
    if y < 478: c.circ(x, y, random.uniform(0.5, 1.5), K)
c.poly([(336, 446), (384, 446), (384, 376)], K)
c.text(354, 462, "sfz", 10, K, font=BOLD)
c.text(70, 372, "wie ein Atemzug", 9, K, font=OBL)

# ---- V: five lines agree on one point, then silence
px, py = 338, 520
for j in range(5):
    y0 = 496 + j * 12
    c.line([(44, y0), (px, py)], K, 0.9)
x = 52.0; step = 20.0; k = 0
while x < px - 8:
    f = (px - x) / (px - 44)
    c.line([(x, py - 24 * f), (x, py + 24 * f)], K, 0.5)
    j = (k * 3) % 5
    c.ell(x + step * 0.5, py + (j - 2) * 12 * (px - x - step * 0.5) / (px - 44), 1.6 + 3 * f, 1.2 + 2.2 * f, -0.4, [B, K, R, K, G][j], K, 0.5)
    x += step; step = max(3.2, step * 0.88); k += 1
c.circ(364, 520, 15, Y, K, 1.0); c.arc(364, 521, 10, math.pi, 2 * math.pi, K, 1.6); c.circ(364, 517, 2, K)
# timeline
c.line([(44, 568), (384, 568)], K, 0.8)
for i in range(41):
    x = 44 + i * 8.5
    c.line([(x, 568), (x, 572 if i % 5 else 576)], K, 0.6)
    if i % 5 == 0: c.text(x, 582, f"{i // 5}'", 9, K)
c.save()
