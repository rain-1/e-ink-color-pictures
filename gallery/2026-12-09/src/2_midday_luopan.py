"""Midday — Luopan. A geomancer's compass, south at the top, drawn ring by ring.
Rings (centre out): heaven pool + needle, eight trigrams (Later Heaven), their names,
twelve branches, twenty-four mountains, twenty-four solar terms (today's term, 大雪
'Great Snow', is the red cell), twenty-eight lunar mansions, 360 degrees."""
import math
from common import *

img, d = canvas(R)
CX, CY = 200, 300

# ---- ground: red lacquer with a key-fret woven in darker red
DR = mix(R, K, 0.45)
for gy in range(0, H, 20):
    for gx in range(0, W, 20):
        x, y = gx + 2, gy + 2
        pts = [(x, y + 16), (x, y), (x + 16, y), (x + 16, y + 12), (x + 4, y + 12), (x + 4, y + 4), (x + 12, y + 4), (x + 12, y + 8), (x + 8, y + 8)]
        d.line(pts, fill=DR, width=1)

# ---- black lacquer board with brass corners
bx0, by0, bx1, by1 = 6, 106, 393, 493
d.rectangle([bx0 + 4, by0 + 5, bx1 + 4, by1 + 5], fill=mix(R, K, 0.75))
d.rectangle([bx0, by0, bx1, by1], fill=K)
d.rectangle([bx0 + 4, by0 + 4, bx1 - 4, by1 - 4], outline=Y)
d.rectangle([bx0 + 7, by0 + 7, bx1 - 7, by1 - 7], outline=R)
# corner clouds (ruyi curls) and the four directions; south is up, so east is left
for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
    ox, oy = CX + sx * 163, CY + sy * 163
    for k, r in enumerate([18, 13, 8, 4]):
        d.ellipse([ox - r, oy - r, ox + r, oy + r], outline=[Y, R, Y, G][k])
    for a in range(0, 360, 30):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.line([(ox + 20 * ca, oy + 20 * sa), (ox + 24 * ca, oy + 24 * sa)], fill=Y)
    # small curls trailing toward the centre of each edge
    for t in range(1, 6):
        r = 7 - t
        d.arc([ox - sx * (22 + t * 15) - r, oy + sy * 8 - r, ox - sx * (22 + t * 15) + r, oy + sy * 8 + r], 0, 300, fill=G if t % 2 else Y)
        d.arc([ox + sx * 8 - r, oy - sy * (22 + t * 15) - r, ox + sx * 8 + r, oy - sy * (22 + t * 15) + r], 60, 360, fill=G if t % 2 else Y)

def ring(r0, r1, fill, outline=K):
    d.ellipse([CX - r1, CY - r1, CX + r1, CY + r1], fill=fill, outline=outline)

def pol(r, bearing):
    """bearing: compass degrees clockwise from north; south is drawn at the top."""
    a = math.radians(bearing)
    return CX - r * math.sin(a) * -1 * -1 if False else (CX + r * math.sin(a + math.pi) * -1, CY + r * math.cos(a))

# with south up and looking down on the plate: north at bottom, east at LEFT, west at right
def P(r, bearing):
    a = math.radians(bearing)
    return (CX - r * math.sin(a), CY + r * math.cos(a))

def rot_for(bearing):
    # glyph tops point outward
    return 180 - bearing if False else (bearing + 180) % 360 * 1.0

def glyph_out(ch, r, bearing, size, colour):
    # outward direction angle on screen
    x, y = P(r, bearing)
    ang = math.degrees(math.atan2(-(y - CY), x - CX)) - 90
    put_glyph(img, ch, x, y, size, colour, angle=ang)

def spokes(r0, r1, n, offset=0.0, fill=K):
    for i in range(n):
        b = offset + i * 360 / n
        d.line([P(r0, b), P(r1, b)], fill=fill)

def sector(r0, r1, b0, b1, fill):
    pts = [P(r1, b0 + (b1 - b0) * i / 12) for i in range(13)] + [P(r0, b1 - (b1 - b0) * i / 12) for i in range(13)]
    d.polygon(pts, fill=fill)

OR = mix(Y, R, 0.5)
CREAM = mix(Y, WH, 0.6)

# --- outermost: 360 degrees
ring(0, 188, K)
ring(0, 186, Y)
for i in range(360):
    L = 9 if i % 10 == 0 else (6 if i % 5 == 0 else 3)
    d.line([P(185, i), P(185 - L, i)], fill=R if i % 90 == 0 else K)
