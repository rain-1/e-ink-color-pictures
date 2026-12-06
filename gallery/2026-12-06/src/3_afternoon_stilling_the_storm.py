"""Afternoon — Stilling the storm, as a mosaic. A flat cartoon is drawn in SVG, then
tesserae are laid along the iso-lines of the distance-to-contour field (the way
mosaicists run rows parallel to an outline), and cut with a Voronoi diagram."""
import os, random, math
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree
from common import *
random.seed(3); rng = np.random.default_rng(3)

o = []; A = o.append
A(f'<rect width="400" height="600" fill="{Y}"/>')
# rays from the hand in the top-right corner
for i in range(9):
    a0 = math.pi * (.52 + i * .058); a1 = a0 + .022
    A(f'<polygon points="372,44 {372+700*math.cos(a0):.0f},{44+700*math.sin(a0):.0f} {372+700*math.cos(a1):.0f},{44+700*math.sin(a1):.0f}" fill="{WH}"/>')
# the cloud the calm comes out of
CL = ((296, 36, 30), (334, 64, 30), (372, 80, 28), (396, 46, 34), (350, 28, 36))
for (x, y, r) in CL: A(f'<circle cx="{x}" cy="{y}" r="{r+10}" fill="{B}"/>')
for (x, y, r) in CL: A(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WH}"/>')
A(f'<circle cx="352" cy="48" r="17" fill="{B}"/>')
# three golden balls falling as stars: red-ringed discs in the sky
for (x, y) in ((70, 70), (150, 46), (226, 84)):
    A(f'<circle cx="{x}" cy="{y}" r="21" fill="{R}"/><circle cx="{x}" cy="{y}" r="14" fill="{Y}"/><circle cx="{x}" cy="{y}" r="6" fill="{WH}"/>')
# ---- sea: bands of rolling waves with curled crests
def wave(y0, amp, col, crest, ph):
    p = [(0, 600)]
    for x in range(0, 401, 4):
        p.append((x, y0 + amp * math.sin(x / 400 * math.pi * 3 + ph) + amp * .35 * math.sin(x / 400 * math.pi * 7 + ph * 2)))
    p.append((400, 600))
    q = [(x, y + 11) for x, y in p[1:-1]]
    A(f'<polygon points="{pts(p)}" fill="{crest}"/>')
    A(f'<polygon points="{pts([(0,600)]+q+[(400,600)])}" fill="{col}"/>')
def curl(x, y, s, col, bg):
    A(f'<circle cx="{x}" cy="{y}" r="{s}" fill="{WH}"/><circle cx="{x}" cy="{y}" r="{s*.62}" fill="{col}"/><circle cx="{x+s*.18}" cy="{y+s*.1}" r="{s*.3}" fill="{WH}"/>')
wave(330, 22, B, WH, 0.4)
for (x, y, s) in ((34, 318, 22), (366, 322, 24)): curl(x, y, s, B, WH)

# ---- the ship
HX, HY = 196, 372
A(f'<rect x="{HX-5}" y="{HY-232}" width="10" height="210" fill="{K}"/>')                        # mast
A(f'<path d="M{HX-98},{HY-205} h196 q-16,70 6,128 h-208 q22,-58 6,-128 z" fill="{K}"/>')       # sail outline
A(f'<path d="M{HX-90},{HY-198} h180 q-14,62 4,114 h-188 q18,-52 4,-114 z" fill="{WH}"/>')
A(f'<rect x="{HX-104}" y="{HY-214}" width="208" height="12" rx="4" fill="{R}"/>')              # yard
A(f'<path d="M{HX},{HY-232} l34,10 l-34,10 z" fill="{R}"/>')                                    # pennant
A(f'<circle cx="{HX}" cy="{HY-140}" r="34" fill="{R}"/><circle cx="{HX}" cy="{HY-140}" r="26" fill="{Y}"/>')
A(f'<path d="M{HX},{HY-162} v44 M{HX-22},{HY-140} h44" stroke="{R}" stroke-width="8"/>')       # cross on the sail
# rigging
A(f'<path d="M{HX-96},{HY-80} L{HX-140},{HY-30} M{HX+96},{HY-80} L{HX+146},{HY-34}" stroke="{K}" stroke-width="5"/>')
# hull
A(f'<path d="M{HX-176},{HY-62} q14,-6 26,6 q22,26 150,26 q128,0 150,-26 q12,-12 30,-10 q-6,60 -56,84 h-248 q-48,-24 -52,-80 z" fill="{K}"/>')
A(f'<path d="M{HX-166},{HY-50} q10,0 18,8 q26,24 148,24 q122,0 148,-24 q8,-8 20,-8 q-8,42 -48,62 h-240 q-38,-20 -46,-62 z" fill="{R}"/>')
A(f'<path d="M{HX-150},{HY-14} q150,22 300,0 l-8,13 q-142,20 -284,0 z" fill="{Y}"/>')
A(f'<path d="M{HX-136},{HY+10} q136,18 272,0 l-10,12 q-126,14 -252,0 z" fill="{K}"/>')
for k in range(-3, 4):   # shields along the gunwale
    A(f'<circle cx="{HX+k*40}" cy="{HY-22+abs(k)**1.5*-1.6}" r="15" fill="{[WH,Y,G][k%3]}"/>')
