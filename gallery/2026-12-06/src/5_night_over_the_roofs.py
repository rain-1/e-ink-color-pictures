"""Night — Over the roofs. A canal street on Sinterklaasavond, snow falling,
the bishop and his white horse crossing the ridge. SVG emitted from Python, two-ink screened."""
import random, math
from common import *
random.seed(612)
o = []
A = o.append
BASE = 438
NAVY = mix(K, B, .55); DEEP = mix(K, B, .3)
# sky
defs = f'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{K}"/>
<stop offset=".55" stop-color="{mix(K,B,.35)}"/><stop offset="1" stop-color="{mix(K,B,.85)}"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{Y}" stop-opacity=".95"/><stop offset=".35" stop-color="{Y}" stop-opacity=".45"/><stop offset="1" stop-color="{Y}" stop-opacity="0"/></radialGradient>
<linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mix(K,B,.6)}"/><stop offset="1" stop-color="{K}"/></linearGradient>'''
A(f'<rect width="400" height="{BASE}" fill="url(#sky)"/>')
for _ in range(150):
    x, y = random.uniform(0, 400), random.uniform(0, 300)
    r = random.choice([.5, .5, .6, .8, 1.1])
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{random.choice([WH,WH,WH,Y])}"/>')
for (x, y, s) in [(52, 60, 5), (330, 38, 4), (250, 120, 3.5), (120, 150, 3)]:   # a few cross-stars
    A(f'<path d="M{x-s},{y} L{x+s},{y} M{x},{y-s} L{x},{y+s}" stroke="{WH}" stroke-width=".9"/><circle cx="{x}" cy="{y}" r="1.3" fill="{WH}"/>')

# ---- houses
lit_windows = []
def window(x, y, w, h, lit=None, arch=False):
    lit = random.random() < .5 if lit is None else lit
    fill = Y if lit else mix(K, B, .5)
    A(f'<rect x="{x-1.2}" y="{y-1.2}" width="{w+2.4}" height="{h+2.4}" fill="{WH}"/>')
    A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')
    if lit and random.random() < .5:   # curtain or figure
        c = random.choice([R, mix(Y, R, .5), WH])
        A(f'<path d="M{x},{y} h{w*.38} q-{w*.1},{h*.5} -{w*.38},{h*.75} z M{x+w},{y} h-{w*.38} q{w*.1},{h*.5} {w*.38},{h*.75} z" fill="{c}"/>')
    mc = K if lit else WH
    A(f'<path d="M{x+w/2},{y} v{h} M{x},{y+h*.4} h{w} M{x},{y+h*.72} h{w}" stroke="{mc}" stroke-width=".7"/>')
    A(f'<rect x="{x-2.5}" y="{y+h+1}" width="{w+5}" height="2" fill="{WH}"/>')  # snowy sill
    if arch:
        A(f'<path d="M{x-1.2},{y-1.2} q{w/2+1.2},-7 {w+2.4},0" fill="{R}" stroke="{WH}" stroke-width=".6"/>')
    if lit: lit_windows.append((x + w / 2, y + h / 2))

def bricks(x, y, w, h, col):
    for yy in range(int(y) + 3, int(y + h), 4):
        A(f'<line x1="{x}" y1="{yy}" x2="{x+w}" y2="{yy}" stroke="{col}" stroke-width=".5" stroke-dasharray="{random.choice([5,6,7])} 1.2" stroke-dashoffset="{random.randint(0,6)}"/>')

