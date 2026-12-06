"""Morning — The steamer comes in under the morning star. This morning's real sky:
a thin waning crescent with Venus beside it before sunrise. Illustrated poster,
SVG from Python, gradients screened into two-ink weaves."""
import random, math
from common import *
random.seed(1206)
o = []; A = o.append
HZ = 322
OR = mix(Y, R, .5); PINK = mix(WH, R, .4); NAVY = mix(K, B, .6)
defs = f'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="{mix(K,B,.45)}"/><stop offset=".3" stop-color="{B}"/><stop offset=".56" stop-color="{mix(B,WH,.7)}"/><stop offset=".68" stop-color="{WH}"/>
<stop offset=".8" stop-color="{mix(WH,Y,.7)}"/><stop offset=".9" stop-color="{Y}"/><stop offset="1" stop-color="{OR}"/></linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(Y,R,.3)}"/><stop offset=".05" stop-color="{Y}"/><stop offset=".12" stop-color="{WH}"/>
<stop offset=".45" stop-color="{B}"/><stop offset="1" stop-color="{mix(K,B,.55)}"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{WH}" stop-opacity=".9"/><stop offset="1" stop-color="{WH}" stop-opacity="0"/></radialGradient>'''
A(f'<rect width="400" height="{HZ}" fill="url(#sky)"/>')
for _ in range(70):
    x, y = random.uniform(0, 400), random.uniform(0, 150)
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{random.choice([.5,.6,.9])}" fill="{WH}" opacity="{1-y/190:.2f}"/>')
# crescent and Venus
A(f'<circle cx="92" cy="96" r="30" fill="url(#halo)" opacity=".45"/>')
A(f'<circle cx="92" cy="96" r="17" fill="{mix(B,K,.25)}"/>')                         # earthshine disc
A(f'<path d="M80,108 a17,17 0 0,0 24,0 a20,14 0 0,1 -24,0 z" fill="{WH}" transform="rotate(28 92 96)"/>')
A(f'<path d="M77.6,105 a17,17 0 0,0 28.8,0 a17,12.5 0 0,1 -28.8,0 z" fill="{WH}" transform="rotate(28 92 96)"/>')
vx, vy = 146, 64
A(f'<circle cx="{vx}" cy="{vy}" r="20" fill="url(#halo)"/>')
A(f'<path d="M{vx},{vy-15} L{vx+2},{vy-2} L{vx+15},{vy} L{vx+2},{vy+2} L{vx},{vy+15} L{vx-2},{vy+2} L{vx-15},{vy} L{vx-2},{vy-2} z" fill="{WH}"/>')
A(f'<path d="M{vx-7},{vy-7} L{vx+7},{vy+7} M{vx+7},{vy-7} L{vx-7},{vy+7}" stroke="{WH}" stroke-width="1"/><circle cx="{vx}" cy="{vy}" r="3.2" fill="{Y}"/>')
# dawn clouds: long bars with scalloped bellies
def cloud(x, y, w, h, top, belly):
    n = max(3, int(w / 16)); d = f"M{x},{y} "
    d += f"q{w/2},{-h} {w},0 "
    for i in range(n): d += f"q{-w/n/2:.1f},{h*.7:.1f} {-w/n:.1f},0 "
    A(f'<path d="{d}z" fill="{belly}"/>')
    A(f'<path d="M{x+3},{y-1.5} q{w/2-3},{-h+2} {w-6},0 q{-w/2+3},{-h*.35} {-w+6},0 z" fill="{top}"/>')
cloud(210, 232, 170, 9, PINK, OR); cloud(-20, 258, 150, 8, PINK, OR); cloud(120, 286, 240, 8, Y, R)
cloud(250, 190, 120, 7, WH, PINK); cloud(20, 204, 90, 6, WH, PINK); cloud(-10, 302, 130, 6, Y, R); cloud(300, 300, 130, 6, Y, R)
# ---- far town on the horizon
T = NAVY
sk = [(0, HZ)]
x = 0
tower_at = 232
while x < 400:
    w = random.choice([9, 11, 13, 16]); h = random.uniform(10, 22); k = random.choice("sgfb")
    if k == "s": sk += [(x, HZ - h), (x + w / 2, HZ - h - 7), (x + w, HZ - h)]
    elif k == "g":
        sk += [(x, HZ - h), (x + w * .25, HZ - h), (x + w * .25, HZ - h - 4), (x + w * .75, HZ - h - 4), (x + w * .75, HZ - h), (x + w, HZ - h)]
    elif k == "b": sk += [(x, HZ - h * .6), (x + w, HZ - h * .6)]
    else: sk += [(x, HZ - h), (x + w, HZ - h)]
    x += w
