# Night — "L'occhio". Black in charge; blue, a little white, gilt.
# Standing under a Palladian dome and looking straight up: five rings of stepped coffers with
# gilt rosettes, the balustrade, the walls climbing away in worm's-eye perspective — and the
# eye of the dome open (as Palladio drew it, not as it was built) on tonight's sky: the
# waning gibbous Moon with Jupiter beside it. Moonlight lands on one flank of the dome.
# Entirely per-pixel in polar coordinates.
import math, random
import numpy as np
from lib import *
random.seed(1130)
CX, CY = 200, 286
dx, dy = XX - CX, YY - CY
r = np.hypot(dx, dy); th = np.arctan2(dy, dx)
T = np.zeros((H, W)); gold = np.zeros((H, W), bool); warm = np.zeros((H, W))
# where the moonlight falls: opposite the Moon, low on the south-east flank
TH0 = math.radians(52)
beam = np.exp(-(((r * np.cos(th - TH0) - 104) / 34.0) ** 2 + ((r * np.sin(th - TH0)) / 46.0) ** 2))
amb = .16 + .16 * np.cos(th - TH0) ** 2 * (np.cos(th - TH0) > 0)
L = amb + .78 * beam
# ---- coffers: 5 rings x 28
R0, R1, NR, NC = 41.0, 150.0, 5, 28
u_all = np.log(np.clip(r, 1, None) / R0) / math.log(R1 / R0) * NR
ring = np.floor(u_all); u = u_all - ring
v = ((th / (2 * math.pi) * NC + (ring % 2) * 0) % 1.0)
d = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v) * 1.0)
# which face of the recess we're on: faces looking back toward the light are brighter
toward = np.where(np.minimum(u, 1 - u) < np.minimum(v, 1 - v), np.where(u > .5, 1.0, -1.0) * np.cos(th - TH0),
                  np.where(v > .5, 1.0, -1.0) * -np.sin(th - TH0))
cof = np.where(d < .10, 1.0, np.where(d < .20, .55 + .35 * toward, np.where(d < .30, .40 + .35 * toward, .22)))
edge = (np.abs(d - .10) < .012) | (np.abs(d - .20) < .012) | (np.abs(d - .30) < .012)
dome = (r >= R0) & (r < R1)
T = np.where(dome, L * cof, T); T = np.where(dome & edge, T * .25, T)
ros = np.hypot((u - .5) * 1.0, (v - .5) * 1.0)
petal = ros < (.115 + .05 * np.cos(8 * np.arctan2(u - .5, v - .5)))
gold |= dome & petal & (r > 52)
T = np.where(dome & (ros < .04), 0, T)
# ---- the eye: rim, and the sky through it
rim = (r >= 33) & (r < R0)
T = np.where(rim, (.35 + .9 * beam + .35 * np.cos(th - TH0 + math.pi) ** 2 * (np.cos(th - TH0) < 0)) * np.where(((th * 60 / math.pi) % 2) < 1, 1, .6), T)
T = np.where((np.abs(r - 33) < .8) | (np.abs(r - 40.5) < .8), .05, T)
# ---- cornice, balustrade
k1 = (r >= R1) & (r < 157)
T = np.where(k1, L * np.where(((th * 84 / math.pi) % 2) < 1, 1.25, .5) + .1, T)
T = np.where((r >= 157) & (r < 160), L * 1.3 + .1, T)
bal = (r >= 160) & (r < 176)
bv = (th * 64 / math.pi) % 2
T = np.where(bal, np.where(bv < .8, L * (1.0 + .5 * np.sin((r - 160) / 16 * math.pi)), .04), T)
gold |= bal & (bv < .8) & (np.abs(r - 168) < 2.2)
T = np.where((r >= 176) & (r < 181), L * 1.4 + .12, T)
T = np.where((np.abs(r - R1) < .7) | (np.abs(r - 160) < .7) | (np.abs(r - 176) < .7) | (np.abs(r - 181) < .7), .03, T)
# ---- walls in worm's-eye perspective
wall = r >= 181
Lw = .10 + .45 * np.exp(-((th - TH0 + .25) / .5) ** 2) * np.exp(-(r - 181) / 120.0) + .05 * np.cos(th - TH0)
sect = (th / (2 * math.pi) * 16 + .5) % 1.0                    # 16 pilasters
pil = np.abs(sect - .5) < (.085 + 6.0 / np.clip(r, 1, None) * 0)
T = np.where(wall, Lw * .55, T)
T = np.where(wall & pil, Lw * 1.5, T)
T = np.where(wall & (np.abs(np.abs(sect - .5) - .085) < .012), .02, T)
T = np.where(wall & pil & (np.abs(np.abs(sect - .5) - .04) < .008), Lw * .7, T)        # fluting
for (ra, rb, kind) in [(196, 206, "fret"), (206, 209, "line"), (252, 256, "line"), (300, 304, "line")]:
    m = (r >= ra) & (r < rb)
    if kind == "fret":
        fv = (th * 110 / math.pi) % 2
        T = np.where(m, np.where(fv < 1, Lw * 1.9, Lw * .5), T); gold |= m & (fv < 1) & (np.abs(r - 201) < 2)
    else: T = np.where(m, Lw * 2.0 + .05, T)
    T = np.where((np.abs(r - ra) < .6) | (np.abs(r - rb) < .6), .02, T)
