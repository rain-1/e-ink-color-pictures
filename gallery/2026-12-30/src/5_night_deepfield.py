"""Night: a deep field — one small dark patch of sky, and every smudge in it another island universe."""
import math, random
from common import *
rnd = random.Random(1925)
ICE = mix(B, WH, 0.6); OR = mix(Y, R, 0.5); PK = mix(R, WH, 0.45); DB = mix(B, K, 0.55); DR = mix(R, K, 0.45); DY = mix(Y, K, 0.45); CRM = mix(Y, WH, 0.6); DO = mix(OR, K, 0.4)
c = C(K)
placed = []
def free(x, y, r):
    for px, py, pr in placed:
        if (x - px) ** 2 + (y - py) ** 2 < (r + pr) ** 2 * 0.8: return False
    return True
PAL = {"blue": dict(core=[CRM, Y, WH], disc=[DB, B, DY], arm=[ICE, B, WH, ICE], knot=[PK, R, WH], glow=mix(B, K, 0.5)),
       "gold": dict(core=[WH, CRM, Y], disc=[Y, OR, DY, DO], arm=[Y, OR, CRM], knot=[WH], glow=mix(OR, K, 0.55)),
       "red": dict(core=[OR, Y], disc=[R, DR, DO], arm=[R, OR, DR], knot=[Y], glow=mix(R, K, 0.55))}
def galaxy(cx, cy, R, kind, q, pa, n, pal, dot=(0.45, 0.55, 0.75)):
    P = proj(cx, cy, R, q, pa); p = PAL[pal]
    c.ell(cx, cy, R * 1.0, R * 1.0 * max(q, 0.14), pa, mix(p["glow"], K, 0.45)); c.ell(cx, cy, R * 0.6, R * 0.6 * max(q, 0.14), pa, p["glow"])
    for u, v, tag in galpts(kind, n, rnd):
        if math.hypot(u, v) > 1.15: continue
        x, y = P(u, v)
        c.circ(x, y, rnd.choice(dot) * (1.6 if tag == "knot" else 1), rnd.choice(p[tag]))
    if kind[0] != "E" and kind != "Irr":
        c.ell(cx, cy, max(0.8, R * 0.08), max(0.7, R * 0.08 * max(q, 0.5)), pa, WH)
        if q < 0.22:                                                # edge-on: the dust lane
            c.line([P(-0.85, 0.25), P(0.85, 0.25)], K, max(0.6, R * 0.035))
    placed.append((cx, cy, R * max(q, 0.5)))
# ---- nearby, resolved: nine big ones, each different
BIG = [(92, 108, 50, "Sc", 0.78, 0.5, 3600, "blue"), (300, 212, 44, "SBb", 0.6, -0.7, 3000, "blue"), (318, 62, 30, "E", 0.7, 0.4, 1500, "gold"),
       (70, 300, 40, "Sb", 0.14, -0.35, 2200, "gold"), (236, 372, 34, "Sa", 0.5, 1.0, 2200, "gold"), (118, 478, 46, "SBc", 0.86, 2.2, 3400, "blue"),
       (330, 500, 38, "Sb", 0.36, 0.25, 2400, "blue"), (206, 150, 20, "Irr", 0.8, 0.3, 500, "blue"), (352, 350, 26, "S0", 0.3, -1.1, 1200, "red"),
       (190, 560, 26, "Sc", 0.17, 0.5, 1300, "blue"), (30, 200, 22, "E", 0.9, 0, 900, "red")]
for g in BIG: galaxy(*g)
c.spiral(198, 262, 15, WH, Y, 0.3, 0.8, 0.2); placed.append((198, 262, 16))        # the day's pinwheel, among its kin
# a small companion tugging a bridge of stars out of the first spiral
for i in range(90):
    t = i / 89; c.circ(92 + 50 * math.cos(-0.5 + t * 0.9) + rnd.gauss(0, 1.5), 108 + 50 * math.sin(-0.5 + t * 0.9) * 0.8 + 24 * t * t + rnd.gauss(0, 1.5), 0.4, rnd.choice([ICE, B, WH]))
galaxy(134, 150, 9, "E", 0.8, 0.3, 220, "gold")
# ---- a rich cluster with gravitational arcs
KX, KY = 246, 470
for _ in range(34):
    a, r = rnd.uniform(0, 6.283), abs(rnd.gauss(0, 26))
    x, y = KX + r * math.cos(a), KY + r * math.sin(a) * 0.8; R_ = rnd.uniform(3, 6.5)
    if free(x, y, R_): galaxy(x, y, R_, "E", rnd.uniform(0.5, 1), rnd.uniform(0, 3.14), int(R_ * 22), "gold", (0.4, 0.5))
for r, a0, a1, col in ((44, 3.5, 4.3, ICE), (52, 0.3, 0.8, B), (37, 5.3, 5.9, PK), (60, 2.0, 2.35, ICE), (47, 1.2, 1.55, R)):
    c.line([(KX + r * math.cos(a0 + (a1 - a0) * i / 20), KY + r * 0.85 * math.sin(a0 + (a1 - a0) * i / 20)) for i in range(21)], col, 0.9)
# ---- the middle distance: a hundred and fifty small but still shaped
KINDS = ["E", "E", "S0", "Sa", "Sb", "Sb", "Sc", "Sc", "SBb", "SBc", "Irr"]
n_mid = 0
for _ in range(3000):
    if n_mid >= 230: break
    x, y, R_ = rnd.uniform(-5, 405), rnd.uniform(-5, 605), rnd.uniform(5, 13)
    if not free(x, y, R_ + 1): continue
    k = rnd.choice(KINDS); pal = rnd.choice(["blue", "blue", "gold", "red"]) if k[0] != "E" else rnd.choice(["gold", "gold", "red"])
    galaxy(x, y, R_, k, rnd.uniform(0.15, 1.0), rnd.uniform(0, 3.14), int(R_ * R_ * 3 + 40), pal, (0.4, 0.5, 0.6)); n_mid += 1
# ---- the far distance: six hundred specks, redder as they get fainter
for _ in range(1500):
    x, y = rnd.uniform(0, 400), rnd.uniform(0, 600); L = rnd.uniform(0.9, 2.6)
    if not free(x, y, L): continue
    col = rnd.choice([R, DR, OR, DO, DO, DY, DB, B, PK])
    c.ell(x, y, L, L * rnd.uniform(0.3, 1), rnd.uniform(0, 3.14), col)
    if L > 1.5: c.circ(x, y, 0.45, rnd.choice([Y, WH, OR]))
# ---- five stars of our own galaxy in the way, with their telescope spikes
for x, y, r, col in ((150, 212, 3.2, WH), (358, 138, 2.4, CRM), (40, 412, 2.6, ICE), (286, 572, 2.2, WH), (232, 44, 1.8, OR), (20, 30, 1.6, WH)):
    L = r * 6.5
    for a in (0, math.pi / 2):
        for sgn in (-1, 1):
            c.taper([(x + sgn * r * math.cos(a + 0.5), y + sgn * r * math.sin(a + 0.5)), (x + sgn * L * math.cos(a + 0.5), y + sgn * L * math.sin(a + 0.5))], 1.0, 0.35, col)
    c.circ(x, y, r + 2.2, DB); c.circ(x, y, r + 1, B); c.circ(x, y, r, col); c.circ(x, y, r * 0.55, WH)
c.save()