sk += [(400, HZ)]
A(f'<polygon points="{pts(sk)}" fill="{T}"/>')
# church with spire, a dome, two windmills, cranes
A(f'<path d="M{tower_at},{HZ} v-44 h4 v-8 l5,-22 l5,22 v8 h4 v44 z" fill="{T}"/><rect x="{tower_at+18}" y="{HZ-26}" width="34" height="26" fill="{T}"/><path d="M{tower_at+18},{HZ-26} l17,-12 l17,12 z" fill="{T}"/>')
A(f'<circle cx="{tower_at+9}" cy="{HZ-40}" r="2.6" fill="{Y}"/><path d="M{tower_at+9},{HZ-74} v-8 M{tower_at+6},{HZ-79} h6" stroke="{T}" stroke-width="1.2"/>')
A(f'<path d="M318,{HZ} v-24 a13,13 0 0,1 26,0 v24 z" fill="{T}"/><path d="M331,{HZ-37} v-9" stroke="{T}" stroke-width="2"/>')
for (mx, s) in ((44, 1.0), (146, .8)):
    A(f'<path d="M{mx-7*s},{HZ} l3*{s},-30 h{8*s} l3,30 z" fill="{T}"/>'.replace("3*%s" % s, f"{3*s}"))
    for a in (0.5, 0.5 + math.pi / 2, 0.5 + math.pi, 0.5 + 3 * math.pi / 2):
        A(f'<path d="M{mx},{HZ-31*s} l{24*s*math.cos(a):.1f},{24*s*math.sin(a):.1f}" stroke="{T}" stroke-width="{3*s}"/><path d="M{mx},{HZ-31*s} l{24*s*math.cos(a):.1f},{24*s*math.sin(a):.1f}" stroke="{mix(Y,R,.2)}" stroke-width=".7" stroke-dasharray="2 2"/>')
A(f'<path d="M92,{HZ} v-40 l22,10 M92,{HZ-40} l-8,8 M386,{HZ} v-34 l-20,8" stroke="{T}" stroke-width="2" fill="none"/>')
for _ in range(38):   # lamps still lit along the far quay
    A(f'<rect x="{random.uniform(0,398):.0f}" y="{HZ-random.uniform(2,14):.0f}" width="1.6" height="1.6" fill="{Y}"/>')
# ---- sea
A(f'<rect y="{HZ}" width="400" height="{600-HZ}" fill="url(#sea)"/>')
y = HZ + 3; row = 0
while y < 610:   # rows of scalloped wavelets, growing as they come near
    t = (y - HZ) / (600 - HZ); r = 3 + 15 * t
    off = (row % 2) * r
    col = [Y, WH, WH][min(2, int(t * 9))] if t < .34 else (WH if row % 3 else mix(WH, B, .4))
    d = f"M{-off - r:.1f},{y:.1f} " + "".join(f"q{r:.1f},{-r*.9:.1f} {2*r:.1f},0 " for _ in range(int(430 / (2 * r)) + 2))
    A(f'<path d="{d}" stroke="{col}" stroke-width="{.7 + t*1.1:.2f}" fill="none"/>')
    if t > .3:
        d2 = f"M{-off - r:.1f},{y - r*.42:.1f} " + "".join(f"m{r*.55:.1f},0 q{r*.45:.1f},{-r*.35:.1f} {r*.9:.1f},0 m{r*.55:.1f},0 " for _ in range(int(430 / (2 * r)) + 2))
        A(f'<path d="{d2}" stroke="{mix(B,WH,.35)}" stroke-width="{.6 + t*.6:.2f}" fill="none"/>')
    y += r * .78; row += 1
