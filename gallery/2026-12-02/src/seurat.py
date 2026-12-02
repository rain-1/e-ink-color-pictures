"""Shared tools for 2026-12-02 (Seurat's birthday): the six pigments, a dab-scale
error-diffusing stippler, a complementary painted border, index-space drawing with
majority-vote downsampling, halftone screens, curved text."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 400, 600
P = {'k': (0, 0, 0), 'w': (255, 255, 255), 'r': (0xE0, 0x1B, 0x24),
     'y': (0xF5, 0xD4, 0x00), 'b': (0x12, 0x3D, 0xB0), 'g': (0x1E, 0x9B, 0x3C)}
ORDER = 'kwrybg'
IDX = {c: i for i, c in enumerate(ORDER)}
PAL = np.array([P[c] for c in ORDER], float)
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SERIF_B = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SERIF_I = '/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf'


def save(img):
    img.convert('RGB').save(os.environ.get('OUT_RAW', 'out.png'))


def to_target(img2x, blur=1.2):
    """PIL RGB at any multiple of 400x600 -> float (H,W,3) target."""
    im = img2x.filter(ImageFilter.GaussianBlur(blur)).resize((W, H), Image.LANCZOS)
    return np.asarray(im, float)


def complement_border(T, width=13, darken=0.78):
    """Seurat painted dotted borders in the complement of whatever lay beside them."""
    im = Image.fromarray(np.clip(T, 0, 255).astype(np.uint8))
    bl = np.asarray(im.filter(ImageFilter.GaussianBlur(14)), float)
    comp = (255 - bl) * darken
    # push the complement away from grey so it stays a colour
    m = comp.mean(-1, keepdims=True)
    comp = np.clip(m + (comp - m) * 1.9, 0, 255)
    out = T.copy()
    yy, xx = np.mgrid[0:H, 0:W]
    band = (xx < width) | (xx >= W - width) | (yy < width) | (yy >= H - width)
    out[band] = comp[band]
    return out, band


def stipple(T, spacing=2.7, length=3.0, width=2, flow=None, seed=0, ground='w',
            allowed='kwrybg', jitter=0.5, fleck=0.03, mask=None, img=None, damp=0.92):
    """Lay dabs of pure pigment on a jittered hex grid, diffusing colour error from
    dab to dab so neighbours mix optically toward the target. flow(x,y)->angle."""
    rng = np.random.default_rng(seed)
    pal = np.array([P[c] for c in allowed], float)
    if img is None:
        img = Image.new('RGB', (W, H), P[ground])
    d = ImageDraw.Draw(img)
    row = spacing * 0.866
    gw, gh = int(W / spacing) + 2, int(H / row) + 2
    err = np.zeros((gh + 2, gw + 4, 3))
    dabs = []
    for j in range(gh):
        fwd = (j % 2 == 0)
        dirn = 1 if fwd else -1
        for i in (range(gw) if fwd else range(gw - 1, -1, -1)):
            x = (i + 0.5 * (j % 2)) * spacing + rng.normal(0, jitter * spacing / 2)
            y = j * row + rng.normal(0, jitter * spacing / 2)
            xi, yi = min(max(int(x), 0), W - 1), min(max(int(y), 0), H - 1)
            if mask is not None and not mask[yi, xi]:
                continue
            want = T[yi, xi] + err[j, i + 2]
            dist = ((pal - want) ** 2).sum(1)
            k = int(dist.argmin())
            if fleck and rng.random() < fleck:
                k = int(np.argsort(dist)[1])
            e = np.clip((want - pal[k]) * damp, -160, 160)
            err[j, i + 2 + dirn] += e * 7 / 16
            err[j + 1, i + 2 - dirn] += e * 3 / 16
            err[j + 1, i + 2] += e * 5 / 16
            err[j + 1, i + 2 + dirn] += e * 1 / 16
            dabs.append((x, y, k))
    order = rng.permutation(len(dabs))
    for n in order:
        x, y, k = dabs[n]
        col = tuple(int(v) for v in pal[k])
        if length <= width:
            r = width / 2
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        else:
            a = flow(x, y) if flow else 0.0
            a += rng.normal(0, 0.25)
            dx, dy = math.cos(a) * length / 2, math.sin(a) * length / 2
            d.line([x - dx, y - dy, x + dx, y + dy], fill=col, width=width)
    return img


# ---------- index-space drawing (pure palette, crisp) ----------
def new_p(scale=3, fill='w'):
    im = Image.new('P', (W * scale, H * scale), IDX[fill])
    im.putpalette([v for c in ORDER for v in P[c]])
    d = ImageDraw.Draw(im)
    d.fontmode = '1'
    return im, d


def down_mode(arr, s, nvals=6):
    """Majority-vote downsample of an integer label array by factor s."""
    h, w = arr.shape[0] // s, arr.shape[1] // s
    best = np.zeros((h, w), int); bestc = np.full((h, w), -1)
    for v in range(nvals):
        c = (arr == v).reshape(h, s, w, s).sum((1, 3))
        m = c > bestc
        best[m] = v; bestc[m] = c[m]
    return best


def idx_to_rgb(idx):
    return Image.fromarray(PAL[idx].astype(np.uint8), 'RGB')


def screen(tone, period=5.0, angle=45.0, x=None, y=None, phase=(0.0, 0.0)):
    """Round-dot halftone: boolean mask of dots covering `tone` (0..1) of the area."""
    if x is None:
        y, x = np.mgrid[0:H, 0:W].astype(float)
    a = math.radians(angle)
    u = (x * math.cos(a) + y * math.sin(a)) / period + phase[0]
    v = (-x * math.sin(a) + y * math.cos(a)) / period + phase[1]
    du, dv = u - np.round(u), v - np.round(v)
    tone = np.clip(tone, 0, 1)
    inv = tone > 0.5
    t = np.where(inv, 1 - tone, tone)
    r = np.sqrt(t / math.pi)
    d0 = np.hypot(du, dv)
    # for dark tones, dots of ground centred on the cell corners
    du2, dv2 = (u + 0.5) - np.round(u + 0.5), (v + 0.5) - np.round(v + 0.5)
    d1 = np.hypot(du2, dv2)
    return np.where(inv, d1 >= r, d0 < r)


def arc_text(im, text, cx, cy, radius, mid_deg, font, fill, spacing=1.0, bottom=False):
    """Text along a circle. mid_deg: clockwise from 12 o'clock. bottom=True flips so
    text at the foot of the circle reads left to right."""
    d = ImageDraw.Draw(im)
    widths = [d.textlength(ch, font=font) * spacing for ch in text]
    total = sum(widths)
    sgn = -1 if bottom else 1
    ang = math.radians(mid_deg) - sgn * (total / 2) / radius
    for ch, wd in zip(text, widths):
        a = ang + sgn * (wd / 2) / radius
        size = int(font.size * 2.4)
        tile = Image.new('L', (size, size), 0)
        td = ImageDraw.Draw(tile); td.fontmode = '1'
        td.text((size / 2, size / 2), ch, font=font, fill=255, anchor='mm')
        rot = -math.degrees(a) + (180 if bottom else 0)
        tile = tile.rotate(rot, resample=Image.NEAREST)
        px = cx + radius * math.sin(a); py = cy - radius * math.cos(a)
        im.paste(fill, (int(px - size / 2), int(py - size / 2)), tile)
        ang += sgn * wd / radius
