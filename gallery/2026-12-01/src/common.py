# Shared helpers for 2026-12-01. Everything is drawn at 3x in pure palette colours
# (no antialiasing), tone is made with an 8x8 Bayer screen whose cells are one final
# pixel, and the 3x canvas is reduced by majority vote so no off-palette fringe appears.
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, S = 400, 600, 3
K = (0, 0, 0); Wh = (255, 255, 255); R = (0xE0, 0x1B, 0x24)
Y = (0xF5, 0xD4, 0x00); B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)
PAL = np.array([K, Wh, R, Y, B, G], dtype=np.int32)
_M = np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],
               [60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],
               [15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])
_M = (_M + 0.5) / 64.0
FD = "/usr/share/fonts/truetype/"
FONTS = {"serif": FD+"liberation/LiberationSerif-Regular.ttf", "serifb": FD+"liberation/LiberationSerif-Bold.ttf",
         "serifi": FD+"liberation/LiberationSerif-Italic.ttf", "cal": FD+"crosextra/Caladea-Bold.ttf",
         "sansb": FD+"freefont/FreeSansBold.ttf", "dj": FD+"dejavu/DejaVuSerif-Bold.ttf"}

def font(name, size):
    return ImageFont.truetype(FONTS[name], int(round(size * S)))

def screen(h=H*S, w=W*S, scale=S):
    yy, xx = np.mgrid[0:h, 0:w]
    return _M[(yy // scale) % 8, (xx // scale) % 8]

_SCR = None
def ramp(tone, cols):
    """tone: (H*S, W*S) float 0..1 (or scalar). cols: list of colours. -> uint8 RGB array."""
    global _SCR
    if _SCR is None: _SCR = screen()
    tone = np.clip(np.broadcast_to(np.asarray(tone, dtype=np.float32), (H*S, W*S)), 0, 1)
    n = len(cols); t = tone * (n - 1)
    i = np.clip(np.floor(t).astype(int), 0, max(n - 2, 0)); f = t - i
    idx = i + (f > _SCR)
    return np.array(cols, dtype=np.uint8)[np.clip(idx, 0, n - 1)]

def grid():
    """1x-unit coordinate grids at 3x resolution: (X, Y)."""
    yy, xx = np.mgrid[0:H*S, 0:W*S]
    return (xx + 0.5) / S, (yy + 0.5) / S

class C:
    """Canvas in 1x units, stored at 3x."""
    def __init__(self, bg=Wh, mode="RGB"):
        if isinstance(bg, np.ndarray): self.im = Image.fromarray(bg, "RGB")
        else: self.im = Image.new(mode, (W*S, H*S), bg)
        self.d = ImageDraw.Draw(self.im); self.d.fontmode = "1"
    def mask(self):
        return C(0, "L")
    def _p(self, pts): return [(x*S, y*S) for x, y in pts]
    def poly(self, pts, fill=None, outline=None, w=1):
        if fill is not None: self.d.polygon(self._p(pts), fill=fill)
        if outline is not None: self.line(list(pts)+[pts[0]], outline, w)
    def line(self, pts, fill, w=1):
        self.d.line(self._p(pts), fill=fill, width=max(1, int(round(w*S))), joint="curve")
    def circ(self, x, y, r, fill=None, outline=None, w=1):
        self.ell(x, y, r, r, fill, outline, w)
    def ell(self, x, y, rx, ry, fill=None, outline=None, w=1):
        self.d.ellipse([(x-rx)*S, (y-ry)*S, (x+rx)*S, (y+ry)*S], fill=fill, outline=outline,
                       width=max(1, int(round(w*S))))
    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=1):
        self.d.rectangle([x0*S, y0*S, x1*S-1, y1*S-1], fill=fill, outline=outline, width=max(1, int(round(w*S))))
    def arc(self, x, y, r, a0, a1, fill, w=1):
        self.d.arc([(x-r)*S, (y-r)*S, (x+r)*S, (y+r)*S], a0, a1, fill=fill, width=max(1, int(round(w*S))))
    def text(self, x, y, s, f, fill, anchor="mm", spacing=0):
        if spacing:
            widths = [f.getlength(ch)/S + spacing for ch in s]; tot = sum(widths) - spacing
            cx = x - tot/2 if anchor[0] == "m" else x
            for ch, wd in zip(s, widths):
                self.d.text((cx*S, y*S), ch, font=f, fill=fill, anchor="l"+anchor[1]); cx += wd
        else:
            self.d.text((x*S, y*S), s, font=f, fill=fill, anchor=anchor)
    def tone(self, mask, tone, cols):
        """Paste a Bayer-screened ramp through a mask (a C in L mode, or an L image / bool array)."""
        if isinstance(mask, C): mask = mask.im
        if isinstance(mask, np.ndarray): mask = Image.fromarray((mask*255).astype(np.uint8), "L")
        self.im.paste(Image.fromarray(ramp(tone, cols), "RGB"), (0, 0), mask)
    def paste(self, other, mask):
        if isinstance(mask, C): mask = mask.im
        self.im.paste(other.im if isinstance(other, C) else other, (0, 0), mask)
    def arr(self): return np.asarray(self.im)

def finish(c, ink_bias=None):
    """Majority-vote 3x -> 1x on palette indices, save to $OUT_RAW."""
    a = np.asarray(c.im if isinstance(c, C) else c).astype(np.int32)
    d = ((a[:, :, None, :] - PAL[None, None, :, :]) ** 2).sum(-1)
    idx = d.argmin(-1).reshape(H, S, W, S).transpose(0, 2, 1, 3).reshape(H, W, S*S)
    votes = np.stack([(idx == k).sum(-1) for k in range(6)], -1).astype(np.float32)
    if ink_bias:
        for k, b in ink_bias.items(): votes[..., k] *= b
    out = PAL[votes.argmax(-1)].astype(np.uint8)
    path = os.environ.get("OUT_RAW", "out.png")
    Image.fromarray(out, "RGB").save(path)

def chaikin(pts, n=2, closed=True):
    for _ in range(n):
        q = []
        m = len(pts)
        for i in range(m if closed else m - 1):
            a = pts[i]; b = pts[(i+1) % m]
            q.append((0.75*a[0]+0.25*b[0], 0.75*a[1]+0.25*b[1]))
            q.append((0.25*a[0]+0.75*b[0], 0.25*a[1]+0.75*b[1]))
        if not closed: q = [pts[0]] + q + [pts[-1]]
        pts = q
    return pts

def pol(cx, cy, r, deg):
    """Clock angle: 0 = twelve o'clock, clockwise."""
    a = math.radians(deg - 90)
    return (cx + r*math.cos(a), cy + r*math.sin(a))

def hand(c, cx, cy, deg, length, width, fill, tail=0.0):
    """A tapered clock hand as a polygon."""
    tip = pol(cx, cy, length, deg); l = pol(cx, cy, width, deg-90); r = pol(cx, cy, width, deg+90)
    back = pol(cx, cy, length*tail, deg+180)
    c.poly([l, tip, r, back], fill=fill)

def person(c, x, y, h, fill, pose=0, coat=None):
    """A small standing figure, feet at (x,y), height h. pose: 0 stand, 1 arm raised, 2 child/short coat."""
    hd = h*0.075
    c.circ(x, y-h+hd, hd, fill=fill)
    body = coat or fill
    c.poly([(x-h*0.11, y-h*0.80), (x+h*0.11, y-h*0.80), (x+h*0.14, y-h*0.38), (x-h*0.14, y-h*0.38)], fill=body)
    c.poly([(x-h*0.11, y-h*0.40), (x-h*0.01, y-h*0.40), (x-h*0.03, y), (x-h*0.10, y)], fill=fill)
    c.poly([(x+h*0.01, y-h*0.40), (x+h*0.11, y-h*0.40), (x+h*0.10, y), (x+h*0.03, y)], fill=fill)
    if pose == 1:
        c.line([(x+h*0.10, y-h*0.76), (x+h*0.22, y-h*0.95)], body, w=max(1, h*0.05))
    else:
        c.line([(x+h*0.12, y-h*0.78), (x+h*0.17, y-h*0.45)], body, w=max(1, h*0.05))
    c.line([(x-h*0.12, y-h*0.78), (x-h*0.17, y-h*0.45)], body, w=max(1, h*0.05))