for k in range(16):   # the dawn laid on the water
    yy = HZ + 4 + k * 5.5; ln = 70 - k * 3.5
    A(f'<path d="M{96 - ln/2 + math.sin(k*2.1)*8:.1f},{yy:.1f} h{ln:.1f}" stroke="{[Y, OR, WH][k%3]}" stroke-width="{1.6 - k*.05:.2f}" stroke-dasharray="{9+k%4*3} {4+k%3*2}"/>')

# ---- the steamer
SX, SY = 62, 438           # stern x, waterline y
L = 262
smoke = [(SX + 150, SY - 150, 11), (SX + 166, SY - 172, 15), (SX + 190, SY - 190, 19), (SX + 222, SY - 204, 23), (SX + 262, SY - 214, 27), (SX + 304, SY - 226, 30), (SX + 346, SY - 244, 34)]
for (x, y, r) in smoke: A(f'<circle cx="{x}" cy="{y+4}" r="{r}" fill="{PINK}"/>')
for (x, y, r) in smoke: A(f'<circle cx="{x-2}" cy="{y-2}" r="{r*.86:.1f}" fill="{WH}"/>')
for (x, y, r) in smoke:
    A(f'<path d="M{x-r*.5:.1f},{y:.1f} q{r*.3:.1f},{-r*.5:.1f} {r*.7:.1f},{-r*.2:.1f}" stroke="{mix(WH,B,.35)}" stroke-width="1.2" fill="none"/>')
# masts + bunting
m1, m2 = SX + 48, SX + 214
A(f'<path d="M{m1},{SY-38} V{SY-150} M{m2},{SY-44} V{SY-156}" stroke="{K}" stroke-width="2.4"/>')
def bunting(x1, y1, x2, y2, sag, n):
    cs = [R, Y, WH, G, Y, R, WH, B]
    A(f'<path d="M{x1},{y1} Q{(x1+x2)/2},{(y1+y2)/2+sag} {x2},{y2}" stroke="{K}" stroke-width=".8" fill="none"/>')
    for i in range(n):
        t = (i + .5) / n
        bx = (1 - t) ** 2 * x1 + 2 * t * (1 - t) * (x1 + x2) / 2 + t * t * x2
        by = (1 - t) ** 2 * y1 + 2 * t * (1 - t) * ((y1 + y2) / 2 + sag) + t * t * y2
        A(f'<path d="M{bx-3.2:.1f},{by:.1f} h6.4 l-3.2,8.5 z" fill="{cs[i%8]}" stroke="{K}" stroke-width=".5"/>')
bunting(SX - 2, SY - 44, m1, SY - 148, 10, 8); bunting(m1, SY - 148, m2, SY - 154, 26, 14); bunting(m2, SY - 154, SX + L + 8, SY - 50, 10, 9)
A(f'<path d="M{m1},{SY-150} v-12 h17 l-4,4.5 l4,4.5 h-17" fill="{R}" stroke="{K}" stroke-width=".6"/><path d="M{m2},{SY-156} v-12 h17 l-4,4.5 l4,4.5 h-17" fill="{Y}" stroke="{K}" stroke-width=".6"/>')
# funnel
fx = SX + 128
A(f'<path d="M{fx},{SY-70} l4,-72 h28 l4,72 z" fill="{R}" stroke="{K}" stroke-width="1.4"/><path d="M{fx+2.5},{SY-120} h33 l.6,12 h-34.2 z" fill="{Y}" stroke="{K}" stroke-width=".8"/><rect x="{fx+2}" y="{SY-146}" width="32" height="6" fill="{K}"/>')
A(f'<path d="M{fx+9},{SY-140} v68 M{fx+27},{SY-140} v68" stroke="{mix(R,K,.4)}" stroke-width="1"/>')
A(f'<path d="M{fx-14},{SY-58} v-30 q0,-6 8,-6 M{fx+52},{SY-58} v-26 q0,-6 8,-6" stroke="{K}" stroke-width="3" fill="none"/><ellipse cx="{fx-5}" cy="{SY-94}" rx="4" ry="5" fill="{Y}" stroke="{K}"/><ellipse cx="{fx+61}" cy="{SY-90}" rx="4" ry="5" fill="{Y}" stroke="{K}"/>')
# superstructure: two decks
A(f'<rect x="{SX+70}" y="{SY-74}" width="118" height="20" fill="{WH}" stroke="{K}" stroke-width="1.2"/><rect x="{SX+66}" y="{SY-78}" width="126" height="5" fill="{mix(Y,R,.3)}" stroke="{K}" stroke-width=".8"/>')
A(f'<rect x="{SX+40}" y="{SY-54}" width="184" height="24" fill="{WH}" stroke="{K}" stroke-width="1.2"/>')
for i in range(8):
    A(f'<rect x="{SX+77+i*14}" y="{SY-69}" width="8" height="10" rx="1" fill="{Y if i%3 else B}" stroke="{K}" stroke-width=".8"/>')
