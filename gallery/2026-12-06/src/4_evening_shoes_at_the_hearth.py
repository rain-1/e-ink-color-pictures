"""Evening — Shoes at the hearth. The room on Sinterklaasavond: a tiled fireplace,
a carrot in every shoe for the horse, three oranges on the mantel. A Dutch interior
with a chequered floor, drawn as SVG from Python and screened to two-ink weaves."""
import random, math
from common import *
random.seed(18)
o = []; A = o.append
OR = mix(Y, R, .5); DR = mix(R, K, .4); WOOD = mix(Y, R, .3); DWOOD = mix(R, K, .55); PINK = mix(WH, R, .3)
FL = 452          # floor line
defs = f'''<radialGradient id="fg" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{Y}" stop-opacity=".85"/><stop offset="1" stop-color="{Y}" stop-opacity="0"/></radialGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(R,K,.5)}"/><stop offset=".45" stop-color="{mix(R,K,.12)}"/><stop offset="1" stop-color="{R}"/></linearGradient>'''
# ---- wallpaper
A(f'<rect width="400" height="{FL}" fill="url(#wall)"/>')
for row in range(-1, 12):
    for col in range(-1, 9):
        x = col * 50 + (row % 2) * 25; y = row * 40 + 12
        A(f'<g transform="translate({x},{y})"><path d="M0,-15 q9,6 5,14 q9,-2 9,7 q-7,7 -14,2 q-7,5 -14,-2 q0,-9 9,-7 q-4,-8 5,-14 z" fill="none" stroke="{Y}" stroke-width=".9"/>'
          f'<path d="M0,-9 q4,5 0,11 q-4,-6 0,-11 z" fill="{Y}"/><path d="M0,10 v8 M-4,14 h8" stroke="{Y}" stroke-width=".9"/><circle cx="-25" cy="0" r="1.3" fill="{Y}"/></g>')
# skirting
A(f'<rect x="0" y="{FL-16}" width="400" height="16" fill="{DWOOD}"/><path d="M0,{FL-16} h400" stroke="{K}" stroke-width="1"/><path d="M0,{FL-11} h400" stroke="{WOOD}" stroke-width=".8"/>')
# ---- chequered floor in perspective
vx, vy = 200, 300
def fx(xb, y): return vx + (xb - vx) * (y - vy) / (600 - vy)
rows = [FL + (600 - FL) * (k / 7) ** 1.55 for k in range(8)]
A(f'<rect x="0" y="{FL}" width="400" height="{600-FL}" fill="{WH}"/>')
for r in range(7):
    y0, y1 = rows[r], rows[r + 1]
    for c in range(-12, 13):
        xa, xb = 200 + c * 62 - 31, 200 + c * 62 + 31
        if (r + c) % 2 == 0:
            A(f'<polygon points="{fx(xa,y0):.1f},{y0:.1f} {fx(xb,y0):.1f},{y0:.1f} {fx(xb,y1):.1f},{y1:.1f} {fx(xa,y1):.1f},{y1:.1f}" fill="{K}"/>')
        else:   # veining in the pale marble
            mx, my = (fx(xa, y0) + fx(xb, y1)) / 2, (y0 + y1) / 2
            A(f'<path d="M{mx-8-r*2:.1f},{my-2:.1f} q{6+r:.1f},{2+r*.6:.1f} {14+r*3:.1f},-1" stroke="{mix(WH,B,.4)}" stroke-width=".7" fill="none"/>')
