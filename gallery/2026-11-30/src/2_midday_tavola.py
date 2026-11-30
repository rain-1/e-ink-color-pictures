# Midday — "Tavola XIII". Black and red ink on white, a yellowed margin.
# A plate in the manner of the Quattro Libri (1570): La Rotonda drawn as Palladio printed it —
# half elevation, half section above; the plan below with its walls poched in red and the
# room sizes written in Vicentine feet.
import math, random
import numpy as np
from lib import *
random.seed(1570)
c = Canvas(WH)
ink, wall = K, R
# ---- sheet: yellowed margin, double rule, foxing
c.a[:] = mix(WH, Y, .22); c.rect(9, 9, 390, 590, WH)
c.rect(6, 6, 393, 593, None, outline=ink); c.rect(9, 9, 390, 590, None, outline=ink)
for _ in range(40):
    x, y = random.randrange(14, 386), random.randrange(14, 586); c.a[y, x] = Y
f_t, f_s, f_n, f_i = font("serif-b", 15), font("serif", 11), font("serif-i", 11), font("serif-i", 12)
c.text((200, 17), "I QVATTRO LIBRI", ink, f_t, "ma", spacing=3)
c.text((200, 36), "DELL'ARCHITETTVRA  ·  LIBRO II  ·  CAP. III", ink, font("serif", 9), "ma", spacing=1)
c.line([(60, 50), (340, 50)], ink); c.line([(60, 52), (340, 52)], wall)
c.text((108, 56), "alzato", wall, f_i, "ma"); c.text((292, 56), "spaccato", wall, f_i, "ma")
# =================== ELEVATION (left of the axis) / SECTION (right) ===================
GY = 256                                                      # ground line
def E(y): return GY - 357 + y                                 # reuse the morning villa's heights
for x in range(22, 380, 3):                                   # ground, hatched below
    c.line([(x, GY + 1), (x - 5, GY + 7)], ink)
c.line([(20, GY), (380, GY)], ink, 2)
def win(x, y, w, h, ped=False):
    c.rect(x, y, x + w, y + h, hatch(ink, WH, 2, 0, 1), outline=ink)
    if ped: c.poly([(x - 2, y - 2), (x + w / 2, y - 6), (x + w + 2, y - 2)], WH, outline=ink)
# -- left: elevation
c.poly([(69, GY), (92, E(338)), (125, E(338)), (125, GY)], WH, outline=ink)                   # side stair
for i in range(8): c.line([(92 - i * 3, E(338) + i * 2.3), (92 - i * 3, GY)], ink)
c.rect(95, E(298), 125, E(338), hatch(ink, WH, 3, 1, 1))                                      # side portico
c.rect(110, E(304), 125, E(338), WH, outline=ink); c.chord((113, E(312), 122, E(326)), 180, 360, hatch(ink, WH, 2, 0, 1)); c.rect(113, E(319), 122, E(338), hatch(ink, WH, 2, 0, 1))
for x in (97, 104): c.rect(x - 2, E(301), x + 2, E(338), WH, outline=ink)
c.rect(93, E(291), 125, E(298), WH, outline=ink)
c.poly([(96, E(278)), (125, E(278)), (125, E(291)), (91, E(291))], hatch(ink, WH, 3, 0, 1), outline=ink)
figure(c, 93, E(278), 9, ink); figure(c, 72, GY, 10, ink, arm=-1)
c.rect(125, E(338), 200, GY, WH, outline=ink)                                                 # basement
for x in (133, 147): win(x, E(344), 6, 6)
c.rect(125, E(280), 200, E(338), WH, outline=ink)
c.line([(125, E(296)), (200, E(296))], ink); c.line([(125, E(294)), (200, E(294))], ink)
c.rect(122, E(277), 200, E(281), WH, outline=ink)
for x in range(124, 200, 4): c.a[E(282), x] = ink
for x in (132, 146): win(x, E(308), 7, 18, True); win(x + 1, E(285), 5, 6)
c.poly([(122, E(277)), (200, E(277)), (200, E(262)), (148, E(262))], hatch(ink, WH, 3, 0, 1), outline=ink)
c.rect(140, E(254), 144, E(266), WH, outline=ink)
c.rect(163, E(254), 200, E(263), WH, outline=ink)
for x in range(167, 200, 6): c.line([(x, E(256)), (x, E(262))], ink)
for i, (hw, y) in enumerate([(37, 254), (33, 250), (28, 246), (22, 243), (15, 240)]):
    c.rect(200 - hw, E(y - 4), 200, E(y), hatch(ink, WH, 3, 1, 0) if i % 2 else WH, outline=ink)