for i in range(11):
    A(f'<circle cx="{SX+52+i*16}" cy="{SY-42}" r="4.2" fill="{Y if (i*7)%4 else B}" stroke="{K}" stroke-width="1"/>')
A(f'<path d="M{SX+40},{SY-34} h184" stroke="{R}" stroke-width="1.6"/>')
# lifeboat on davits
A(f'<path d="M{SX+196},{SY-80} q14,9 30,0 z" fill="{OR}" stroke="{K}" stroke-width="1"/><path d="M{SX+198},{SY-80} v-8 q0,-3 4,-3 M{SX+224},{SY-80} v-8 q0,-3 -4,-3" stroke="{K}" stroke-width="1.2" fill="none"/>')
# hull
A(f'<path d="M{SX-6},{SY-36} h{L+8} q14,0 22,-10 q-4,34 -26,50 h-{L-10} q-14,-10 -18,-40 z" fill="{K}"/>')
A(f'<path d="M{SX-2},{SY-8} h{L+6} l-10,12 h-{L-10} z" fill="{R}"/><path d="M{SX-5},{SY-26} h{L+22}" stroke="{WH}" stroke-width="1.6"/>')
for i in range(15): A(f'<circle cx="{SX+14+i*17}" cy="{SY-17}" r="2.2" fill="{Y}"/>')
A(f'<text x="{SX+L-58}" y="{SY-29.5}" font-family="DejaVu Sans" font-weight="bold" font-size="0" fill="{WH}"> </text>')
# railings
A(f'<path d="M{SX-4},{SY-46} h44 M{SX+224},{SY-46} h{L-200}" stroke="{WH}" stroke-width="1.2"/>' + "".join(f'<path d="M{SX-2+i*6},{SY-46} v10" stroke="{WH}" stroke-width=".8"/>' for i in range(8)) + "".join(f'<path d="M{SX+228+i*6},{SY-46} v10" stroke="{WH}" stroke-width=".8"/>' for i in range(11)))
# on the foredeck: the white horse and the bishop, larger than life so they read
hx, hy = SX + 252, SY - 37
A(f'<path d="M{hx-17},{hy-24} q17,-6 31,0 q3,7 0,12 q-15,4 -31,0 q-3,-6 0,-12 z" fill="{WH}" stroke="{K}" stroke-width=".9"/>')
A(f'<path d="M{hx+9},{hy-24} q4,-11 11,-17 l7,4 q-4,7 -6,19 z" fill="{WH}" stroke="{K}" stroke-width=".9"/><path d="M{hx+20},{hy-42} l1.5,-5 l3.5,4 q7,3 9,10 q0,3 -4,3 q-4,-4 -10,-4 z" fill="{WH}" stroke="{K}" stroke-width=".9"/>')
A(f'<path d="M{hx-13},{hy-13} l-2,13 M{hx-8},{hy-13} l1,13 M{hx+7},{hy-13} l-1,13 M{hx+12},{hy-14} l3,14" stroke="{WH}" stroke-width="3" stroke-linecap="round"/><path d="M{hx-17},{hy-22} q-8,3 -7,15" stroke="{WH}" stroke-width="2.6" fill="none"/>')
A(f'<path d="M{hx-9},{hy-25} h13 l1,9 q-7,3 -15,0 z" fill="{R}" stroke="{Y}" stroke-width="1"/><circle cx="{hx+27.5}" cy="{hy-37.5}" r=".9" fill="{K}"/>')
bx, by = hx - 34, hy
A(f'<path d="M{bx-9},{by} q-1,-24 6,-30 h6 q7,6 6,30 z" fill="{R}" stroke="{K}" stroke-width=".8"/><path d="M{bx+1.5},{by-28} h3 v28 h-3 z" fill="{Y}"/>')
A(f'<circle cx="{bx+3}" cy="{by-35}" r="5" fill="{PINK}" stroke="{K}" stroke-width=".7"/><path d="M{bx-2},{by-34} q5,13 10,0 q-2,6 -5,7 q-3,-1 -5,-7 z" fill="{WH}"/>')
A(f'<path d="M{bx-3},{by-38} q-1,-11 6,-16 q7,5 6,16 z" fill="{R}" stroke="{Y}" stroke-width="1"/><path d="M{bx+3},{by-51} v11 M{bx},{by-46} h6" stroke="{Y}" stroke-width="1.1"/>')
A(f'<path d="M{bx+15},{by} V{by-52} q0,-6 -5,-5" stroke="{Y}" stroke-width="1.8" fill="none" stroke-linecap="round"/><path d="M{bx-6},{by-22} l-9,-10" stroke="{R}" stroke-width="3.4" stroke-linecap="round"/><circle cx="{bx-16}" cy="{by-33}" r="2.2" fill="{WH}"/>')
# sacks and helpers on the afterdeck (heads doubled into a small crowd)
for i, c in enumerate((G, Y, B, R, G)):
    px = SX + 6 + i * 8
    A(f'<path d="M{px-3.5},{SY-37} v-10 q3.5,-4 7,0 v10 z" fill="{c}" stroke="{K}" stroke-width=".6"/><circle cx="{px}" cy="{SY-52}" r="3" fill="{PINK}" stroke="{K}" stroke-width=".6"/><path d="M{px-3},{SY-53} q3,-7 6,0 z" fill="{[R,B,R,Y,R][i]}"/>')