# prow beast
A(f'<path d="M{HX+168},{HY-58} q26,-34 6,-62 q24,4 30,30 q-8,-4 -14,0 q10,14 -2,36 z" fill="{K}"/><path d="M{HX+180},{HY-108} q12,4 16,16 l-10,-2 z" fill="{Y}"/>')
# stern curl
A(f'<path d="M{HX-172},{HY-58} q-22,-30 -2,-56 q16,-14 28,2 q-14,-4 -18,10 q-4,16 10,40 z" fill="{K}"/><circle cx="{HX-166}" cy="{HY-100}" r="7" fill="{Y}"/>')
# sailors and the saint
EYES = []
def sailor(x, y, robe, hair):
    A(f'<path d="M{x-19},{y+44} q0,-38 19,-40 q19,2 19,40 z" fill="{robe}"/>')
    A(f'<circle cx="{x}" cy="{y-10}" r="15" fill="{WH}"/><path d="M{x-16},{y-12} q16,-26 32,0 q-16,-9 -32,0 z" fill="{hair}"/>')
    EYES.extend([(x - 6, y - 8), (x + 6, y - 8)])
sailor(HX - 44, HY - 66, G, K); sailor(HX + 16, HY - 66, B, R); sailor(HX + 76, HY - 64, G, K); sailor(HX + 128, HY - 60, B, R)
# the saint at the stern, haloed, arm raised
SX, SY = HX - 112, HY - 96
A(f'<circle cx="{SX}" cy="{SY-14}" r="37" fill="{R}"/><circle cx="{SX}" cy="{SY-14}" r="27" fill="{Y}"/>')
A(f'<path d="M{SX-27},{SY+82} q-3,-66 27,-70 q30,4 27,70 z" fill="{R}"/>')
A(f'<path d="M{SX-7},{SY+16} h14 v66 h-14 z" fill="{WH}"/>')
A(f'<path d="M{SX+14},{SY+30} L{SX+52},{SY-6}" stroke="{R}" stroke-width="13" stroke-linecap="round"/><circle cx="{SX+56}" cy="{SY-12}" r="9" fill="{WH}"/>')
A(f'<circle cx="{SX}" cy="{SY-10}" r="15" fill="{WH}"/><path d="M{SX-13},{SY-6} q13,40 26,0 z" fill="{WH}"/>')
A(f'<path d="M{SX-14},{SY-18} q-2,-22 14,-32 q16,10 14,32 z" fill="{R}"/><path d="M{SX-16},{SY-17} h32 v7 h-32 z" fill="{K}"/>')
EYES.extend([(SX - 6, SY - 10), (SX + 6, SY - 10)])

# nearer waves, over the hull
wave(404, 16, G, WH, 2.1)
for (x, y, s) in ((96, 396, 20), (300, 398, 22), (196, 414, 15)): curl(x, y, s, G, WH)
wave(452, 18, B, WH, 4.0)
for (x, y, s) in ((40, 452, 24), (240, 446, 22), (368, 462, 20)): curl(x, y, s, B, WH)
wave(506, 14, K, G, 1.0)
wave(520, 14, B, B, 1.0)
# fish
def fishy(x, y, c, t, flip=1):
    A(f'<g transform="translate({x},{y}) scale({flip},1)"><path d="M-40,0 q36,-30 68,0 q-34,30 -68,0 z" fill="{c}"/><path d="M22,0 l26,-20 v40 z" fill="{t}"/></g>')
    EYES.append((x - 26 * flip, y - 3))