c.chord((186, E(228), 214, E(250)), 180, 270, WH); c.arc((186, E(228), 214, E(250)), 180, 270, ink)
c.rect(196, E(222), 200, E(232), WH, outline=ink); c.poly([(194, E(222)), (200, E(215)), (200, E(222))], WH, outline=ink)
c.circ(200, E(213), 2, WH, outline=ink); c.line([(200, E(211)), (200, E(203))], ink)
c.rect(158, E(298), 200, E(338), hatch(ink, WH, 2, 1, 1))                                     # front portico
c.rect(193, E(310), 200, E(338), ink); win(170, E(314), 6, 14)
for i in range(3):
    x = 162 + i * 15.2
    c.rect(x - 2.5, E(302), x + 2.5, E(336), WH, outline=ink); c.line([(x + 1, E(304)), (x + 1, E(334))], ink)
    c.rect(x - 4, E(299), x + 4, E(302), WH, outline=ink); c.rect(x - 4, E(336), x + 4, E(338), WH, outline=ink)
c.rect(156, E(291), 200, E(299), WH, outline=ink); c.line([(156, E(295)), (200, E(295))], ink)
c.poly([(153, E(291)), (200, E(271)), (200, E(291))], WH, outline=ink); c.poly([(164, E(289)), (200, E(274)), (200, E(289))], hatch(ink, WH, 3, 0, 1), outline=ink)
figure(c, 155, E(291), 11, ink, arm=-1); figure(c, 200, E(271), 11, ink)
c.poly([(158, E(338)), (200, E(338)), (200, GY), (150, GY)], WH)
for y in range(E(338), GY, 2): c.line([(158 - 8 * (y - E(338)) / 18, y), (200, y)], ink)
c.poly([(148, E(330)), (158, E(330)), (150, GY), (138, GY)], WH, outline=ink); figure(c, 146, E(330) + 14, 14, ink, arm=1)
# -- right: section. Cut masonry is red.
c.rect(200, E(280), 275, GY, WH)
c.rect(271, E(280), 275, GY, wall); c.rect(271, E(306), 275, E(326), WH, outline=wall)        # outer wall + window
c.rect(271, E(285), 275, E(291), WH, outline=wall)
c.rect(228, E(262), 232, GY, wall)                                                            # hall wall
c.rect(228, E(312), 232, E(336), WH); c.line([(228, E(312)), (232, E(312))], wall)            # door to the hall
c.rect(200, E(338) - 1, 305, E(338) + 2, wall)                                                # piano nobile floor
c.rect(232, E(296), 271, E(298), wall)                                                        # attic floor
c.arc((232, E(298) - 1, 271, E(298) + 22), 180, 360, wall, 2)                                 # room vault
for x in range(236, 270, 4): c.line([(x, E(299)), (x, E(299) + 2 + 9 * (1 - ((x - 251.5) / 19.5) ** 2) ** .5)], wall)
c.rect(240, E(314), 262, E(336), None, outline=ink); c.line([(240, E(322)), (262, E(322))], ink)   # chimneypiece
c.poly([(238, E(314)), (251, E(306)), (264, E(314))], WH, outline=ink)
c.rect(244, E(324), 258, E(336), hatch(ink, WH, 2, 1, 1)); figure(c, 251, E(306), 7, ink)
c.arc((204, E(338) + 2, 228, GY + 12), 180, 360, wall, 2); c.arc((234, E(338) + 2, 270, GY + 14), 180, 360, wall, 2)   # basement vaults
c.rect(200, GY - 1, 275, GY + 1, wall)
c.poly([(278, E(277)), (232, E(262)), (232, E(259)), (279, E(274))], wall)                    # roof
c.rect(232, E(277), 271, E(280), wall)
for x in range(238, 270, 7): c.line([(x, E(279)), (x + 3, E(266) + (x - 232) * .32)], ink)    # roof truss
# the hall: drum, dome shell, oculus, lantern
c.rect(228, E(254), 237, E(263), wall)
for i, (hw, y) in enumerate([(37, 254), (33, 250), (28, 246), (22, 243), (15, 240)]):
    c.rect(200 + hw - 5, E(y - 4), 200 + hw, E(y), wall)
c.arc((172, E(234), 228, E(290)), 270, 360, wall, 3)                                          # inner shell
for k in range(1, 5):                                                                         # coffer ribs
    a = math.radians(270 + k * 18)
    c.line([(200 + 27 * math.cos(a), E(262) + 27 * math.sin(a)), (200 + 20 * math.cos(a), E(262) + 20 * math.sin(a))], ink)