for i in range(4):
    A(f'<path d="M{SX+234+i*0},{SY-37}" />')
for (qx, c) in ((SX + 196, mix(Y, R, .35)), (SX + 208, mix(Y, R, .2)), (SX + 202, OR)):
    A(f'<path d="M{qx-6},{SY-55} q-3,-12 4,-15 l-1,-3 h6 l-1,3 q7,3 4,15 z" fill="{c}" stroke="{K}" stroke-width=".7"/>')
# bow wave and wake
A(f'<path d="M{SX+L+8},{SY+2} q-10,-14 -24,-6 q10,-2 12,8 q-16,-8 -30,4 h46 z" fill="{WH}"/>')
for i in range(7):
    A(f'<path d="M{SX+L-20-i*40},{SY+5+i%2*2} q10,-5 20,0 t20,0" stroke="{WH}" stroke-width="{1.8-i*.12:.2f}" fill="none"/>')
for i in range(6):
    A(f'<path d="M{SX-12-i*13},{SY+2+i*3} q6,-5 12,0" stroke="{WH}" stroke-width="1.5" fill="none"/>')
for k in range(7):   # reflection of the hull, broken
    A(f'<path d="M{SX+12+k*5},{SY+12+k*5.5} h{L-30-k*14}" stroke="{[K, R, K, NAVY][k%4]}" stroke-width="{2.2-k*.15:.2f}" stroke-dasharray="{14-k} {5+k}" opacity=".9"/>')
# gulls
for (gx, gy, s) in ((300, 120, 1.2), (330, 150, .9), (48, 168, 1.0), (360, 96, .7), (208, 60, .8), (20, 120, .6)):
    A(f'<path d="M{gx-11*s},{gy-3*s} q{6*s},{-6*s} {11*s},{3*s} q{5*s},{-9*s} {11*s},{-3*s}" stroke="{WH}" stroke-width="{2*s:.1f}" fill="none" stroke-linecap="round"/><circle cx="{gx}" cy="{gy+.5}" r="{1.3*s:.1f}" fill="{WH}"/>')
# ---- the quay in the foreground
QY = 548
A(f'<path d="M0,{QY} h400 v60 h-400 z" fill="{K}"/>')
for r in range(5):   # cobbles
    yy = QY + 8 + r * 10
    for c in range(-1, 30):
        cx = c * 15 + (r % 2) * 7.5
        A(f'<rect x="{cx}" y="{yy}" width="13" height="8" rx="2.5" fill="{[NAVY, mix(K,B,.35), mix(K,B,.8)][(c*3+r*5)%3]}"/>')