A(f'<ellipse cx="200" cy="{FL+34}" rx="190" ry="60" fill="url(#fg)"/>')
# ---- pictures on the wall
def plate(x, y, r):
    A(f'<circle cx="{x}" cy="{y+2}" r="{r}" fill="{DR}"/><circle cx="{x}" cy="{y}" r="{r}" fill="{WH}" stroke="{K}" stroke-width="1"/><circle cx="{x}" cy="{y}" r="{r*.62}" fill="none" stroke="{B}" stroke-width="1"/>')
    for k in range(12):
        a = k * math.pi / 6
        A(f'<path d="M{x+r*.7*math.cos(a):.1f},{y+r*.7*math.sin(a):.1f} q{4*math.cos(a+1):.1f},{4*math.sin(a+1):.1f} {r*.22*math.cos(a):.1f},{r*.22*math.sin(a):.1f}" stroke="{B}" stroke-width="1.2" fill="none"/>')
    A(f'<path d="M{x-r*.4},{y+r*.2} q{r*.4},{r*.25} {r*.8},0 M{x},{y+r*.2} v{-r*.55} M{x+1},{y-r*.32} q{r*.3},{r*.2} 0,{r*.42} z" stroke="{B}" stroke-width="1.1" fill="{mix(WH,B,.4)}"/>')
plate(40, 150, 24); plate(360, 150, 24); plate(40, 92, 15); plate(360, 92, 15)
# the big picture: the steamer under the morning star (this morning's piece, remembered)
px, py, pw, ph = 118, 44, 164, 124
A(f'<rect x="{px-9}" y="{py-9}" width="{pw+18}" height="{ph+18}" fill="{K}"/><rect x="{px-7}" y="{py-7}" width="{pw+14}" height="{ph+14}" fill="{Y}"/>')
for i in range(22):
    A(f'<circle cx="{px-3.5+i*(pw+7)/21:.1f}" cy="{py-3.5}" r="1.3" fill="{OR}"/><circle cx="{px-3.5+i*(pw+7)/21:.1f}" cy="{py+ph+3.5}" r="1.3" fill="{OR}"/>')
for i in range(17):
    A(f'<circle cx="{px-3.5}" cy="{py-3.5+i*(ph+7)/16:.1f}" r="1.3" fill="{OR}"/><circle cx="{px+pw+3.5}" cy="{py-3.5+i*(ph+7)/16:.1f}" r="1.3" fill="{OR}"/>')