c.arc((178, E(240), 222, E(284)), 270, 360, ink)
c.rect(200, E(222), 204, E(234), WH, outline=wall); c.poly([(200, E(215)), (206, E(222)), (200, E(222))], wall)
c.line([(200, E(211)), (200, E(203))], ink); c.circ(200, E(213), 2, WH, outline=ink)
c.line([(200, E(296)), (228, E(296))], ink); c.line([(200, E(291)), (228, E(291))], ink)      # gallery balustrade
for x in range(202, 228, 3): c.line([(x, E(291)), (x, E(296))], ink)
c.rect(206, E(308), 220, E(336), None, outline=ink); c.poly([(204, E(308)), (213, E(302)), (222, E(308))], WH, outline=ink)  # hall door
c.rect(209, E(312), 217, E(336), hatch(ink, WH, 2, 0, 1))
for x in (203, 224): c.line([(x, E(298)), (x, E(336))], ink)
for y in (270, 276, 283): c.line([(201, E(y)), (226, E(y))], hatch(ink, WH, 4, 1, 0))         # painted drum
# portico in section, and stair down
c.rect(275, E(298), 305, E(338), WH)
c.rect(300, E(302), 305, E(336), wall); c.rect(298, E(299), 307, E(302), wall); c.rect(298, E(336), 307, E(338), wall)
c.rect(275, E(291), 307, E(298), wall); c.poly([(275, E(278)), (304, E(278)), (309, E(291)), (275, E(291))], WH, outline=wall)
c.line([(277, E(289)), (303, E(280))], ink); c.line([(277, E(281)), (303, E(289))], ink)
c.arc((277, E(300), 297, E(318)), 180, 360, ink)
figure(c, 307, E(278), 9, ink)
pts = [(305, E(338))]
for i in range(8): pts += [(305 + i * 3.2 + 3.2, E(338) + i * 2.3), (305 + i * 3.2 + 3.2, E(338) + (i + 1) * 2.3)]
c.poly(pts + [(331, GY), (305, GY)], wall); figure(c, 330, GY, 10, ink, arm=1)
c.line([(200, 62), (200, GY + 12)], hatch(wall, WH, 6, 0, 1, 4))                              # the axis
# dimension line: height of the order
c.line([(346, E(338)), (346, E(298))], ink); c.line([(343, E(338)), (349, E(338))], ink); c.line([(343, E(298)), (349, E(298))], ink)
c.text((352, E(318)), "18", ink, f_n, "lm"); c.text((352, E(350)), "P.", ink, f_n, "lm")
c.line([(52, E(338)), (52, GY)], ink); c.line([(49, E(338)), (55, E(338))], ink); c.line([(49, GY), (55, GY)], ink)
c.text((44, E(347)), "8", ink, f_n, "rm")
# =================== PLAN ===================
CX, CY, S = 200, 424, 75
c.text((30, 276), "pianta", wall, f_i, "la")
c.line([(64, CY), (336, CY)], hatch(ink, WH, 6, 1, 0, 3)); c.line([(CX, 288), (CX, 560)], hatch(ink, WH, 6, 0, 1, 3))
def sym(fn):
    """call fn with the 4 rotations: maps local (u,v) -> canvas"""
    for (a, b, cc, d) in [(1, 0, 0, 1), (0, -1, 1, 0), (-1, 0, 0, -1), (0, 1, -1, 0)]:
        fn(lambda u, v: (CX + a * u + b * v, CY + cc * u + d * v))
def box(T, u0, v0, u1, v1, p, outline=None):
    c.poly([T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)], p, outline)
c.rect(CX - S, CY - S, CX + S, CY + S, wall); c.rect(CX - S + 5, CY - S + 5, CX + S - 5, CY + S - 5, WH)
def quadrants(T):
    # portico + stair on the -v side; then the walls that repeat four times
    box(T, -42, -S - 30, 42, -S, WH, ink)
    for u in (-42, 39): box(T, u, -S - 16, u + 3, -S, wall)                       # arched flank walls
    for u in (-37.5, -22.5, -7.5, 7.5, 22.5, 37.5):
        x, y = T(u, -S - 27); c.circ(x, y, 2.6, ink)
    for u in (-40.5, 40.5):
        x, y = T(u, -S - 20); c.circ(x, y, 2.2, ink)
    box(T, -34, -S - 56, 34, -S - 30, WH, ink)
    for i in range(1, 10):
        c.line([T(-34, -S - 30 - i * 2.6), T(34, -S - 30 - i * 2.6)], ink)
    for u in (-42, 34): box(T, u, -S - 56, u + 8, -S - 30, hatch(wall, WH, 2, 1, 1), ink)
    for u in (-38, 38):
        x, y = T(u, -S - 52); c.rect(x - 2, y - 2, x + 2, y + 2, ink)             # statue plinths
    for u in (-10, 7): box(T, u, -S, u + 3, -30, wall)                            # corridor walls
    box(T, -7, -S, 7, -S + 5, WH); c.line([T(-7, -S), T(-7, -S + 5)], ink); c.line([T(7, -S), T(7, -S + 5)], ink)   # great door
    # per-quadrant walls (this rotation owns the quadrant u>0, v<0)
    box(T, 10, -37, S - 5, -34, wall); box(T, 34, -34, 37, -10, wall); box(T, 34, -10, S - 5, -7, wall)
    box(T, 10, -34, 34, -10, hatch(wall, WH, 3, 1, 1))                            # stair in the spandrel
    for (u0, v0, u1, v1) in [(48, -37, 58, -34), (34, -27, 37, -19), (7, -58, 10, -48), (20, -37, 28, -34)]:
        box(T, u0, v0, u1, v1, WH)                                                # doors
    for (u0, v0, u1, v1) in [(S - 5, -60, S, -50), (S - 5, -26, S, -18), (24, -S, 34, -S + 5), (52, -S, 62, -S + 5)]:
        box(T, u0, v0, u1, v1, WH, ink)                                           # windows
    for (u0, v0, u1, v1) in [(12, -68, 68, -39), (39, -32, 68, -12)]:             # vault lines
        c.line([T(u0, v0), T(u1, v1)], hatch(ink, WH, 4, 1, 1, 1)); c.line([T(u1, v0), T(u0, v1)], hatch(ink, WH, 4, 1, -1, 1))
    x, y = T(64, -53); c.rect(x - 2, y - 4, x + 2, y + 4, wall) if abs(T(1, 0)[0] - CX) else c.rect(x - 4, y - 2, x + 4, y + 2, wall)   # hearth
