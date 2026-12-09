"""Morning — Su Song's water-driven astronomical clock tower (Kaifeng, 1094), in section.
Top: the armillary sphere under its roof. Middle: the celestial globe. Below: the great
scoop-wheel, the water tanks that feed it, the chain drive ('celestial ladder'), and the
five tiers of jack-figures that came to the doors to announce the hours."""
import math, random
from common import *
random.seed(9)
img, d = canvas(WH)

# ------------------------------------------------------------------ dawn sky
vgrad(img, (0, 0, W, 470), [(0, B), (0.30, mix(B, WH, 0.55)), (0.52, WH), (0.70, mix(WH, Y, 0.8)), (0.86, mix(Y, R, 0.45)), (1, mix(Y, R, 0.8))])
for _ in range(60):                                   # last stars, thinning downward
    x, y = random.randrange(W), int(random.random() ** 2 * 150)
    d.point((x, y), fill=WH)
    if random.random() < 0.25:
        d.line([(x - 1, y), (x + 1, y)], fill=WH); d.line([(x, y - 1), (x, y + 1)], fill=WH)
# thin old moon is absent (new moon today) — only Venus, the morning star
d.ellipse([46, 118, 51, 123], fill=WH); d.line([(48, 112), (48, 129)], fill=WH); d.line([(42, 120), (55, 120)], fill=WH)
# long cloud bars
for cy, x0, x1, c in [(250, -20, 120, WH), (262, 30, 170, WH), (300, 250, 420, WH), (312, 300, 400, WH), (345, -10, 90, mix(WH, Y, .5)), (228, 300, 410, mix(B, WH, .8))]:
    for k in range(4):
        d.line([(x0 + k * 9, cy + k * 2), (x1 - k * 14, cy + k * 2)], fill=c)
# the sun, half risen behind the city wall
d.ellipse([292, 418, 372, 498], fill=R)
d.ellipse([292, 418, 372, 498], outline=Y)
for i in range(14):
    a = math.pi + (i + 0.5) * math.pi / 14
    d.line([(332 + 46 * math.cos(a), 458 + 46 * math.sin(a)), (332 + (54 + 6 * (i % 2)) * math.cos(a), 458 + (54 + 6 * (i % 2)) * math.sin(a))], fill=R)
# geese in the cold air
for gx, gy in [(70, 190), (84, 183), (98, 178), (112, 175), (86, 197), (102, 200)]:
    d.line([(gx - 4, gy - 2), (gx, gy), (gx + 4, gy - 3)], fill=K)

# ------------------------------------------------------------------ far city: Kaifeng roofs and wall
DB = mix(B, K, 0.5)
def roof(cx, y, w, h, col, tip=3):
    d.polygon([(cx - w, y), (cx - w - tip, y - 1), (cx - w * 0.35, y - h), (cx + w * 0.35, y - h), (cx + w + tip, y - 1), (cx + w, y)], fill=col)
    d.line([(cx - w - tip, y - 1), (cx - w - tip - 2, y - 3)], fill=col); d.line([(cx + w + tip, y - 1), (cx + w + tip + 2, y - 3)], fill=col)
for x in range(-5, W, 23):                             # distant roofs
    h = random.randint(4, 8)
    y = 462 + random.randint(-4, 2)
    d.rectangle([x - 8, y, x + 8, 476], fill=mix(B, WH, 0.25))
    roof(x, y, 11, h, mix(B, WH, 0.25))
# a far pagoda (the Iron Pagoda was 45 years old)
for k in range(9):
    w = 12 - k
    y = 452 - k * 9
    d.rectangle([52 - w + 2, y - 7, 52 + w - 2, y], fill=mix(B, WH, 0.15))
    roof(52, y - 6, w + 1, 3, B, tip=2)
