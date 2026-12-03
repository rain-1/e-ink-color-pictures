# Shared helpers for 2026-12-03 (Conrad day). Everything works at 400x600, in pure
# palette colours: tone is made with screens (Bayer / line hatch) between two inks,
# detail is drawn on top with PIL.
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 400, 600
K=(0,0,0); WH=(255,255,255); R=(224,27,36); Y=(245,212,0); B=(18,61,176); G=(30,155,60)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)

def _bayer(n):
    if n == 1: return np.array([[0.]])
    b = _bayer(n//2)
    return np.block([[4*b, 4*b+2],[4*b+3, 4*b+1]])
BAY = (np.tile(_bayer(8), (H//8+1, W//8+1))[:H,:W] + 0.5) / 64.0

def hatch(angle=45, period=4.0):
    """line-screen threshold: tone becomes line width, like an engraving."""
    a = math.radians(angle)
    v = (XX*math.cos(a) + YY*math.sin(a)) / period
    f = v - np.floor(v)
    return np.abs(f-0.5)*2*0.98+0.01

def ramp(t, stops, thr=None):
    """t: HxW in 0..1. stops: list of colours (evenly spaced) -> HxWx3 screened image."""
    thr = BAY if thr is None else thr
    n = len(stops)-1
    t = np.clip(t, 0, 0.9999)*n
    i = np.floor(t).astype(int); f = t - i
    cols = np.array(stops, dtype=np.uint8)
    pick = i + (f > thr)
    return cols[np.clip(pick, 0, n)]

def vnoise(scale_x, scale_y, seed=0):
    rng = np.random.default_rng(seed)
    gw, gh = int(W/scale_x)+3, int(H/scale_y)+3
    g = rng.random((gh, gw)).astype(np.float32)
    x = XX/scale_x; y = YY/scale_y
    xi = x.astype(int); yi = y.astype(int); xf = x-xi; yf = y-yi
    xf = xf*xf*(3-2*xf); yf = yf*yf*(3-2*yf)
    a = g[yi,xi]; b = g[yi,xi+1]; c = g[yi+1,xi]; d = g[yi+1,xi+1]
    return a+(b-a)*xf+(c-a)*yf+(a-b-c+d)*xf*yf

def fbm(sx, sy, octaves=4, seed=0):
    out = np.zeros((H,W), np.float32); amp = 1; tot = 0
    for o in range(octaves):
        out += amp*vnoise(max(sx/2**o,1.5), max(sy/2**o,1.5), seed+o*17); tot += amp; amp *= 0.5
    return out/tot

class Canvas:
    def __init__(self, bg=WH):
        self.im = Image.new("RGB", (W,H), bg); self.d = ImageDraw.Draw(self.im); self.d.fontmode = "1"
    def arr(self): return np.asarray(self.im).copy()
    def set(self, a):
        self.im = Image.fromarray(a.astype(np.uint8), "RGB"); self.d = ImageDraw.Draw(self.im); self.d.fontmode = "1"
    def put(self, src, mask=None):
        """paste array (HxWx3) or colour where mask (bool HxW) is true."""
        a = self.arr()
        if mask is None: mask = np.ones((H,W), bool)
        if isinstance(src, tuple): a[mask] = src
        else: a[mask] = src[mask]
        self.set(a)
    def save(self):
        self.im.save(os.environ.get("OUT_RAW", "out.png"))

def mask_of(fn):
    m = Image.new("L", (W,H), 0); fn(ImageDraw.Draw(m)); return np.asarray(m) > 127

def poly_mask(pts): return mask_of(lambda d: d.polygon(pts, fill=255))

def font(size, style="serif-italic"):
    p = {"serif":"/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
         "serif-italic":"/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
         "serif-bold":"/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
         "sans":"/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"}[style]
    return ImageFont.truetype(p, size)

def curve(p0, p1, p2, n=24):
    """quadratic bezier points"""
    out = []
    for i in range(n+1):
        t = i/n
        out.append(((1-t)**2*p0[0]+2*t*(1-t)*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*t*(1-t)*p1[1]+t*t*p2[1]))
    return out