A(f'<rect x="0" y="{QY}" width="400" height="5" fill="{mix(WH,B,.4)}"/><path d="M0,{QY+5} h400" stroke="{K}" stroke-width="1"/>')
for bxp in (36, 196, 372):   # bollards with rope
    A(f'<path d="M{bxp-7},{QY} v-12 q-3,-2 -3,-6 q10,-7 20,0 q0,4 -3,6 v12 z" fill="{K}" stroke="{WH}" stroke-width=".9"/><path d="M{bxp-7},{QY-6} h14" stroke="{Y}" stroke-width="1.8"/>')
A(f'<path d="M36,{QY-6} Q110,{QY+30} 196,{QY-6}" stroke="{Y}" stroke-width="1.5" fill="none" stroke-dasharray="3 1.2"/>')
# crate with three oranges on top — the golden balls
cx0, cy0 = 256, QY - 26
A(f'<rect x="{cx0}" y="{cy0}" width="58" height="30" fill="{mix(Y,R,.25)}" stroke="{K}" stroke-width="1.3"/>')
for i in range(1, 5): A(f'<path d="M{cx0+i*11.6:.1f},{cy0} v30" stroke="{K}" stroke-width=".7"/>')
A(f'<path d="M{cx0},{cy0+10} h58 M{cx0},{cy0+20} h58" stroke="{mix(R,K,.3)}" stroke-width="1"/>')
for (ox, oy) in ((cx0 + 13, cy0 - 9), (cx0 + 31, cy0 - 9), (cx0 + 49, cy0 - 9)):
    A(f'<circle cx="{ox}" cy="{oy}" r="9.5" fill="{Y}" stroke="{K}" stroke-width="1.2"/><path d="M{ox-5},{oy+4} q6,4 10,-3" stroke="{OR}" stroke-width="2.4" fill="none"/><circle cx="{ox-3}" cy="{oy-3.5}" r="1.8" fill="{WH}"/><path d="M{ox},{oy-9.5} q3,-5 7,-3 q-2,4 -7,3" fill="{G}" stroke="{K}" stroke-width=".5"/>')
# children waving, three of them, bold silhouettes with one colour each
for i, (kx, c, hat) in enumerate(((92, R, Y), (116, Y, R), (142, G, WH))):
    ky = QY + 2; s = [1.0, .86, 1.1][i]
    A(f'<g transform="translate({kx},{ky}) scale({s})"><path d="M-8,0 l2,-26 h12 l2,26 h-6 l-2,-12 l-2,12 z" fill="{c}" stroke="{K}" stroke-width="1"/>'
      f'<path d="M5,-22 l11,-15" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/><path d="M-5,-22 l-7,10" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/>'
      f'<circle cx="0" cy="-32" r="6.5" fill="{PINK}" stroke="{K}" stroke-width="1"/><path d="M-7,-33 q7,-13 14,0 z" fill="{hat}" stroke="{K}" stroke-width=".8"/><circle cx="0" cy="-42" r="2" fill="{hat}"/>'
      f'<path d="M16,-37 v-16" stroke="{K}" stroke-width="1"/><path d="M16,-53 h11 l-3,3.5 l3,3.5 h-11 z" fill="{[Y,R,Y][i]}" stroke="{K}" stroke-width=".6"/></g>')
# quay lamp, still lit
A(f'<circle cx="346" cy="{QY-70}" r="26" fill="url(#halo)"/><path d="M346,{QY} v-62" stroke="{K}" stroke-width="2.6"/><path d="M340,{QY-62} l-2,-14 h16 l-2,14 z" fill="{Y}" stroke="{K}" stroke-width="1.2"/><path d="M335,{QY-76} l11,-8 l11,8 z" fill="{K}"/>')
A(f'<path d="M352,{QY-18} q8,-10 16,-2 l6,-2 l-5,5 q-3,8 -12,5 z" fill="{WH}" stroke="{K}" stroke-width=".8"/>')   # a gull on the bollard... nearly
finish("".join(o), defs)