d.line([(52, 366), (52, 352)], fill=B)
# city wall with crenellations and a gate tower
d.rectangle([0, 470, W, 500], fill=DB)
for x in range(0, W, 8):
    d.rectangle([x, 465, x + 4, 470], fill=DB)
for y in range(476, 500, 6):
    for x in range((y // 6 % 2) * 6 - 6, W, 12):
        d.line([(x, y), (x + 9, y)], fill=B)
d.rectangle([338, 440, 392, 470], fill=DB); roof(365, 441, 32, 10, K); d.rectangle([346, 428, 384, 436], fill=DB); roof(365, 428, 24, 9, K)
for x in range(344, 390, 9):
    d.rectangle([x, 450, x + 4, 462], fill=Y)
d.pieslice([352, 478, 378, 520], 180, 360, fill=K)

# ------------------------------------------------------------------ ground: courtyard paving
d.rectangle([0, 500, W, H], fill=mix(Y, WH, 0.55))
d.line([(0, 500), (W, 500)], fill=K)
for i, y in enumerate([508, 518, 531, 547, 566, 590]):
    d.line([(0, y), (W, y)], fill=mix(Y, K, 0.45))
    step = 26 + i * 7
    for x in range(-200, 600, step):
        xx = 200 + (x - 200) * (1 + i * 0.16) + (i % 2) * step / 2
        y2 = [518, 531, 547, 566, 590, 620][i]
        d.line([(xx, y), (200 + (xx - 200) * 1.12, y2)], fill=mix(Y, K, 0.45))

# ------------------------------------------------------------------ the tower
WOOD = mix(Y, R, 0.35); WOODD = mix(R, K, 0.45); WALL = WH
GY, FY, PY = 540, 338, 252          # ground, globe-room floor, platform
def tx(y, side):                    # battered tower edge
    half = 118 - (GY - y) * 0.085
    return 200 + side * half
# stone plinth
d.polygon([(64, GY + 14), (72, GY), (328, GY), (336, GY + 14)], fill=WH, outline=K)
d.rectangle([58, GY + 14, 342, GY + 22], fill=mix(WH, K, 0.3), outline=K)
for x in range(72, 330, 16):
    d.line([(x, GY + 1), (x - 2, GY + 13)], fill=K)
# interior void (the section) and outer skin
body = [(tx(GY, -1), GY), (tx(PY, -1), PY), (tx(PY, 1), PY), (tx(GY, 1), GY)]
d.polygon(body, fill=WALL, outline=K)
# plank skin on the far wall
for y in range(PY + 6, GY, 9):
    d.line([(tx(y, -1) + 1, y), (tx(y, 1) - 1, y)], fill=mix(Y, R, 0.25))
for k, x in enumerate(range(90, 320, 17)):
    for y in range(PY + 6 + (k % 2) * 9, GY, 18):
        d.line([(x, y), (x, y + 9)], fill=mix(Y, R, 0.25))

# ---- timber frame: corner posts, inner posts, beams, braces
def post(x0b, x0t, w, y0, y1):
    d.polygon([(x0b, y0), (x0t, y1), (x0t + w, y1), (x0b + w, y0)], fill=R, outline=K)
post(tx(GY, -1), tx(PY, -1), 8, GY, PY); post(tx(GY, 1) - 8, tx(PY, 1) - 8, 8, GY, PY)
def beam(y, h=7, col=R):
    d.rectangle([tx(y, -1), y, tx(y, 1), y + h], fill=col, outline=K)
    for x in range(int(tx(y, -1)) + 12, int(tx(y, 1)) - 8, 22):      # painted beam ends: green/yellow lozenges
        d.polygon([(x, y + h // 2 + 0.5), (x + 4, y + 1), (x + 8, y + h // 2 + 0.5), (x + 4, y + h - 1)], fill=Y)
beam(FY); beam(PY, 9)

# ================= lower chamber: the works
# -- water tanks, right: upper reservoir -> constant-level tank -> scoops
WAT = mix(B, WH, 0.35)
def tank(x0, y0, x1, y1, level):
    d.rectangle([x0, y0, x1, y1], fill=WOOD, outline=K)
    d.rectangle([x0 + 2, y0 + level, x1 - 2, y1 - 2], fill=WAT)
    d.line([(x0 + 2, y0 + level), (x1 - 2, y0 + level)], fill=WH)
    for x in range(x0 + 5, x1 - 2, 6):
        d.line([(x, y1 - 1), (x, y0 + 1)], fill=WOODD) if False else None
    d.rectangle([x0 - 1, y0 + 6, x1 + 1, y0 + 7], fill=K); d.rectangle([x0 - 1, y1 - 6, x1 + 1, y1 - 5], fill=K)
tank(268, 352, 302, 386, 10)            # upper reservoir 天池
tank(252, 394, 282, 420, 9)             # constant-level tank 平水壺
d.line([(270, 386), (270, 394)], fill=B, width=2)                      # siphon between tanks
d.line([(252, 412), (243, 412), (243, 420)], fill=B, width=2)          # spout onto the wheel
d.rectangle([284, 386, 300, GY - 1], fill=WOODD, outline=K)             # tank stand
for y in range(396, GY, 14):
    d.line([(284, y), (300, y + 10)], fill=K)
# manual norias that raised water back up (worked by hand each night)
for (wx, wy, r) in [(292, 500, 22)]:
    d.ellipse([wx - r, wy - r, wx + r, wy + r], outline=K)
    d.ellipse([wx - r + 3, wy - r + 3, wx + r - 3, wy + r - 3], outline=WOODD)
    for i in range(8):
        a = i * math.pi / 4 + 0.2
        d.line([(wx, wy), (wx + r * math.cos(a), wy + r * math.sin(a))], fill=K)
        bx, by = wx + r * math.cos(a), wy + r * math.sin(a)
        d.rectangle([bx - 2, by - 2, bx + 2, by + 2], fill=WAT, outline=K)
    d.ellipse([wx - 3, wy - 3, wx + 3, wy + 3], fill=Y, outline=K)

# -- sump under the wheel
d.rectangle([150, GY - 12, 272, GY - 1], fill=WOOD, outline=K)
d.rectangle([152, GY - 8, 270, GY - 3], fill=WAT)
for x in range(154, 270, 7):
    d.point((x, GY - 8), fill=WH); d.point((x + 3, GY - 6), fill=WH)

# -- the great wheel: 36 scoops
CX, CY, RW = 198, 442, 78
for r, c in [(RW, K), (RW - 1, R), (RW - 2, R), (RW - 3, K), (RW - 12, K), (RW - 13, R), (RW - 14, K)]:
    d.ellipse([CX - r, CY - r, CX + r, CY + r], outline=c)
for i in range(36):
    a = i * math.tau / 36 + 0.05
    ca, sa = math.cos(a), math.sin(a)
    # spoke (every third is a heavy one)
    if i % 3 == 0:
        d.line([(CX + 9 * ca, CY + 9 * sa), (CX + (RW - 13) * ca, CY + (RW - 13) * sa)], fill=K, width=3)
        d.line([(CX + 9 * ca, CY + 9 * sa), (CX + (RW - 14) * ca, CY + (RW - 14) * sa)], fill=WOOD, width=1)
    else:
        d.line([(CX + 30 * ca, CY + 30 * sa), (CX + (RW - 13) * ca, CY + (RW - 13) * sa)], fill=WOODD)
    # scoop: a little bucket that stays level; full on the descending (right) side
    bx, by = CX + (RW - 7) * ca, CY + (RW - 7) * sa
    full = ca > 0.15 and sa > -0.55
    d.polygon([(bx - 4, by - 3), (bx + 4, by - 3), (bx + 3, by + 3), (bx - 3, by + 3)], fill=WAT if full else WH, outline=K)
    if full:
        d.line([(bx - 3, by - 2), (bx + 3, by - 2)], fill=WH)
d.ellipse([CX - 30, CY - 30, CX + 30, CY + 30], outline=K)
d.ellipse([CX - 28, CY - 28, CX + 28, CY + 28], outline=WOODD)
d.ellipse([CX - 10, CY - 10, CX + 10, CY + 10], fill=Y, outline=K)
d.ellipse([CX - 4, CY - 4, CX + 4, CY + 4], fill=K)
# water falling from the spout into the scoop at two o'clock, and spilling at the bottom
for y in range(420, 432, 2):
    d.point((243, y), fill=B); d.point((244, y + 1), fill=B)
for k in range(8):
    d.line([(CX + 30 + k * 4, GY - 22 + k % 3), (CX + 30 + k * 4, GY - 14)], fill=B)
# the escapement — 'celestial balance': a steelyard over the wheel with its stop and chain
d.line([(170, 352), (262, 358)], fill=K, width=3)
d.line([(170, 351), (262, 357)], fill=Y)
d.polygon([(214, 356), (208, 346), (220, 346)], fill=K)                # fulcrum
d.rectangle([205, 340, 223, 346], fill=R, outline=K)
d.line([(172, 353), (172, 372)], fill=K); d.rectangle([168, 372, 176, 380], fill=K)        # counterweight
d.line([(258, 358), (255, 372)], fill=K); d.polygon([(250, 372), (260, 372), (256, 380)], fill=K)  # checking fork on the rim
d.line([(236, 356), (236, 366)], fill=K)

# -- chain drive up through both floors to the armillary sphere (the 'celestial ladder')
for y in range(190, CY - 8, 5):
    d.rectangle([CX - 6, y, CX - 4, y + 2], outline=K)
    d.rectangle([CX + 4, y + 2, CX + 6, y + 4], outline=K)
d.rectangle([CX - 9, FY - 1, CX + 9, FY + 8], fill=WALL, outline=K)         # slot through the floor
d.rectangle([CX - 9, PY - 1, CX + 9, PY + 10], fill=WALL, outline=K)
for y in range(FY + 1, FY + 8, 5):
    d.rectangle([CX - 6, y, CX - 4, y + 2], outline=K); d.rectangle([CX + 4, y + 2, CX + 6, y + 4], outline=K)
for y in range(PY + 1, PY + 9, 5):
    d.rectangle([CX - 6, y, CX - 4, y + 2], outline=K); d.rectangle([CX + 4, y + 2, CX + 6, y + 4], outline=K)

# -- left: the vertical shaft with five horizontal wheels of jacks, and the pagoda front in section
SX = 122
d.rectangle([SX - 2, FY + 8, SX + 2, GY - 1], fill=K)
d.line([(SX - 1, FY + 8), (SX - 1, GY - 1)], fill=Y)
# pagoda facade: a thin tiered screen at far left with door openings
d.rectangle([tx(GY, -1) + 8, FY + 8, tx(GY, -1) + 15, GY - 1], fill=G, outline=K)
robes = [R, B, G, R, B]
for k in range(5):
    y = 372 + k * 34
    # horizontal wheel seen edge-on, with teeth
    d.rectangle([SX - 24, y, SX + 24, y + 3], fill=WOOD, outline=K)
    for x in range(SX - 24, SX + 25, 4):
        d.line([(x, y + 3), (x, y + 5)], fill=K)
    # jacks standing on the wheel: robed figures with tablets, bells, gongs
    for j, x in enumerate([SX - 20, SX - 11, SX + 9, SX + 18]):
        c = robes[(k + j) % 5]
        d.polygon([(x - 3, y - 1), (x - 2, y - 9), (x + 2, y - 9), (x + 3, y - 1)], fill=c, outline=K)
        d.ellipse([x - 2, y - 13, x + 2, y - 9], fill=WH, outline=K)
        d.point((x, y - 14), fill=K)
        if j == 0:
            d.rectangle([x - 6, y - 10, x - 4, y - 4], fill=WH, outline=K)      # hour tablet, held to the door
        elif j == 3 and k < 2:
            d.ellipse([x + 3, y - 9, x + 7, y - 5], fill=Y, outline=K)          # gong
    # door in the facade for this tier, a tiny eave over it outside
    dx = tx(y, -1)
    d.rectangle([dx + 9, y - 14, dx + 14, y - 1], fill=K)
    d.polygon([(dx - 9, y - 16), (dx + 8, y - 20), (dx + 8, y - 16)], fill=G, outline=K)
    d.line([(dx - 9, y - 16), (dx - 12, y - 19)], fill=K)
    # bearing block
    d.rectangle([SX - 4, y + 5, SX + 4, y + 8], fill=K)
# crown gear from great-wheel axle to the jack shaft
d.line([(SX + 2, CY), (CX - 10, CY)], fill=K, width=3); d.line([(SX + 2, CY - 1), (CX - 10, CY - 1)], fill=Y)
d.rectangle([SX + 3, CY - 9, SX + 7, CY + 9], fill=Y, outline=K)
for y in range(CY - 9, CY + 10, 3):
    d.line([(SX + 7, y), (SX + 9, y)], fill=K)

# a clock-keeper with a lamp, checking the tanks; his ladder
d.line([(260, GY - 1), (270, 470)], fill=K); d.line([(267, GY - 1), (277, 470)], fill=K)
for i in range(7):
    y = GY - 6 - i * 10; x = 261 + i * 1.5
    d.line([(x, y), (x + 7, y)], fill=K)
def person(x, y, robe, h=17, hat=True, arm=None):
    d.polygon([(x - 4, y), (x - 3, y - h + 6), (x + 3, y - h + 6), (x + 4, y)], fill=robe, outline=K)
    d.ellipse([x - 2, y - h + 1, x + 2, y - h + 5], fill=WH, outline=K)
    if hat:
        d.line([(x - 3, y - h), (x + 3, y - h)], fill=K); d.point((x, y - h - 1), fill=K)
    if arm:
        d.line([(x + 2 * arm, y - h + 8), (x + 7 * arm, y - h + 4)], fill=K)
person(240, GY - 13, B, arm=1)
d.ellipse([246, GY - 30, 250, GY - 26], fill=Y, outline=R)

# ================= middle chamber: the celestial globe, half sunk in its casing
GX, GYc, GR = 152, 300, 27
d.rectangle([tx(FY, -1) + 9, PY + 10, tx(FY, 1) - 9, FY - 1], fill=mix(B, K, 0.55))       # the dark room
for x in range(100, 300, 13):                                                             # lattice window light
    pass
d.ellipse([GX - GR, GYc - GR, GX + GR, GYc + GR], fill=B, outline=Y)
random.seed(4)
for _ in range(46):                                                                         # its stars were pearls
    a, r = random.random() * math.tau, GR * math.sqrt(random.random()) * 0.92
    d.point((GX + r * math.cos(a), GYc + r * math.sin(a)), fill=WH)
d.arc([GX - GR, GYc - 9, GX + GR, GYc + 9], 180, 360, fill=Y)                               # equator
d.arc([GX - GR, GYc - 20, GX + GR, GYc + 2], 190, 350, fill=R)                              # ecliptic
d.line([(GX - 10, GYc - GR - 5), (GX + 10, GYc + GR + 5)], fill=Y)                          # polar axis
d.rectangle([GX - GR - 8, GYc + 4, GX + GR + 8, FY - 1], fill=WOOD, outline=K)               # casing = horizon
for x in range(GX - GR - 4, GX + GR + 8, 8):
    d.rectangle([x, GYc + 9, x + 4, FY - 5], outline=WOODD)
d.line([(GX - GR - 10, GYc + 4), (GX + GR + 10, GYc + 4)], fill=K, width=2)
# drive wheel under the globe
d.rectangle([GX + GR + 9, FY - 8, CX - 10, FY - 5], fill=Y, outline=K)
# lattice window and two scholars arguing about the pole star
wx0 = 232
d.rectangle([wx0, 268, wx0 + 50, 318], fill=mix(Y, WH, 0.4), outline=K)
for i in range(1, 5):
    d.line([(wx0 + i * 10, 268), (wx0 + i * 10, 318)], fill=K); d.line([(wx0, 268 + i * 10), (wx0 + 50, 268 + i * 10)], fill=K)
person(214, FY - 1, R, h=19, arm=-1)
person(226, FY - 1, G, h=18)
# hanging lamp
d.line([(250, PY + 10), (250, 262)], fill=Y); d.polygon([(246, 258), (254, 258), (252, 266), (248, 266)], fill=Y, outline=R)
# room posts
for x in (tx(FY, -1) + 9, tx(FY, 1) - 14):
    d.rectangle([x, PY + 10, x + 5, FY - 1], fill=R, outline=K)

# ================= outside skin details: left half keeps its boards (section is only "opened" on the works)
# eave skirt around the platform
ex0, ex1 = tx(PY, -1) - 26, tx(PY, 1) + 26
d.polygon([(ex0 - 6, PY + 13), (ex0, PY + 9), (tx(PY, -1) + 2, PY - 3), (tx(PY, 1) - 2, PY - 3), (ex1, PY + 9), (ex1 + 6, PY + 13)], fill=G, outline=K)
for x in range(int(ex0) + 4, int(ex1), 5):
    t = (x - 200) / 130
    d.line([(200 + (x - 200) * 0.8, PY - 2), (x, PY + 11)], fill=K)
d.line([(ex0 - 6, PY + 13), (ex0 - 12, PY + 7)], fill=K, width=2); d.line([(ex1 + 6, PY + 13), (ex1 + 12, PY + 7)], fill=K, width=2)
d.line([(ex0 - 6, PY + 14), (ex1 + 6, PY + 14)], fill=K)
for x in range(int(ex0) - 2, int(ex1) + 6, 6):                                             # round tile ends
    d.ellipse([x - 2, PY + 12, x + 2, PY + 16], fill=Y, outline=K)
# wind-bells at the eave corners
for x in (ex0 - 12, ex1 + 12):
    d.line([(x, PY + 7), (x, PY + 15)], fill=K); d.polygon([(x - 2, PY + 15), (x + 2, PY + 15), (x + 3, PY + 20), (x - 3, PY + 20)], fill=Y, outline=K)

# ================= top platform: balustrade, armillary sphere, pavilion roof
TOP = 148
d.rectangle([tx(PY, -1) - 2, PY - 6, tx(PY, 1) + 2, PY - 3], fill=WH, outline=K)
# pavilion posts
for x in (118, 276):
    d.rectangle([x, TOP, x + 6, PY - 6], fill=R, outline=K)
    d.polygon([(x - 6, TOP + 8), (x, TOP), (x + 6, TOP), (x + 12, TOP + 8), (x + 6, TOP + 5), (x, TOP + 5)], fill=G, outline=K)     # bracket set
# balustrade
for x in range(104, 298, 8):
    d.line([(x, PY - 6), (x, PY - 22)], fill=K)
d.rectangle([102, PY - 24, 298, PY - 22], fill=R, outline=K)
d.line([(102, PY - 14), (298, PY - 14)], fill=K)
for x in range(104, 298, 32):
    d.rectangle([x - 2, PY - 29, x + 2, PY - 6], fill=R, outline=K); d.ellipse([x - 3, PY - 33, x + 3, PY - 27], fill=Y, outline=K)
# armillary sphere
AX, AY, AR = 198, 196, 36
BR_ = mix(Y, R, 0.25)
# stand: cross-shaped water-level base and four dragon columns
d.polygon([(AX - 44, PY - 7), (AX - 38, PY - 14), (AX + 38, PY - 14), (AX + 44, PY - 7)], fill=Y, outline=K)
d.rectangle([AX - 30, PY - 13, AX + 30, PY - 11], fill=WAT)
for s in (-1, 1):
    for off in (16, 34):
        pts = bez((AX + s * off, PY - 14), (AX + s * (off + 12), PY - 26), (AX + s * (off - 10), PY - 30), (AX + s * (off * 0.75 + 4), AY + AR * 0.55 + 4), 14)
        d.line(pts, fill=K, width=4); d.line(pts, fill=G, width=2)
        hx, hy = pts[-1]
        d.ellipse([hx - 3, hy - 4, hx + 3, hy + 2], fill=G, outline=K); d.point((hx + s, hy - 2), fill=Y)
def ringel(cx, cy, rx, ry, rot, col, w=3):
    pts = []
    for i in range(49):
        a = i * math.tau / 48
        x, y = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + x * math.cos(rot) - y * math.sin(rot), cy + x * math.sin(rot) + y * math.cos(rot)))
    d.line(pts, fill=K, width=w + 2); d.line(pts, fill=col, width=w)
ringel(AX, AY, AR, AR, 0, Y, 3)                         # meridian ring
ringel(AX, AY, AR, 8, 0, Y, 2)                          # horizon ring
ringel(AX, AY, AR - 5, 11, -0.61, R, 2)                 # equator (tilted to Kaifeng's latitude, 35 deg)
ringel(AX, AY, AR - 5, 13, -0.61 + 0.41, G, 2)          # ecliptic
ringel(AX, AY, AR - 11, AR - 11, 0, WH, 1)              # inner declination ring
pa = math.radians(-55)
d.line([(AX + (AR + 7) * math.cos(pa), AY + (AR + 7) * math.sin(pa)), (AX - (AR + 7) * math.cos(pa), AY - (AR + 7) * math.sin(pa))], fill=K, width=3)   # polar axis
d.line([(AX + (AR + 7) * math.cos(pa), AY + (AR + 7) * math.sin(pa)), (AX - (AR + 7) * math.cos(pa), AY - (AR + 7) * math.sin(pa))], fill=WH, width=1)   # sighting tube
d.ellipse([AX - 3, AY - 3, AX + 3, AY + 3], fill=B, outline=K)
for i in range(24):                                     # graduations on the meridian ring
    a = i * math.tau / 24
    d.point((AX + AR * math.cos(a), AY + AR * math.sin(a)), fill=K)
# the astronomer at the tube, and an assistant writing it down
person(252, PY - 7, B, h=20, arm=-1)
person(136, PY - 7, R, h=18)
d.rectangle([140, PY - 19, 146, PY - 15], fill=WH, outline=K)
# roof: hipped, sweeping eaves, green tile
RY = TOP
roofpts = bez((92, RY + 6), (120, RY - 2), (150, RY - 26), (168, RY - 46), 14) + bez((228, RY - 46), (246, RY - 26), (276, RY - 2), (308, RY + 6), 14)
d.polygon(roofpts + [(300, RY + 8), (100, RY + 8)], fill=G, outline=K)
for i in range(-13, 14):                                # tile ribs fan from the ridge
    x_top = 198 + i * 2.3; x_bot = 198 + i * 7.6
    d.line([(x_top, RY - 45), (x_bot, RY + 6)], fill=K if i % 2 else mix(G, K, 0.5))
d.rectangle([166, RY - 50, 230, RY - 45], fill=Y, outline=K)                              # ridge
for x, s in ((166, -1), (230, 1)):                                                         # ridge-end owls' tails
    d.polygon([(x, RY - 45), (x + s * 2, RY - 58), (x - s * 5, RY - 62), (x - s * 3, RY - 52), (x - s * 8, RY - 45)], fill=Y, outline=K)
d.line([(92, RY + 6), (84, RY - 2)], fill=K, width=2); d.line([(308, RY + 6), (316, RY - 2)], fill=K, width=2)
d.rectangle([98, RY + 7, 302, RY + 9], fill=R, outline=K)
for x in range(96, 306, 6):
    d.ellipse([x - 2, RY + 5, x + 2, RY + 9], fill=Y, outline=K)
# finial + pennant
d.line([(198, RY - 50), (198, RY - 76)], fill=K, width=2)
d.ellipse([194, RY - 62, 202, RY - 54], fill=Y, outline=K)
d.polygon([(199, RY - 76), (226, RY - 72), (214, RY - 68), (224, RY - 63), (199, RY - 65)], fill=R, outline=K)

# ================= outside: stair on the right flank, a pine on the left, people in the yard
# stair (two flights)
def flight(x0, y0, x1, y1, n):
    d.polygon([(x0, y0), (x1, y1), (x1, y1 + 6), (x0, y0 + 6)], fill=WOOD, outline=K)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; y = y0 + (y1 - y0) * i / n
        d.line([(x, y), (x, y - 12)], fill=K)
    d.line([(x0, y0 - 12), (x1, y1 - 12)], fill=R, width=2)
flight(366, GY, 322, 440, 9)
d.rectangle([312, 440, 330, 444], fill=WOOD, outline=K)
flight(tx(440, 1) + 2, 440, tx(350, 1) + 30, 352, 9) if False else None
d.line([(322, 444), (322, GY)], fill=K); d.line([(344, 494), (344, GY)], fill=K)
person(350, 505, G, h=15)
# door at the foot of the stair into the tower
d.rectangle([tx(470, 1) - 7, 412, tx(470, 1) + 3, 440], fill=K)
# pine, left
d.line(bez((30, GY + 4), (38, 500), (20, 470), (36, 430), 16), fill=K, width=5)
d.line(bez((30, GY + 4), (38, 500), (20, 470), (36, 430), 16), fill=WOODD, width=2)
for (px, py, w) in [(36, 428, 30), (20, 446, 22), (50, 452, 20), (30, 410, 20), (14, 472, 14)]:
    d.ellipse([px - w, py - 6, px + w, py + 5], fill=mix(G, K, 0.35), outline=K)
    for x in range(int(px - w) + 3, int(px + w) - 2, 3):
        d.line([(x, py - 4 + (x % 2)), (x + 1, py + 2)], fill=G)
# yard: officials arriving for the dawn reading, a water-carrier with yoke
person(86, 572, R, h=22); person(100, 576, B, h=22, arm=1)
person(40, 560, K, h=18)
d.line([(28, 546), (52, 546)], fill=K); d.line([(28, 546), (28, 556)], fill=K); d.line([(52, 546), (52, 556)], fill=K)
d.rectangle([24, 556, 32, 563], fill=WOOD, outline=K); d.rectangle([48, 556, 56, 563], fill=WOOD, outline=K)
person(312, 582, G, h=24, arm=-1)
person(205, 586, B, h=14, hat=False)   # a child, looking up
d.line([(205, 576), (207, 566)], fill=K)

# ================= title slip and seal
d.rectangle([353, 26, 381, 178], fill=WH, outline=K)
d.rectangle([355, 28, 379, 176], outline=R)
vtext(img, "水運儀象臺", 367, 34, 24, K, gap=4)
seal(img, 356, 186, size=11)
f = font(11, "serifb")
d.rectangle([14, 20, 150, 62], fill=B)
tracked(d, (18, 24), "SU SONG'S CLOCK", f, WH, track=1, anchor="l")
d.text((18, 40), "Kaifeng, 1094  ·  in section", font=font(11, "serifi"), fill=Y)

finish(img)