A(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{B}" stroke="{K}" stroke-width="1"/>')
A(f'<rect x="{px}" y="{py+52}" width="{pw}" height="20" fill="{mix(B,WH,.5)}"/><rect x="{px}" y="{py+66}" width="{pw}" height="12" fill="{Y}"/><rect x="{px}" y="{py+78}" width="{pw}" height="{ph-78}" fill="{mix(K,B,.7)}"/>')
A(f'<path d="M{px+28},{py+26} a9,9 0 1,0 9,11 a7.5,7.5 0 1,1 -9,-11 z" fill="{WH}"/><path d="M{px+52},{py+12} l1.5,5 l5,1.5 l-5,1.5 l-1.5,5 l-1.5,-5 l-5,-1.5 l5,-1.5 z" fill="{WH}"/>')
sx, sy = px + 40, py + 92
A(f'<path d="M{sx},{sy-12} h92 l8,-3 q-2,14 -12,20 h-80 q-6,-6 -8,-17 z" fill="{K}"/><path d="M{sx+2},{sy+1} h90 l-4,4 h-80 z" fill="{R}"/><rect x="{sx+18}" y="{sy-22}" width="56" height="10" fill="{WH}"/>')
A(f'<rect x="{sx+38}" y="{sy-42}" width="13" height="20" fill="{R}"/><rect x="{sx+38}" y="{sy-36}" width="13" height="4" fill="{Y}"/>')
for (cx, cy, r) in ((sx + 50, sy - 50, 5), (sx + 60, sy - 58, 7), (sx + 74, sy - 64, 9), (sx + 92, sy - 68, 11)):
    A(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WH}"/>')
for i in range(6): A(f'<circle cx="{sx+24+i*9}" cy="{sy-17}" r="1.8" fill="{Y}"/>')
for k in range(5):
    A(f'<path d="M{px+6+k*7},{py+102+k*4} ' + "".join("q4,-3 8,0 " for _ in range(int((pw - 12 - k * 14) / 8))) + f'" stroke="{WH}" stroke-width=".8" fill="none"/>')
A(f'<path d="M{px+pw/2-30},{py-9} L{px+pw/2},{py-30} L{px+pw/2+30},{py-9}" stroke="{K}" stroke-width=".8" fill="none"/><circle cx="{px+pw/2}" cy="{py-30}" r="2" fill="{Y}" stroke="{K}" stroke-width=".6"/>')
# ---- the fireplace
X0, X1, TOP = 62, 338, 232
A(f'<rect x="{X0+6}" y="{TOP}" width="{X1-X0-4}" height="{FL-TOP}" fill="{K}" opacity=".35"/>')      # shadow on the wall
A(f'<rect x="{X0}" y="{TOP}" width="{X1-X0}" height="{FL-TOP}" fill="{WH}" stroke="{K}" stroke-width="1.4"/>')
# tiles: 23px, each with a tiny blue drawing
def minitile(x, y, s, k):
    g = f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{WH}" stroke="{mix(WH,K,.5)}" stroke-width=".7"/>'
    c = x + s / 2; m = y + s / 2
    for (dx, dy) in ((1.6, 1.6), (s - 1.6, 1.6), (1.6, s - 1.6), (s - 1.6, s - 1.6)):
        g += f'<circle cx="{x+dx}" cy="{y+dy}" r="1.5" fill="{B}"/>'
    k %= 8
    if k == 0: g += f'<path d="M{c-6},{m+3} q6,4 12,0 z M{c},{m+3} v-10 M{c+.5},{m-7} q6,4 0,8 z" fill="{B}" stroke="{B}" stroke-width="1"/>'
    elif k == 1: g += f'<path d="M{c-3},{m+7} l1.5,-9 h3 l1.5,9 z" fill="{B}"/><path d="M{c-7},{m-8} l14,12 M{c+7},{m-8} l-14,12" stroke="{B}" stroke-width="1.3"/>'
    elif k == 2: g += f'<path d="M{c},{m+7} v-8 M{c-4},{m-7} q0,7 4,7 q4,0 4,-7 l-2.5,3 l-1.5,-4 l-1.5,4 z M{c},{m+3} q-5,0 -5,-4 M{c},{m+4} q5,0 5,-4" fill="{B}" stroke="{B}" stroke-width="1"/>'
    elif k == 3: g += f'<path d="M{c-7},{m} q7,-8 12,0 q-5,8 -12,0 z M{c+5},{m} l4,-4 v8 z" fill="{B}"/>'
    elif k == 4: g += f'<path d="M{c-8},{m} q4,-6 8,0 q4,-6 8,0" stroke="{B}" stroke-width="1.4" fill="none"/><path d="M{c-6},{m+5} q3,-2 6,0 t6,0" stroke="{B}" stroke-width=".9" fill="none"/>'
    elif k == 5: g += f'<path d="M{c-6},{m+6} v-8 l6,-6 l6,6 v8 z" fill="none" stroke="{B}" stroke-width="1.2"/><rect x="{c-1.5}" y="{m+1}" width="3" height="5" fill="{B}"/>'
    elif k == 6: g += f'<circle cx="{c}" cy="{m}" r="2" fill="{B}"/>' + "".join(f'<ellipse cx="{c+5*math.cos(a):.1f}" cy="{m+5*math.sin(a):.1f}" rx="2.4" ry="1.5" transform="rotate({math.degrees(a):.0f} {c+5*math.cos(a):.1f} {m+5*math.sin(a):.1f})" fill="{B}"/>' for a in [i * math.pi / 3 for i in range(6)])
    else: g += f'<path d="M{c-5},{m+7} l1,-9 q4,-4 8,0 l1,9 z M{c},{m-3} v-4 M{c-2},{m-5.5} h4" fill="{mix(WH,B,.5)}" stroke="{B}" stroke-width="1.1"/>'
    return g
s = 23
OX0, OX1, OT = X0 + 3 * s + 3.5, X1 - 3 * s - 3.5, TOP + 2 * s + 6     # firebox opening
n = 0
yy = TOP + 3
while yy + s <= FL + 1:
    xx = X0 + 3.5
    while xx + s <= X1:
        if not (xx + s > OX0 and xx < OX1 and yy + s > OT):
            A(minitile(xx, yy, s, (n * 5 + int(yy)) % 8 if n % 3 else n)); 
        n += 1; xx += s
    yy += s
# firebox
A(f'<rect x="{OX0-4}" y="{OT-4}" width="{OX1-OX0+8}" height="{FL-OT+4}" fill="{DWOOD}" stroke="{K}" stroke-width="1.2"/>')
A(f'<path d="M{OX0},{FL} V{OT+26} q{(OX1-OX0)/2},-44 {OX1-OX0},0 V{FL} z" fill="{K}"/>')
for r in range(11):   # sooty brick back, lit from below
    y = FL - 8 - r * 13
    if y < OT + 14: break
    for c in range(8):
        bx = OX0 + 8 + c * 18 + (r % 2) * 9
        if bx + 15 < OX1 - 4 and y > OT + 28 - 20 * math.sin(math.pi * (bx + 8 - OX0) / (OX1 - OX0)):
            A(f'<rect x="{bx}" y="{y}" width="15" height="9" fill="{mix(K,R,max(.08,.62-r*.07))}"/>')
# fire
cxf = 200; by = FL - 14
A(f'<ellipse cx="{cxf}" cy="{by-24}" rx="62" ry="58" fill="url(#fg)"/>')
def flame(x, y, w, h, col, lean=0):
    A(f'<path d="M{x-w/2:.1f},{y} q{-w*.25:.1f},{-h*.45:.1f} {w*.22+lean:.1f},{-h*.62:.1f} q{-w*.1:.1f},{-h*.2:.1f} {w*.28+lean:.1f},{-h*.38:.1f} q{w*.5:.1f},{h*.4:.1f} {w*.1-lean:.1f},{h*.52:.1f} q{w*.5:.1f},{h*.1:.1f} {w*.4-lean:.1f},{h*.48:.1f} z" fill="{col}"/>')
for (dx, w, h, ln) in ((-30, 30, 70, -4), (0, 40, 104, 3), (28, 30, 78, 6), (-14, 28, 86, 2), (44, 20, 46, 4), (-46, 20, 44, -3)):
    flame(cxf + dx, by, w, h, R, ln)
for (dx, w, h, ln) in ((-28, 21, 48, -3), (0, 28, 76, 2), (26, 20, 54, 4), (-13, 19, 60, 1), (42, 12, 28, 2), (-44, 12, 26, -2)):
    flame(cxf + dx, by, w, h, OR, ln)
for (dx, w, h, ln) in ((-27, 13, 30, -2), (1, 18, 50, 1), (25, 12, 34, 2), (-12, 11, 38, 0)):
    flame(cxf + dx, by, w, h, Y, ln)
flame(cxf + 1, by, 9, 24, WH); flame(cxf - 26, by, 6, 14, WH)
for _ in range(26):   # sparks
    a = random.uniform(-1, 1); d = random.uniform(40, 120)
    A(f'<circle cx="{cxf+a*42:.1f}" cy="{by-d:.1f}" r="{random.choice([.8,1,1.3])}" fill="{random.choice([Y,Y,OR,WH])}"/>')
# logs and andirons
for (lx, ly, lw, rot) in ((cxf - 40, by - 4, 84, -6), (cxf - 46, by + 3, 92, 4)):
    A(f'<g transform="rotate({rot} {lx+lw/2} {ly})"><rect x="{lx}" y="{ly-6}" width="{lw}" height="12" rx="5" fill="{DWOOD}" stroke="{K}" stroke-width="1"/><ellipse cx="{lx+lw-3}" cy="{ly}" rx="3.5" ry="5.5" fill="{WOOD}" stroke="{K}" stroke-width=".8"/><ellipse cx="{lx+lw-3}" cy="{ly}" rx="1.5" ry="2.6" fill="none" stroke="{K}" stroke-width=".5"/>'
      + "".join(f'<path d="M{lx+8+i*11},{ly-3} h6" stroke="{OR}" stroke-width="1"/>' for i in range(6)) + '</g>')
for ax in (OX0 + 16, OX1 - 16):
    A(f'<path d="M{ax},{FL} v-44" stroke="{K}" stroke-width="3.4"/><circle cx="{ax}" cy="{FL-48}" r="5.5" fill="{Y}" stroke="{K}" stroke-width="1.2"/><circle cx="{ax-1.5}" cy="{FL-50}" r="1.5" fill="{WH}"/><path d="M{ax-7},{FL} q7,-12 14,0" stroke="{K}" stroke-width="3" fill="none"/>')
A(f'<rect x="{OX0-2}" y="{FL-5}" width="{OX1-OX0+4}" height="5" fill="{mix(K,WH,.3)}" stroke="{K}" stroke-width=".8"/>')
# mantel shelf, corbels
A(f'<rect x="{X0-12}" y="{TOP-12}" width="{X1-X0+24}" height="12" fill="{WOOD}" stroke="{K}" stroke-width="1.4"/><rect x="{X0-6}" y="{TOP}" width="{X1-X0+12}" height="5" fill="{DWOOD}" stroke="{K}" stroke-width="1"/>')
A("".join(f'<path d="M{X0-8+i*9.3:.1f},{TOP-6} h5" stroke="{DWOOD}" stroke-width="1"/>' for i in range(32)))
# evergreen swag along the mantel edge
for seg in range(4):
    x0 = X0 - 8 + seg * 73; 
    for i in range(19):
        t = i / 18; gx = x0 + t * 73; gy = TOP + 6 + 20 * math.sin(math.pi * t)
        for a in (-.9, -.2, .5, 1.2, 2.2, 3.4):
            A(f'<path d="M{gx:.1f},{gy:.1f} l{6.5*math.cos(a+i):.1f},{6.5*math.sin(a+i):.1f}" stroke="{G}" stroke-width="1.5" stroke-linecap="round"/>')
    for i in (3, 9, 15):
        t = i / 18; A(f'<circle cx="{x0+t*73:.1f}" cy="{TOP+7+20*math.sin(math.pi*t):.1f}" r="2.6" fill="{R}" stroke="{K}" stroke-width=".6"/>')
for seg in range(5):
    bx = X0 - 8 + seg * 73
    A(f'<path d="M{bx},{TOP+5} l-6,12 l6,-3 l6,3 z" fill="{R}" stroke="{K}" stroke-width=".7"/><circle cx="{bx}" cy="{TOP+5}" r="3.4" fill="{R}" stroke="{K}" stroke-width=".7"/>')
# things on the mantel
MY = TOP - 12
def candlestick(x):
    A(f'<path d="M{x-8},{MY} h16 l-3,-5 h-10 z" fill="{Y}" stroke="{K}" stroke-width="1"/><path d="M{x},{MY-5} v-12" stroke="{Y}" stroke-width="4"/><path d="M{x-2},{MY-5} v-12 M{x+2},{MY-5} v-12" stroke="{K}" stroke-width=".7"/><ellipse cx="{x}" cy="{MY-17}" rx="6" ry="2.2" fill="{Y}" stroke="{K}" stroke-width=".9"/>')
    A(f'<rect x="{x-3}" y="{MY-44}" width="6" height="27" fill="{WH}" stroke="{K}" stroke-width=".9"/><path d="M{x+3},{MY-40} q2,4 0,8" stroke="{K}" stroke-width=".6" fill="none"/>')
    A(f'<circle cx="{x}" cy="{MY-54}" r="15" fill="url(#fg)"/><path d="M{x},{MY-45} q-6,-8 0,-18 q6,10 0,18 z" fill="{Y}" stroke="{OR}" stroke-width="1"/><path d="M{x},{MY-46} q-2,-4 0,-8 q2,4 0,8 z" fill="{WH}"/>')
candlestick(X0 + 8); candlestick(X1 - 8)
# clock
cx = 200
A(f'<path d="M{cx-22},{MY} v-30 q22,-26 44,0 v30 z" fill="{B}" stroke="{K}" stroke-width="1.3"/><rect x="{cx-26}" y="{MY-5}" width="52" height="5" fill="{Y}" stroke="{K}" stroke-width="1"/>')
A(f'<circle cx="{cx}" cy="{MY-27}" r="14" fill="{WH}" stroke="{Y}" stroke-width="2.5"/><circle cx="{cx}" cy="{MY-27}" r="15.5" fill="none" stroke="{K}" stroke-width=".8"/>')
for k in range(12):
    a = k * math.pi / 6
    A(f'<path d="M{cx+10*math.cos(a):.1f},{MY-27+10*math.sin(a):.1f} L{cx+12.3*math.cos(a):.1f},{MY-27+12.3*math.sin(a):.1f}" stroke="{K}" stroke-width="{1.2 if k%3==0 else .6}"/>')
A(f'<path d="M{cx},{MY-27} L{cx},{MY-37} M{cx},{MY-27} L{cx-6.5},{MY-27}" stroke="{K}" stroke-width="1.5" stroke-linecap="round"/><circle cx="{cx}" cy="{MY-27}" r="1.4" fill="{R}"/>')   # a quarter to nine... or six, sideways
A(f'<path d="M{cx-12},{MY-9} q12,5 24,0" stroke="{Y}" stroke-width="1.2" fill="none"/>')
# three oranges on a dish — the three golden balls
dx0 = 128
A(f'<path d="M{dx0-27},{MY-5} h54 l-8,5 h-38 z" fill="{WH}" stroke="{K}" stroke-width="1"/><path d="M{dx0-22},{MY-3.5} h44" stroke="{B}" stroke-width="1" stroke-dasharray="2 2"/>')
for (ox, oy) in ((dx0 - 14, MY - 15), (dx0 + 14, MY - 15), (dx0, MY - 31)):
    A(f'<circle cx="{ox}" cy="{oy}" r="11" fill="{Y}" stroke="{K}" stroke-width="1.2"/><path d="M{ox-6},{oy+5} q7,5 12,-4" stroke="{OR}" stroke-width="3" fill="none"/><circle cx="{ox-4}" cy="{oy-4}" r="2" fill="{WH}"/><circle cx="{ox+2}" cy="{oy-9}" r="1" fill="{G}"/>')
A(f'<path d="M{dx0+1},{MY-42} q5,-8 12,-5 q-3,6 -12,5 z" fill="{G}" stroke="{K}" stroke-width=".6"/>')
# a letter for the Sint, and a little ship
lx = 262
A(f'<g transform="rotate(-9 {lx} {MY-14})"><rect x="{lx-17}" y="{MY-28}" width="34" height="24" fill="{WH}" stroke="{K}" stroke-width="1"/><path d="M{lx-17},{MY-28} l17,13 l17,-13" stroke="{K}" stroke-width=".9" fill="none"/><circle cx="{lx}" cy="{MY-14}" r="3.4" fill="{R}"/></g>')
A(f'<path d="M{X1-46},{MY-6} q10,6 26,0 l-2,6 h-22 z" fill="{DWOOD}" stroke="{K}" stroke-width=".8"/><path d="M{X1-33},{MY-6} v-26 M{X1-32},{MY-30} q10,10 0,22 z M{X1-34},{MY-26} q-8,8 0,18 z" fill="{WH}" stroke="{K}" stroke-width=".9"/>')
# ---- hearth rug
RY0, RY1 = FL + 38, FL + 118
def rq(xb0, xb1, y0, y1, fill, extra=""):
    A(f'<polygon points="{fx(xb0,y0):.1f},{y0} {fx(xb1,y0):.1f},{y0} {fx(xb1,y1):.1f},{y1} {fx(xb0,y1):.1f},{y1}" fill="{fill}" {extra}/>')
rq(-50, 450, RY0, RY1, G, f'stroke="{K}" stroke-width="1.2"')
rq(-36, 436, RY0 + 6, RY1 - 9, Y); rq(-28, 428, RY0 + 9, RY1 - 13, mix(G, K, .35))
for i in range(27):   # two rows of small lozenges, leaving the field plain for the shoes
    for ym, hh, w in ((RY0 + 17, 5, 7), (RY1 - 20, 6, 8)):
        xb = -22 + i * 17.1
        A(f'<polygon points="{fx(xb,ym-hh):.1f},{ym-hh} {fx(xb+w,ym):.1f},{ym} {fx(xb,ym+hh):.1f},{ym+hh} {fx(xb-w,ym):.1f},{ym}" fill="{[R,Y,WH][i%3]}"/>')
for i in range(48):   # fringe
    xb = -50 + i * 10.6
    A(f'<path d="M{fx(xb,RY1):.1f},{RY1} l{-1+(i%3)},7" stroke="{WH}" stroke-width="1.2"/><path d="M{fx(xb,RY0):.1f},{RY0} l0,-4" stroke="{WH}" stroke-width="1"/>')
# ---- the shoes, each with something for the horse
SYB = FL + 82
def carrot(x, y, rot):
    A(f'<g transform="rotate({rot} {x} {y})"><path d="M{x-4.5},{y-22} q4.5,-4 9,0 l-4.5,26 z" fill="{OR}" stroke="{K}" stroke-width=".9"/><path d="M{x-2},{y-16} h4 M{x-1.5},{y-10} h3" stroke="{R}" stroke-width=".8"/>'
      f'<path d="M{x},{y-23} q-7,-6 -8,-14 M{x},{y-23} q0,-9 1,-17 M{x},{y-23} q6,-6 9,-13" stroke="{G}" stroke-width="2.2" fill="none" stroke-linecap="round"/></g>')
def hay(x, y):
    for i in range(7):
        A(f'<path d="M{x+i*2-6},{y} l{(i-3)*2.2},{-13-(i%3)*3}" stroke="{Y}" stroke-width="1.4" stroke-linecap="round"/>')
def clog(x, c):
    carrot(x - 12, SYB - 16, -14)
    A(f'<path d="M{x-28},{SYB-10} q0,-12 14,-12 q9,0 11,8 q16,2 26,10 q6,6 0,10 h-50 q-3,-8 -1,-16 z" fill="{c}" stroke="{K}" stroke-width="1.4"/><path d="M{x-24},{SYB-13} q9,-6 18,0" stroke="{K}" stroke-width="1" fill="none"/><path d="M{x+2},{SYB-10} q8,2 14,7" stroke="{R}" stroke-width="1.4" fill="none"/>')
def boot(x, c):
    hay(x - 6, SYB - 34)
    A(f'<path d="M{x-14},{SYB+6} v-42 h17 v24 q16,2 24,10 q3,5 0,8 z" fill="{c}" stroke="{WH}" stroke-width="1.1"/><path d="M{x-14},{SYB+2} h43" stroke="{WH}" stroke-width="1"/><path d="M{x-14},{SYB-30} h17" stroke="{R}" stroke-width="3"/>'
      + "".join(f'<path d="M{x+3},{SYB-22+i*5} h-5" stroke="{WH}" stroke-width=".9"/>' for i in range(4)))
def slipper(x, c):
    carrot(x - 4, SYB - 8, 10)
    A(f'<path d="M{x-22},{SYB+6} q-4,-14 8,-14 q8,4 16,4 q14,-2 20,6 q2,3 0,4 z" fill="{c}" stroke="{K}" stroke-width="1.3"/><path d="M{x-14},{SYB-7} q8,6 16,4" stroke="{K}" stroke-width="1" fill="none"/><circle cx="{x+8}" cy="{SYB-2}" r="3.4" fill="{Y}" stroke="{K}" stroke-width=".8"/>')
def small(x, c):
    A(f'<path d="M{x-6},{SYB-26} l2,-9 l5,7 z" fill="{WH}" stroke="{K}" stroke-width=".8"/><path d="M{x-8},{SYB-14} l3,-14 l9,3 l-3,12" fill="{WH}" stroke="{K}" stroke-width=".9"/><path d="M{x-4},{SYB-22} l6,2 M{x-5},{SYB-18} l6,2" stroke="{B}" stroke-width=".8"/>')   # a drawing, rolled
    A(f'<path d="M{x-14},{SYB+6} v-18 h12 v8 q12,0 18,6 q2,3 0,4 z" fill="{c}" stroke="{K}" stroke-width="1.3"/><path d="M{x-14},{SYB+3} h30" stroke="{WH}" stroke-width="1"/><path d="M{x-2},{SYB-6} l4,-3 M{x+1},{SYB-4} l4,-3" stroke="{WH}" stroke-width="1"/>')
clog(98, Y); boot(158, K); slipper(214, R); small(262, B); clog(316, WOOD)
# a bowl of water for the horse
A(f'<path d="M{20},{FL+24} q22,-8 44,0 q-2,16 -22,16 q-20,0 -22,-16 z" fill="{WH}" stroke="{K}" stroke-width="1.2"/><ellipse cx="42" cy="{FL+24}" rx="22" ry="5" fill="{B}" stroke="{K}" stroke-width="1"/><path d="M30,{FL+24} q6,-2 12,0" stroke="{WH}" stroke-width="1" fill="none"/><path d="M24,{FL+32} q18,6 36,0" stroke="{B}" stroke-width="1.2" fill="none"/>')
# the cat, asleep on the warm side
cx0, cy0 = 352, FL + 30
A(f'<path d="M{cx0-30},{cy0+6} q-4,-24 24,-24 q30,0 30,18 q0,10 -12,10 h-34 q-8,0 -8,-4 z" fill="{OR}" stroke="{K}" stroke-width="1.3"/>')
A(f'<path d="M{cx0-32},{cy0-2} l-3,-13 l9,5 q7,-3 13,0 l8,-6 l-1,13 q3,10 -8,13 q-16,3 -19,-6 z" fill="{OR}" stroke="{K}" stroke-width="1.3"/>')
A(f'<path d="M{cx0-27},{cy0-1} q3,2 5,0 M{cx0-17},{cy0-1} q3,2 5,0 M{cx0-21},{cy0+3} l-1.5,2 h3 z" stroke="{K}" stroke-width="1" fill="{PINK}"/>')
A(f'<path d="M{cx0-8},{cy0-14} q3,6 0,14 M{cx0+2},{cy0-17} q4,7 0,18 M{cx0+12},{cy0-15} q4,6 1,16" stroke="{R}" stroke-width="2" fill="none"/>')
A(f'<path d="M{cx0+22},{cy0+8} q18,2 14,-10 q-3,-6 -8,-2" stroke="{OR}" stroke-width="5.5" fill="none" stroke-linecap="round"/><path d="M{cx0+22},{cy0+8} q18,2 14,-10 q-3,-6 -8,-2" stroke="{R}" stroke-width="1.6" fill="none" stroke-dasharray="2 5"/>')
finish("".join(o), defs)