ring(0, 175, Y)
# --- 28 lunar mansions (unequal in truth; drawn equal), on white
ring(0, 174, WH)
MANS = "角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫"
# East palace sits in the east: start 角 at SE-ish and run counter-clockwise as the sky does
for i, ch in enumerate(MANS):
    b0 = 135 - i * 360 / 28
    if (i // 7) % 2 == 0:
        sector(153, 174, b0 - 360 / 28, b0, CREAM)
for i, ch in enumerate(MANS):
    b0 = 135 - i * 360 / 28
    glyph_out(ch, 163.5, b0 - 180 / 28, 13, [G, K, mix(WH, K, 1), B][i // 7] if False else [mix(G, K, .35), K, K, B][i // 7])
d.ellipse([CX - 174, CY - 174, CX + 174, CY + 174], outline=K)
spokes(153, 174, 28, offset=135)
# --- 24 solar terms, two characters each, stacked radially
ring(0, 153, Y)
TERMS = ["冬至", "小寒", "大寒", "立春", "雨水", "驚蟄", "春分", "清明", "穀雨", "立夏", "小滿", "芒種",
         "夏至", "小暑", "大暑", "立秋", "處暑", "白露", "秋分", "寒露", "霜降", "立冬", "小雪", "大雪"]
for i, t in enumerate(TERMS):
    bc = i * 15          # 冬至 centred on north
    today = (t == "大雪")
    if today:
        sector(123, 153, bc - 7.5, bc + 7.5, R)
    elif i % 2 == 0:
        sector(123, 153, bc - 7.5, bc + 7.5, OR)
    col = WH if today else K
    glyph_out(t[0], 145, bc, 12, col)
    glyph_out(t[1], 131, bc, 12, col)
d.ellipse([CX - 153, CY - 153, CX + 153, CY + 153], outline=K)
spokes(123, 153, 24, offset=7.5)
# --- 24 mountains
ring(0, 123, WH)
MOUNT = "子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"
for i, ch in enumerate(MOUNT):
    bc = i * 15
    if ch in "艮巽坤乾":
        sector(100, 123, bc - 7.5, bc + 7.5, K); col = Y
    elif ch in "子卯午酉":
        sector(100, 123, bc - 7.5, bc + 7.5, R); col = WH
    else:
        col = R if i % 2 else K
    glyph_out(ch, 111.5, bc, 15, col)
d.ellipse([CX - 123, CY - 123, CX + 123, CY + 123], outline=K)
spokes(100, 123, 24, offset=7.5)
# --- a thin green band of 72 ticks ("seventy-two dragons")
ring(0, 100, G)
for i in range(72):
    d.line([P(99, i * 5), P(94, i * 5)], fill=Y if i % 3 else WH)
# --- 12 branches
ring(0, 93, Y)
BR = "子丑寅卯辰巳午未申酉戌亥"
for i, ch in enumerate(BR):
    if i % 2 == 0:
        sector(72, 93, i * 30 - 15, i * 30 + 15, CREAM)
    glyph_out(ch, 82.5, i * 30, 15, K)
d.ellipse([CX - 93, CY - 93, CX + 93, CY + 93], outline=K)
spokes(72, 93, 12, offset=15)
# --- eight trigrams: names, then the figures themselves
ring(0, 72, K)
TRI = [("坎", "010", 0), ("艮", "001", 45), ("震", "100", 90), ("巽", "011", 135),   # lines bottom->top, 1 = solid
       ("離", "101", 180), ("坤", "000", 225), ("兌", "110", 270), ("乾", "111", 315)]
for name, lines, b in TRI:
    glyph_out(name, 63, b, 13, Y if b % 90 else R)
ring(0, 54, WH)
for name, lines, b in TRI:
    for k, bit in enumerate(lines):          # bottom line nearest the centre
        r = 34 + k * 6
        half = 9.5
        a0, a1 = b - math.degrees(half / r), b + math.degrees(half / r)
        for rr in (r, r + 1, r + 2):
            if bit == "1":
                d.line([P(rr, a0 + (a1 - a0) * j / 8) for j in range(9)], fill=K)
            else:
                g = (a1 - a0) * 0.18
                m = (a0 + a1) / 2
                d.line([P(rr, a0 + (m - g - a0) * j / 4) for j in range(5)], fill=K)
                d.line([P(rr, m + g + (a1 - m - g) * j / 4) for j in range(5)], fill=K)
spokes(30, 54, 8, offset=22.5, fill=R)
d.ellipse([CX - 54, CY - 54, CX + 54, CY + 54], outline=K)
# --- heaven pool: water-blue well, needle red to the south (up)
ring(0, 30, K)
ring(0, 28, Y)
ring(0, 25, mix(B, WH, 0.75))
d.ellipse([CX - 25, CY - 25, CX + 25, CY + 25], outline=K)
d.line([(CX, CY - 24), (CX, CY + 24)], fill=R)          # the red meridian thread
d.line([(CX - 24, CY), (CX + 24, CY)], fill=mix(B, WH, 0.3))
tilt = math.radians(3)   # a little declination — Shen Kuo noticed it, c. 1088
def N(r, off=0.0, side=0.0):
    return (CX + r * math.sin(tilt) + side * math.cos(tilt), CY - r * math.cos(tilt) + side * math.sin(tilt))
d.polygon([N(22), N(0, side=3), N(0, side=-3)], fill=R, outline=K)
d.polygon([N(-22), N(0, side=3), N(0, side=-3)], fill=K)
d.ellipse([CX - 3, CY - 3, CX + 3, CY + 3], fill=Y, outline=K)

# ---- the red thread across the whole plate (the reading line), and its two beads
d.line([P(188, 180), P(196, 180)], fill=Y, width=3)
d.line([P(188, 0), P(196, 0)], fill=Y, width=3)

# ---- title cartouche, top; caption, bottom
d.rectangle([118, 22, 281, 86], fill=K)
d.rectangle([121, 25, 278, 83], outline=Y)
put_glyph(img, "羅", 166, 54, 44, Y)
put_glyph(img, "盤", 232, 54, 44, Y)
for x in (132, 267):
    d.ellipse([x - 4, 50, x + 4, 58], fill=R)
# the four directions at the edges of the board
put_glyph(img, "南", 200, 97, 15, WH); put_glyph(img, "北", 200, 503, 15, WH)
d.rectangle([188, 88, 212, 106], outline=None)
f = font(12, "serifb")
d.rectangle([40, 517, 359, 579], fill=K)
d.rectangle([43, 520, 356, 576], outline=Y)
tracked(d, (188, 526), "THE SOUTH-POINTING NEEDLE", f, Y, track=2)
fi = font(12, "serifi")
d.text((188, 546), "south is up; the red cell is Great Snow,", font=fi, fill=WH, anchor="ma")
d.text((188, 560), "the solar term we are in today", font=fi, fill=WH, anchor="ma")
seal(img, 334, 522, size=11)
d.rectangle([44, 521, 46, 575], fill=R)

finish(img)