def gable(kind, x, w, top, col, trim):
    cx = x + w / 2
    if kind == "step":
        n = 5; sw = w / (2 * n); sh = 9
        p = [(x, top)]
        for i in range(n):
            p += [(x + i * sw, top - (i + 1) * sh), (x + (i + 1) * sw, top - (i + 1) * sh)]
        for i in range(n - 1, -1, -1):
            p += [(x + w - (i + 1) * sw, top - (i + 1) * sh), (x + w - i * sw, top - (i + 1) * sh)]
        p += [(x + w, top)]
        A(f'<polygon points="{pts(p)}" fill="{col}"/>')
        for i in range(n):   # snow on every step
            A(f'<rect x="{x+i*sw-1}" y="{top-(i+1)*sh-2.2}" width="{sw+2 if i<n-1 else 2*sw+2}" height="2.6" rx="1.2" fill="{WH}"/>')
            if i < n - 1: A(f'<rect x="{x+w-(i+1)*sw-1}" y="{top-(i+1)*sh-2.2}" width="{sw+2}" height="2.6" rx="1.2" fill="{WH}"/>')
        peak = top - n * sh
    elif kind == "bell":
        hh = 46
        d = f'M{x},{top} C{x},{top-hh*.5} {cx-w*.22},{top-hh*.35} {cx-w*.2},{top-hh*.8} L{cx-w*.2},{top-hh} L{cx+w*.2},{top-hh} L{cx+w*.2},{top-hh*.8} C{cx+w*.22},{top-hh*.35} {x+w},{top-hh*.5} {x+w},{top} Z'
        A(f'<path d="{d}" fill="{col}" stroke="{WH}" stroke-width="2.2"/>')
        A(f'<path d="M{cx-w*.2-2},{top-hh} q{w*.2+2},-12 {w*.4+4},0 z" fill="{WH}"/>')
        peak = top - hh
    elif kind == "neck":
        hh = 44; nw = w * .42
        A(f'<rect x="{cx-nw/2}" y="{top-hh}" width="{nw}" height="{hh}" fill="{col}"/>')
        for s in (-1, 1):
            A(f'<path d="M{cx+s*nw/2},{top} L{cx+s*w/2},{top} Q{cx+s*w*.48},{top-18} {cx+s*nw/2},{top-26} Z" fill="{WH}"/>')
            A(f'<circle cx="{cx+s*(nw/2+7)}" cy="{top-9}" r="3" fill="{col}"/>')
        A(f'<path d="M{cx-nw/2-2},{top-hh} L{cx},{top-hh-10} L{cx+nw/2+2},{top-hh} Z" fill="{WH}"/>')
        A(f'<path d="M{cx-nw/2+2},{top-hh+1} L{cx},{top-hh-6} L{cx+nw/2-2},{top-hh+1} Z" fill="{trim}"/>')
        peak = top - hh
    else:  # spout
        hh = 40
        A(f'<polygon points="{x},{top} {cx-6},{top-hh} {cx-6},{top-hh-8} {cx+6},{top-hh-8} {cx+6},{top-hh} {x+w},{top}" fill="{col}"/>')
        A(f'<path d="M{x-1},{top} L{cx-6},{top-hh} M{x+w+1},{top} L{cx+6},{top-hh}" stroke="{WH}" stroke-width="2.6" stroke-linecap="round"/>')
        A(f'<rect x="{cx-7}" y="{top-hh-10.5}" width="14" height="3" rx="1.5" fill="{WH}"/>')
        peak = top - hh - 8
    # attic hatch + hoisting beam
    A(f'<rect x="{cx-4.5}" y="{top-24}" width="9" height="13" fill="{trim}" stroke="{WH}" stroke-width=".8"/>')
    A(f'<line x1="{cx}" y1="{top-24}" x2="{cx}" y2="{top-11}" stroke="{K}" stroke-width=".6"/>')
    A(f'<path d="M{cx},{top-30} v-3 M{cx-1},{top-33} h9 M{cx+7},{top-33} v6 q0,3 -2.5,2" stroke="{WH}" stroke-width="1" fill="none"/>')
    return peak