fishy(100, 552, WH, R); fishy(290, 560, Y, R, -1)
# ---- border: black, a red/white dentil band, black
bw = 22
A(f'<path d="M0,0 h400 v600 h-400 z M{bw},{bw} v{600-2*bw} h{400-2*bw} v-{600-2*bw} z" fill="{K}" fill-rule="evenodd"/>')
for i in range(0, 400, 16):
    for y in (5, 600 - 17):
        A(f'<rect x="{i}" y="{y}" width="8" height="12" fill="{R}"/><rect x="{i+8}" y="{y}" width="8" height="12" fill="{WH}"/>')
for j in range(0, 600, 16):
    for x in (5, 400 - 17):
        A(f'<rect x="{x}" y="{j}" width="12" height="8" fill="{WH}"/><rect x="{x}" y="{j+8}" width="12" height="8" fill="{R}"/>')
for (x, y) in ((0, 0), (400 - bw, 0), (0, 600 - bw), (400 - bw, 600 - bw)):
    A(f'<rect x="{x}" y="{y}" width="{bw}" height="{bw}" fill="{K}"/><circle cx="{x+bw/2}" cy="{y+bw/2}" r="7" fill="{Y}"/>')

cartoon = rasterize("".join(o))
a = np.asarray(cartoon, dtype=np.float32)
lab = ((a[:, :, None, :] - PAL[None, None]) ** 2).sum(-1).argmin(-1)      # nearest ink per pixel
# distance to the nearest contour
edge = np.zeros(lab.shape, bool)
edge[:-1] |= lab[:-1] != lab[1:]; edge[:, :-1] |= lab[:, :-1] != lab[:, 1:]
dist = ndimage.distance_transform_edt(~edge)
# candidate sites on iso-lines every T px, thinned greedily to ~T spacing
T = 4.4
ys, xs = np.nonzero(np.abs((dist - T / 2) % T - T / 2) > T / 2 - .5)   # dist ≈ T/2 + kT
order = rng.permutation(len(ys))
c = T * .78
grid = {}; sites = []
for (x, y) in EYES:
    grid.setdefault((int(x // c), int(y // c)), []).append((x, y)); sites.append((x, y))
NEYE = len(sites)
for i in order:
    x, y = xs[i] + rng.uniform(-.3, .3), ys[i] + rng.uniform(-.3, .3)
    gx, gy = int(x // c), int(y // c)
    ok = True
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for (px, py) in grid.get((gx + dx, gy + dy), ()):
                if (px - x) ** 2 + (py - y) ** 2 < c * c: ok = False
    if ok:
        grid.setdefault((gx, gy), []).append((x, y)); sites.append((x, y))
sites = np.array(sites)
tree = cKDTree(sites)
# supersampled Voronoi with grout where the two nearest sites are almost equidistant
SS = 3
yy, xx = np.mgrid[0:H * SS, 0:W * SS]
q = np.stack([(xx.ravel() + .5) / SS, (yy.ravel() + .5) / SS], 1)
d, idx = tree.query(q, k=2)
sx = np.clip(sites[:, 0].round().astype(int), 0, W - 1); sy = np.clip(sites[:, 1].round().astype(int), 0, H - 1)
ink = lab[sy, sx].copy()
ink_eye = np.arange(len(ink)) < NEYE
# a little hand-set irregularity: the odd stray tessera
r = rng.random(len(ink))
stray = {3: [(0.05, 1), (0.09, 2)],          # gold ground: a few white, fewer red
         4: [(0.07, 5), (0.11, 0)],          # blue sea: green and black
         5: [(0.08, 4), (0.12, 3)],          # green: blue and gold
         1: [(0.03, 3)], 2: [(0.04, 0)], 0: [(0.03, 4)]}
new = ink.copy()
for base, rules in stray.items():
    lo = 0
    for hi, to in rules:
        new[(ink == base) & (r >= lo) & (r < hi)] = to; lo = hi
new[ink_eye] = 0
img = PAL[new[idx[:, 0]]]
grout = (d[:, 1] - d[:, 0]) < .55
img[grout] = (28, 22, 20)
out = Image.fromarray(img.reshape(H * SS, W * SS, 3).astype(np.uint8)).resize((W, H), Image.BOX)
# hard two-level decision per pixel: tessera or grout
b = np.asarray(out, dtype=np.float32)
fin = PAL[((b[:, :, None, :] - PAL[None, None]) ** 2).sum(-1).argmin(-1)].astype(np.uint8)
Image.fromarray(fin).save(os.environ.get("OUT_RAW", "out_raw.png"))