sym(quadrants)
c.circ(CX, CY, 32, wall); c.circ(CX, CY, 28, WH)
for (dx, dy) in [(1, 0), (0, 1)]:
    c.rect(CX - 34 * dx - 6 * dy, CY - 34 * dy - 6 * dx, CX + 34 * dx + 6 * dy, CY + 34 * dy + 6 * dx, WH)   # four doors of the sala
c.circ(CX, CY, 28, None, outline=ink); c.circ(CX, CY, 20, None, outline=ink); c.circ(CX, CY, 5, wall, outline=ink)
for i in range(16):
    a = math.pi * i / 8
    c.line([(CX + 6 * math.cos(a), CY + 6 * math.sin(a)), (CX + 20 * math.cos(a), CY + 20 * math.sin(a))], ink if i % 2 else wall)
for i in range(32):
    a = math.pi * (i + .5) / 16; c.a[int(round(CY + 24 * math.sin(a))), int(round(CX + 24 * math.cos(a)))] = ink
# sizes, in piedi vicentini, as the book gives them
for (x, y, t) in [(160, 371, "26"), (240, 371, "26"), (160, 477, "26"), (240, 477, "26"),
                  (254, 402, "15"), (146, 402, "15"), (254, 446, "15"), (146, 446, "15"),
                  (200, 322, "12"), (200, 527, "12"), (105, 424, "12"), (296, 424, "12")]:
    c.rect(x - 7, y - 6, x + 7, y + 6, WH); c.text((x, y), t, ink, f_n, "mm")
c.rect(CX - 8, CY + 9, CX + 8, CY + 20, WH); c.text((CX, CY + 15), "30", ink, f_n, "mm")
for (x, y, t) in [(200, 302, "A"), (CX - 14, CY - 13, "B"), (224, 358, "C"), (264, 415, "D")]:
    c.text((x, y), t, wall, font("serif-b", 11), "mm")
# compass rose and scale
RX, RY = 345, 545
c.circ(RX, RY, 17, None, outline=ink); c.circ(RX, RY, 13, None, outline=ink)
for i in range(8):
    a = math.pi * i / 4 + math.pi / 4; L = 22 if i % 2 == 1 else 12     # the villa sits 45 deg off the cardinals
    c.poly([(RX + L * math.cos(a), RY + L * math.sin(a)), (RX + 4 * math.cos(a + 1.2), RY + 4 * math.sin(a + 1.2)),
            (RX, RY), (RX + 4 * math.cos(a - 1.2), RY + 4 * math.sin(a - 1.2))], wall if i == 7 else (ink if i % 2 else WH), outline=ink)
c.text((RX + 19, RY - 25), "T", ink, f_s, "mm")
ft = 150 / 80.0
for i in range(5):
    c.rect(30 + i * 10 * ft, 568, 30 + (i + 1) * 10 * ft, 573, ink if i % 2 == 0 else WH, outline=ink)
for i in range(11): c.line([(30 + i * ft, 564), (30 + i * ft, 568)], ink)
for i in range(6): c.text((30 + i * 10 * ft, 580), str(i * 10), ink, font("serif", 9), "mm")
c.text((30, 558), "Piedi Vicentini", ink, font("serif-i", 10), "lm")
c.text((228, 566), "A. Loggia   B. Sala   C. D. Camere", ink, font("serif-i", 10), "mm")
c.text((384, 580), "XIII", wall, font("serif-b", 11), "rm")
c.save()