cols = [(mix(K, R, .3), R), (mix(K, B, .34), B), (mix(K, R, .2), G), (mix(K, G, .25), R), (mix(K, R, .38), Y), (mix(K, B, .2), R)]
specs = [(-12, 62, 196, "bell"), (50, 66, 232, "step"), (116, 118, 118, "long"), (234, 58, 214, "neck"), (292, 64, 184, "spout"), (356, 60, 226, "step")]
ridge = None
for n, (x, w, hgt, kind) in enumerate(specs):
    col, trim = cols[n]
    top = BASE - hgt
    line = mix(col, K, .55) if n % 2 else mix(col, WH, .16)
    if kind == "long":   # a low warehouse seen side-on, with a tiled roof for the horse to cross
        rh = 54
        A(f'<polygon points="{x},{top} {x+10},{top-rh} {x+w-10},{top-rh} {x+w},{top}" fill="{K}"/>')
        for i in range(1, 9):   # pantiles
            yy = top - rh + i * rh / 9
            A(f'<line x1="{x+10-i*10/9}" y1="{yy}" x2="{x+w-10+i*10/9}" y2="{yy}" stroke="{B}" stroke-width="1" stroke-dasharray="3 2" stroke-dashoffset="{i%2*2.5}"/>')
        # snow lying on the roof
        A(f'<path d="M{x+8},{top-rh+1} q{w/4},-7 {w/2-8},-3 t{w/2-8},2 l3,14 q-20,-9 -{w/3},-2 t-{w/2},-3 z" fill="{WH}"/>')
        A(f'<path d="M{x-2},{top} q14,-9 30,-3 t30,-1 t34,0 t26,1 v4 h-{w+2} z" fill="{WH}"/>')
        for cxp in (x + 24, x + w - 24):   # chimneys
            A(f'<rect x="{cxp-6}" y="{top-rh-18}" width="12" height="20" fill="{col}"/><rect x="{cxp-8}" y="{top-rh-21}" width="16" height="4" rx="2" fill="{WH}"/>')
        ridge = (x + w / 2, top - rh)
        # dormers
        for dx in (x + 38, x + 80):
            A(f'<polygon points="{dx-9},{top-10} {dx-9},{top-28} {dx},{top-36} {dx+9},{top-28} {dx+9},{top-10}" fill="{col}"/>')
            A(f'<path d="M{dx-11},{top-27} L{dx},{top-37} L{dx+11},{top-27}" stroke="{WH}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
            window(dx - 4, top - 26, 8, 12, lit=(dx < x + 60))
    A(f'<rect x="{x}" y="{top}" width="{w}" height="{hgt}" fill="{col}"/>')
    bricks(x, top, w, hgt, line)
    if kind != "long":
        gable(kind, x, w, top, col, trim)
    # cornice
    A(f'<rect x="{x}" y="{top-1}" width="{w}" height="2.4" fill="{WH}"/>')
    # windows
    ncol = 3 if w < 100 else 5
    ww = 11; gap = (w - ncol * ww) / (ncol + 1)
    floors = int((hgt - 52) // 34)
    for f in range(floors):
        wy = top + 12 + f * 34
        for c in range(ncol):
            window(x + gap + c * (ww + gap), wy, ww, 21 - f * 1.2, arch=(n in (1, 4)))
    # ground floor: door + tall windows
    gy = BASE - 40
    A(f'<rect x="{x}" y="{gy-5}" width="{w}" height="2" fill="{mix(col,WH,.5)}"/>')
    dcol = [G, R, B, K, G, R][n]
    dpos = random.choice([0, ncol - 1])
    for c in range(ncol):
        gx = x + gap + c * (ww + gap)
        if c == dpos:
            A(f'<rect x="{gx-2}" y="{gy+3}" width="{ww+4}" height="{37}" fill="{WH}"/>')
            A(f'<rect x="{gx-.5}" y="{gy+12}" width="{ww+1}" height="{28}" fill="{dcol}"/>')
            A(f'<rect x="{gx-.5}" y="{gy+4.5}" width="{ww+1}" height="6" fill="{Y}"/><path d="M{gx+ww/2},{gy+4.5} v6 M{gx+2.5},{gy+4.5} v6 M{gx+ww-2.5},{gy+4.5} v6" stroke="{K}" stroke-width=".6"/>')
            A(f'<rect x="{gx+1.5}" y="{gy+15}" width="{ww-3}" height="9" fill="none" stroke="{K}" stroke-width=".6"/><rect x="{gx+1.5}" y="{gy+27}" width="{ww-3}" height="10" fill="none" stroke="{K}" stroke-width=".6"/>')
            A(f'<circle cx="{gx+ww-1.5}" cy="{gy+26}" r="1" fill="{Y}"/>')
            if n in (1, 4):  # wreath
                A(f'<circle cx="{gx+ww/2}" cy="{gy+19.5}" r="3.2" fill="none" stroke="{G}" stroke-width="2"/><circle cx="{gx+ww/2}" cy="{gy+22.6}" r="1.1" fill="{R}"/>')
            A(f'<rect x="{gx-5}" y="{BASE-3}" width="{ww+10}" height="3" fill="{WH}"/><rect x="{gx-3}" y="{BASE-6}" width="{ww+6}" height="3" fill="{mix(WH,B,.3)}"/>')
        else:
            window(gx - 1, gy + 6, ww + 2, 25, lit=random.random() < .6)

# pawnbroker's three golden balls, on the neck-gable house
bx, by = 236, 290
A(f'<circle cx="{bx-13}" cy="{by+13}" r="26" fill="url(#glow)" opacity=".7"/>')
A(f'<path d="M{bx},{by} h-13 M{bx},{by+8} l-9,-8 M{bx-13},{by} v5 M{bx-13},{by+5} l-7,6 M{bx-13},{by+5} l7,6 M{bx-13},{by+5} v14" stroke="{WH}" stroke-width="1.1" fill="none"/>')
for dx, dy in ((-20, 14), (-6, 14), (-13, 23)):
    A(f'<circle cx="{bx+dx}" cy="{by+dy}" r="4.6" fill="{Y}" stroke="{K}" stroke-width=".7"/><circle cx="{bx+dx-1.3}" cy="{by+dy-1.5}" r="1.2" fill="{WH}"/>')

# ---- the bishop and his horse on the ridge
hx, hy = ridge[0] - 2, ridge[1] - 3
def horse(x, y):
    g = []
    leg = lambda x1, y1, x2, y2, x3, y3: f'<path d="M{x+x1},{y+y1} L{x+x2},{y+y2} L{x+x3},{y+y3}" stroke="{WH}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="{x+x3-2.4}" y="{y+y3-1}" width="5" height="3" fill="{K}"/>'
    g.append(leg(-20, -30, -25, -14, -22, -1)); g.append(leg(-14, -30, -11, -15, -14, -1))
    g.append(leg(16, -30, 24, -19, 18, -8)); g.append(leg(12, -30, 12, -14, 14, -1))
    g.append(f'<path d="M{x-25},{y-40} q-14,2 -15,22 q5,-10 12,-12 z" fill="{WH}"/>')                        # tail
    g.append(f'<path d="M{x-26},{y-44} q26,-9 46,-1 q5,10 0,17 q-24,7 -46,0 q-5,-8 0,-16 z" fill="{WH}"/>')   # body
    g.append(f'<path d="M{x+12},{y-44} q8,-18 20,-27 l9,5 q-6,11 -10,30 z" fill="{WH}"/>')                    # neck
    g.append(f'<path d="M{x+30},{y-72} l3,-7 l4,6 q10,6 15,16 q0,5 -6,4 q-7,-6 -17,-6 z" fill="{WH}"/>')      # head
    g.append(f'<circle cx="{x+41}" cy="{y-65}" r="1.1" fill="{K}"/>')
    g.append(f'<path d="M{x+30},{y-72} q-12,8 -17,28" stroke="{mix(WH,B,.35)}" stroke-width="2.5" fill="none" stroke-dasharray="3 1.5"/>')  # mane
    g.append(f'<path d="M{x+47},{y-58} L{x+8},{y-52}" stroke="{R}" stroke-width="1"/>')                       # rein
    # saddle cloth
    g.append(f'<path d="M{x-16},{y-47} h26 l2,16 q-15,6 -30,0 z" fill="{R}" stroke="{Y}" stroke-width="1.4"/>')
    # rider: cape, body, head, mitre, crozier, sack
    g.append(f'<path d="M{x-4},{y-78} q-18,10 -20,38 l24,2 l8,-34 z" fill="{R}"/>')
    g.append(f'<path d="M{x-2},{y-78} q9,4 8,20 l-6,22 h-7 z" fill="{WH}"/>')
    g.append(f'<path d="M{x+1},{y-70} l-1,26" stroke="{Y}" stroke-width="2"/>')
    g.append(f'<path d="M{x+2},{y-62} l12,6" stroke="{R}" stroke-width="3.5" stroke-linecap="round"/>')
    g.append(f'<circle cx="{x-1}" cy="{y-84}" r="5" fill="{mix(WH,R,.25)}"/>')
    g.append(f'<path d="M{x-5},{y-83} q4,12 9,0 q-1,7 -4.5,10 q-4,-3 -4.5,-10 z" fill="{WH}"/>')
    g.append(f'<path d="M{x-6.5},{y-87} q-1,-12 5.5,-18 q6.5,6 5.5,18 z" fill="{R}" stroke="{Y}" stroke-width="1"/>')
    g.append(f'<path d="M{x-1},{y-102} v13 M{x-4.5},{y-96} h7" stroke="{Y}" stroke-width="1.3"/>')
    g.append(f'<path d="M{x+15},{y-36} L{x+15},{y-100} q0,-8 -7,-7 q-5,2 -2,6" stroke="{Y}" stroke-width="1.7" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="M{x-22},{y-62} q-12,2 -10,16 q10,7 17,-2 q1,-9 -7,-14 z" fill="{mix(Y,R,.35)}" stroke="{K}" stroke-width=".6"/>')
    return "".join(g)
A(horse(hx, hy))
# hoofprints behind on the snowy ridge
for i in range(5):
    A(f'<ellipse cx="{hx-34-i*5.5}" cy="{hy+3+i*.3}" rx="1.4" ry=".7" fill="{mix(WH,B,.6)}"/>')

# ---- quay
A(f'<rect x="0" y="{BASE}" width="400" height="26" fill="{WH}"/>')
A(f'<path d="M0,{BASE+7} q40,-4 90,1 t120,-1 t190,2 v6 q-80,4 -160,1 t-240,2 z" fill="{mix(WH,B,.28)}"/>')
for i in range(26):   # footprints wandering along the quay
    fx = 30 + i * 9.5; fy = BASE + 15 + 3 * math.sin(i * .5) + (i % 2) * 2.5
    A(f'<ellipse cx="{fx}" cy="{fy}" rx="1.9" ry="1" fill="{mix(WH,B,.7)}"/>')
# quay wall
WY = BASE + 26
A(f'<rect x="0" y="{WY}" width="400" height="30" fill="{mix(K,R,.45)}"/>')
for r in range(8):
    yy = WY + 3.5 + r * 3.6
    A(f'<line x1="0" y1="{yy}" x2="400" y2="{yy}" stroke="{K}" stroke-width=".7"/>')
    A(f'<line x1="{-4 + (r%2)*5}" y1="{yy-1.8}" x2="400" y2="{yy-1.8}" stroke="{K}" stroke-width="3.6" stroke-dasharray=".8 9.2"/>')
A(f'<rect x="0" y="{WY-2}" width="400" height="3.4" fill="{mix(WH,B,.2)}"/>')
for mx in (64, 208, 330):   # mooring rings + icicles
    A(f'<circle cx="{mx}" cy="{WY+11}" r="3.2" fill="none" stroke="{WH}" stroke-width="1"/>')
for _ in range(34):
    ix = random.uniform(0, 400); A(f'<path d="M{ix:.1f},{WY+1} l1,{random.uniform(3,9):.1f} l1,-{random.uniform(3,8):.1f}" fill="{WH}"/>')

# bare trees, frosted
def branch(x, y, ang, ln, wd, depth):
    x2, y2 = x + ln * math.cos(ang), y - ln * math.sin(ang)
    A(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{K}" stroke-width="{wd:.1f}" stroke-linecap="round"/>')
    if wd > .9:
        A(f'<line x1="{x:.1f}" y1="{y-wd/2:.1f}" x2="{x2:.1f}" y2="{y2-wd/2:.1f}" stroke="{WH}" stroke-width="{max(.6,wd*.4):.1f}" stroke-linecap="round"/>')
    else:
        A(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{mix(WH,B,.2)}" stroke-width=".6"/>')
    if depth:
        for s in (-1, 1):
            branch(x2, y2, ang + s * random.uniform(.25, .6), ln * random.uniform(.62, .8), wd * .62, depth - 1)
        if random.random() < .4: branch(x2, y2, ang + random.uniform(-.15, .15), ln * .7, wd * .6, depth - 1)
for tx in (28, 268):
    A(f'<ellipse cx="{tx}" cy="{BASE+9}" rx="9" ry="2.6" fill="{mix(WH,B,.5)}"/>')
    branch(tx, BASE + 9, math.pi / 2 + random.uniform(-.06, .06), 44, 5, 5)

# street lamps
def lamp(x):
    A(f'<circle cx="{x}" cy="{BASE-52}" r="34" fill="url(#glow)"/>')
    A(f'<path d="M{x},{BASE+8} v-52" stroke="{K}" stroke-width="2.2"/><path d="M{x-3.5},{BASE+8} h7 M{x-2.5},{BASE+2} h5" stroke="{K}" stroke-width="2"/>')
    A(f'<polygon points="{x-4},{BASE-44} {x-5.5},{BASE-56} {x+5.5},{BASE-56} {x+4},{BASE-44}" fill="{Y}" stroke="{K}" stroke-width="1"/>')
    A(f'<path d="M{x-7},{BASE-56} L{x},{BASE-62} L{x+7},{BASE-56} z" fill="{K}"/><path d="M{x-7},{BASE-57} L{x},{BASE-63.5} L{x+7},{BASE-57}" stroke="{WH}" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    A(f'<ellipse cx="{x}" cy="{BASE+12}" rx="22" ry="5" fill="{mix(WH,Y,.6)}" opacity=".9"/>')
    A(f'<path d="M{x},{BASE+8} v-10" stroke="{K}" stroke-width="2.2"/><path d="M{x-3.5},{BASE+8} h7" stroke="{K}" stroke-width="2"/>')
for lx in (96, 204, 318): lamp(lx)

# bicycle against a railing, with snow on the saddle
bxx, byy = 142, BASE + 3
A(f'<path d="M118,{BASE+6} v-13 h58 v13 M132,{BASE+6} v-13 M147,{BASE+6} v-13 M162,{BASE+6} v-13" stroke="{K}" stroke-width="1.2" fill="none"/><path d="M117,{BASE-8} h60" stroke="{WH}" stroke-width="1.6"/>')
for c in (bxx - 11, bxx + 11):
    A(f'<circle cx="{c}" cy="{byy}" r="7.5" fill="none" stroke="{K}" stroke-width="1.3"/><circle cx="{c}" cy="{byy}" r="1" fill="{K}"/>')
A(f'<path d="M{bxx-11},{byy} l7,-12 h12 l3,12 M{bxx-4},{byy-12} l6,12 l9,-12 M{bxx+8},{byy-12} l-1,-5 h5 M{bxx-5},{byy-12} l-1,-3" stroke="{R}" stroke-width="1.4" fill="none" stroke-linejoin="round"/>')
A(f'<path d="M{bxx-10},{byy-16} h8" stroke="{WH}" stroke-width="2.6" stroke-linecap="round"/>')

# two children looking up (doubled so they read)
for cxp, cc, hc in ((182, R, Y), (192, B, R)):
    cy0 = BASE + 9
    A(f'<path d="M{cxp-4},{cy0} l1.5,-13 h5 l1.5,13 z" fill="{cc}"/><circle cx="{cxp}" cy="{cy0-16.5}" r="3.4" fill="{mix(WH,R,.25)}"/>')
    A(f'<path d="M{cxp-3.6},{cy0-17} q3.6,-8 7.2,0 z" fill="{hc}"/><circle cx="{cxp}" cy="{cy0-22}" r="1.3" fill="{WH}"/>')
    A(f'<path d="M{cxp+2},{cy0-11} l5,-8" stroke="{cc}" stroke-width="2" stroke-linecap="round"/>')
    A(f'<ellipse cx="{cxp+3}" cy="{cy0+1.5}" rx="8" ry="1.6" fill="{mix(WH,B,.55)}"/>')

# ---- canal
CY = WY + 30
A(f'<rect x="0" y="{CY}" width="400" height="{600-CY}" fill="url(#wat)"/>')
for (wx, wy) in lit_windows:   # every lit window drops a broken reflection
    ry = CY + (BASE - wy) * .42 + 6
    for k in range(4):
        yy = ry + k * 4.2 + random.uniform(-1, 1)
        if yy < 598:
            ln = random.uniform(4, 10) * (1 - k * .15)
            A(f'<path d="M{wx-ln/2+random.uniform(-2,2):.1f},{yy:.1f} q{ln/4:.1f},-1.2 {ln/2:.1f},0 t{ln/2:.1f},0" stroke="{Y if k<3 else mix(Y,K,.5)}" stroke-width="1.2" fill="none"/>')
for lx in (96, 204, 318):      # lamp reflections, long and wobbling
    for k in range(13):
        yy = CY + 5 + k * 6.2; ln = 13 - k * .7
        A(f'<path d="M{lx-ln/2+math.sin(k*1.7)*2.5:.1f},{yy:.1f} q{ln/4:.1f},-1.6 {ln/2:.1f},0 t{ln/2:.1f},0" stroke="{Y if k%3 else WH}" stroke-width="{1.7-k*.06:.2f}" fill="none"/>')
for _ in range(90):            # ripples
    x, y = random.uniform(-10, 400), random.uniform(CY + 4, 598); ln = random.uniform(6, 18)
    A(f'<path d="M{x:.1f},{y:.1f} q{ln/4:.1f},-1.3 {ln/2:.1f},0 t{ln/2:.1f},0" stroke="{random.choice([mix(K,B,.9), B, mix(B,WH,.3)])}" stroke-width=".7" fill="none"/>')
# a moored barge under snow
gx, gy = 40, CY + 22
A(f'<path d="M{gx-4},{gy} h112 l-10,15 h-92 z" fill="{K}" stroke="{WH}" stroke-width=".7"/>')
A(f'<path d="M{gx-4},{gy+1.5} h112" stroke="{R}" stroke-width="2.4"/>')
A(f'<rect x="{gx+56}" y="{gy-15}" width="30" height="15" fill="{G}" stroke="{K}" stroke-width=".8"/><rect x="{gx+60}" y="{gy-11}" width="7" height="6" fill="{Y}"/><rect x="{gx+72}" y="{gy-11}" width="7" height="6" fill="{Y}"/>')
A(f'<path d="M{gx+54},{gy-15} q16,-6 34,0 v2 h-34 z" fill="{WH}"/>')
A(f'<path d="M{gx+2},{gy} q4,-9 22,-8 t26,2 l2,6 z" fill="{WH}"/><path d="M{gx+6},{gy-3} q16,-5 40,-1" stroke="{mix(WH,B,.4)}" stroke-width=".8" fill="none"/>')
A(f'<path d="M{gx+80},{gy-17} v-12 h3 v12" fill="{K}"/><path d="M{gx+81.5},{gy-31} q4,-6 0,-11 q-5,-6 1,-12" stroke="{mix(WH,B,.3)}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-dasharray="4 2.5"/>')
A(f'<path d="M{gx+108},{gy} Q{gx+140},{gy-6} 208,{WY+12}" stroke="{WH}" stroke-width=".7" fill="none"/>')
for k in range(5):
    A(f'<path d="M{gx+2+k*4},{gy+18+k*4} h{96-k*10}" stroke="{mix(K,B,.9) if k%2 else R}" stroke-width="1" stroke-dasharray="{9-k} {3+k}"/>')

# ---- snow, over everything
for _ in range(330):
    x, y = random.uniform(0, 400), random.uniform(0, 600)
    r = random.choice([.6, .7, .8, 1.0, 1.2, 1.6]) * (1 if y < CY else .8)
    A(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{WH}"/>')
finish("".join(o), defs)