gold |= wall & pil & (r > 183) & (r < 195) & (np.abs(sect - .5) < .06)                 # gilt capitals
# oval windows in the frieze zone, between pilasters, on the eight main bays
bay = ((th / (2 * math.pi) * 8) % 1.0 - .5)
ov = wall & (((r - 231) / 15.0) ** 2 + (bay * r * (2 * math.pi / 8) / 22.0) ** 2 < 1)
ovr = wall & (((r - 231) / 18.0) ** 2 + (bay * r * (2 * math.pi / 8) / 25.0) ** 2 < 1)
T = np.where(ovr, Lw * 2.2 + .08, T); T = np.where(ov, .0, T)
# through the windows: stars
star = np.zeros((H, W), bool)
for _ in range(900):
    x, y = random.randrange(W), random.randrange(H)
    if ov[y, x] or r[y, x] < 32: star[y, x] = True
# ---- compose: tone -> black / blue / white
T = np.clip(T, 0, 1.4)
idx = np.where(T < .5, mix(K, B, np.clip(T * 2, 0, 1)), mix(B, WH, np.clip((T - .5) * 1.6, 0, 1)))
idx = np.where(gold, mix(mix(K, R, .3), Y, np.clip(L * 1.9 + .12, 0, 1)), idx)
c = Canvas(K); c.a[:] = idx
c.a[r < 33] = K; c.a[star] = WH
# candlelight from the room below, warming the foot of the walls
lowm = (YY > 520) & wall & ~ov
glow = np.clip((YY - 520) / 80.0, 0, 1) ** 1.5 * (.55 + .25 * np.cos((XX - 200) / 120.0))
c.a[lowm & (BAY < glow * .8) & (c.a != K)] = Y
c.a[lowm & (BAY < glow * .45) & (c.a == K)] = R
# statues on the cornice, seen from below (heads toward the centre), on the diagonals
for k in range(8):
    a = math.radians(22.5 + 45 * k) if k % 2 == 0 else math.radians(22.5 + 45 * k)
    ca, sa = math.cos(a), math.sin(a)
    def P(rad, off): return (CX + rad * ca - off * sa, CY + rad * sa + off * ca)
    lit = math.cos(a - TH0) > .3
    body = mix(B, WH, .75 if lit else .12)
    c.poly([P(300, -11), P(300, 11), P(268, 7), P(262, 0), P(268, -7)], body, outline=K)
    c.circ(*P(258, 0), 5, body, outline=K)
    c.line([P(296, -4), P(272, -2)], K); c.line([P(290, 5), P(270, 3)], B)
    c.line([P(270, 6), P(256, 13)], body, 3)
    c.poly([P(306, -15), P(306, 15), P(300, 13), P(300, -13)], Y if lit else mix(K, Y, .4), outline=K)
# the Moon (waning gibbous, 59%) and Jupiter
MX, MY, MR = 192, 281, 14
yy, xx = YY - MY, XX - MX
disc = xx ** 2 + yy ** 2 <= MR ** 2
term = .18 * np.sqrt(np.clip(MR ** 2 - yy ** 2, 0, None))
c.a[disc] = WH
c.a[disc & (xx > term)] = mix(K, B, .35)[disc & (xx > term)]
for (mx, my, mr) in [(-6, -4, 3.2), (-8, 4, 2.4), (-2, 6, 2.0), (-3, -9, 1.6), (-10, -1, 1.4), (0, 0, 1.6)]:
    m = ((xx - mx) ** 2 + (yy - my) ** 2 <= mr ** 2) & disc & (xx <= term)
    c.a[m] = mix(WH, B, .5)[m]
c.circ(MX, MY, MR + 3, None, outline=mix(K, B, .5))
JX, JY = 214, 293
c.a[JY - 3:JY + 4, JX] = WH; c.a[JY, JX - 3:JX + 4] = WH; c.a[JY - 1:JY + 2, JX - 1:JX + 2] = Y
c.save()
