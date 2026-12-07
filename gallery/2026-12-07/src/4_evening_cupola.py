# Evening — "Cupola". Looking straight up into the oval dome of Sant'Andrea al Quirinale
# (1658-70): ten ribs, gilded hexagonal coffers that shrink towards the lantern (a hex lattice
# laid in log-polar space, so every cell stays a true hexagon), windows holding the last blue
# of the day, the dove in the lantern, and red Cottanello marble in the corners.
import math, random
from lib import *
rng = np.random.default_rng(1670)
Hh, Wd = HH * S, WW * S
yy, xx = np.mgrid[0:Hh, 0:Wd].astype(np.float32) / S
CX, CY, EY, R0, R1 = 200.0, 296.0, 1.36, 30.0, 180.0
dx, dy = xx - CX, (yy - CY) / EY
e = np.hypot(dx, dy) + 1e-6; th = np.arctan2(dy, dx)
img = np.zeros((Hh, Wd, 3), np.uint8)
def put(m, col): img[m] = col

# --- corners: veined red marble ---------------------------------------------------------------
v1 = vnoise((Hh, Wd), 70 * S, rng, 4); v2 = vnoise((Hh, Wd), 30 * S, rng, 3); v3 = vnoise((Hh, Wd), 120 * S, rng, 2)
put(np.ones_like(e, bool), R)
put(np.abs(v1 - 0.5) < 0.008, W); put(np.abs(v2 - 0.52) < 0.008, K); put(np.abs(v1 - 0.38) < 0.006, Y)
put((v3 > 0.62) & (np.abs(v2 - 0.45) < 0.03), K)
# --- entablature ring with dentils and an inscription band -----------------------------------
put(e < R1 + 20, K); put(e < R1 + 18.5, W)
dent = (np.floor(th * 150 / (2 * math.pi)) % 2 == 0)
put((e < R1 + 17) & (e > R1 + 11) & dent, K)
put((e < R1 + 9.5) & (e > R1 + 8.5), K); put((e < R1 + 8.5) & (e > R1 + 2.5), Y)
bead = (np.abs(((th * 90 / (2 * math.pi)) % 1) - 0.5) < 0.3)
put((e < R1 + 7) & (e > R1 + 4) & bead, R)
put((e < R1 + 2.5) & (e > R1 + 1.2), K)
# --- dome surface: coffers -------------------------------------------------------------------
M = 30
u = th * M / (2 * math.pi); v = np.log(e / R0) * M / (2 * math.pi)
q3 = math.sqrt(3)
def nearest(u, v, ou, ov):
    cu = np.round(u - ou) + ou; cv = np.round((v - ov) / q3) * q3 + ov
    return u - cu, v - cv
a1, b1 = nearest(u, v, 0.5, 0.0); a2, b2 = nearest(u, v, 0.0, q3 / 2)
use1 = (a1 ** 2 + b1 ** 2) < (a2 ** 2 + b2 ** 2)
hu = np.where(use1, a1, a2); hv = np.where(use1, b1, b2)
d = np.maximum(np.abs(hu), np.abs(hu) / 2 + np.abs(hv) * q3 / 2)       # 0 centre .. 0.5 edge
cell_v = v - hv                                                           # row centre -> coffer size
big = np.exp(cell_v * 2 * math.pi / M) * R0 * 2 * math.pi / M            # coffer width in px
# screen-space direction of the offset inside a coffer, for the recess shadow
rx_, ry_ = np.cos(th), np.sin(th) * 1.0
sx_ = hu * (-ry_) + hv * rx_; sy_ = hu * rx_ + hv * ry_
lit = sx_ * (-0.6) + sy_ * (-0.8)
dome = (e < R1 + 1.2)
put(dome, W)
put(dome & (d < 0.455), K); put(dome & (d < 0.435), Y)
put(dome & (d < 0.345), K); put(dome & (d < 0.325), R)
wall = dome & (d < 0.325) & (d > 0.235)
put(wall & (lit > 0.04), K); put(wall & (lit < -0.09), Y)
phi = np.arctan2(hv, hu); rr = np.hypot(hu, hv)
ros = 0.115 * (0.72 + 0.28 * np.cos(6 * phi))
put(dome & (rr < ros + 0.022) & (big > 9), K); put(dome & (rr < ros) & (big > 9), Y)
put(dome & (rr < 0.035) & (big > 12), K)
put(dome & (d > 0.435) & (d < 0.455) & (big < 9), W)                  # tiny coffers: drop the hairline
# shade the dome's right flank a little: black stipple in the stucco, away from the west windows
# --- windows at the springing: one per bay, alternate bays ------------------------------------
sec = th * 10 / (2 * math.pi); sfrac = sec - np.floor(sec) - 0.5; sidx = np.floor(sec).astype(int) % 10
win_r = (e > R1 - 36) & (e < R1 - 5)
arch = np.abs(sfrac) < 0.19 * np.clip((R1 - 4 - e) / 14, 0, 1) ** 0.45
win = win_r & arch & dome
grow = lambda m, k: blur(m.astype(np.float32), k * S) > 0.12
frame = grow(win, 2.2) & dome
put(grow(win, 3.4) & dome, K); put(frame, W); put(grow(win, 0.9) & dome, K); put(win, B)
mull = win & ((np.abs(sfrac) < 0.012) | (np.abs(((R1 - e) % 13) - 6.5) < 0.6)); put(mull, W)
stars = win & (rng.random(e.shape) > 0.99965); put(blur(stars.astype(np.float32), 0.7 * S) > 0.05, Y)
# --- ribs ---------------------------------------------------------------------------------------
rsec = (th + math.pi / 10) * 10 / (2 * math.pi); rf = (rsec - np.floor(rsec) - 0.5) * (2 * math.pi / 10) * e   # px from rib axis
ribm = dome & (e > R0)
wrib = 5.0 + e * 0.022
put(ribm & (np.abs(rf) < wrib + 1.2), K); put(ribm & (np.abs(rf) < wrib), W)
put(ribm & (np.abs(rf) < wrib * 0.5), Y); put(ribm & (np.abs(np.abs(rf) - wrib * 0.5) < 0.5), K)
leafp = ((e / 7.0) % 1.0); put(ribm & (np.abs(rf) < wrib * 0.5 * (1 - leafp)) & (leafp > 0.08), R)   # laurel chevrons up the rib
# --- lantern --------------------------------------------------------------------------------------
put(e < R0 + 11, K); put(e < R0 + 9.5, Y); put((e < R0 + 6.5) & (e > R0 + 3), R)
put((e < R0 + 6.5) & (e > R0 + 3) & (np.abs(((th * 20 / (2 * math.pi)) % 1) - 0.5) < 0.2), Y)       # cherub-head ring, abbreviated
put(e < R0 + 1.2, K); put(e < R0, B)
ray = np.cos(th * 16) > 0.55 - 0.9 * (1 - e / R0); put((e < R0) & ray, Y)
put(e < 15, Y); put(e < 13.2, W)
# the dove
c = Canvas(K); c.im = Image.fromarray(img); c.d = ImageDraw.Draw(c.im)
dv = [(200, 281), (203, 286), (213, 284), (220, 289), (207, 294), (204, 304), (200, 300), (196, 304), (193, 294), (180, 289), (187, 284), (197, 286)]
c.poly([(x, CY + (y - 292) * 1.25) for x, y in dv], fill=W, outline=K, w=0.9)
c.circle(200, CY - 13, 1.2, fill=R)
# one bee has found the gilding
bee(c, 141, 398, 30, -0.9, body=K, stripe=Y, wing=W, line=K)
c.save()
