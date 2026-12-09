"""Drawing kit for the cyclorama. Units are final pixels (the panorama is 2000x600); drawn at 3x."""
import math, random
from PIL import Image, ImageDraw, ImageFont

S = 3
PW, PH = 2000, 600
K = (0, 0, 0); WH = (255, 255, 255); R = (0xE0, 0x1B, 0x24)
Y = (0xF5, 0xD4, 0x00); B = (0x12, 0x3D, 0xB0); G = (0x1E, 0x9B, 0x3C)
def mix(a, b, t): return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3))
ICE = mix(B, WH, 0.6); NAVY = mix(B, K, 0.6); BROWN = mix(R, K, 0.55); ORANGE = mix(Y, R, 0.45)
BUFF = mix(mix(Y, R, 0.4), WH, 0.6); DG = mix(G, K, 0.45); LG = mix(G, Y, 0.5); GREY = mix(WH, K, 0.45); PINK = mix(R, WH, 0.5)
COATS = [R, B, G, Y, WH, K, R, B, ORANGE, BROWN]
LEGS = [K, B, BROWN, K, NAVY, WH]
SKINS = [BUFF, BUFF, mix(BUFF, WH, 0.4), BROWN, mix(BROWN, BUFF, 0.5), Y]

class C:
    def __init__(s, im):
        s.im = im; s.d = ImageDraw.Draw(im)
    def line(s, pts, col, w=1.0):
        s.d.line([(x * S, y * S) for x, y in pts], fill=col, width=max(1, round(w * S)), joint="curve")
    def poly(s, pts, col, ol=None, ow=0.35):
        p = [(x * S, y * S) for x, y in pts]
        s.d.polygon(p, fill=col)
        if ol: s.d.line(p + [p[0]], fill=ol, width=max(1, round(ow * S)))
    def rect(s, x0, y0, x1, y1, col, ol=None, ow=0.35):
        s.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, ol, ow)
    def circ(s, x, y, r, col, ol=None, ow=0.35):
        s.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=col, outline=ol, width=max(1, round(ow * S)) if ol else 0)
    def ell(s, x, y, rx, ry, col, ol=None, ow=0.35):
        s.d.ellipse([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], fill=col, outline=ol, width=max(1, round(ow * S)) if ol else 0)
    def arc(s, x, y, rx, ry, a0, a1, col, w=1.0):
        s.d.arc([(x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S], a0, a1, fill=col, width=max(1, round(w * S)))
    def text(s, x, y, t, size, col, bold=True, anchor="mm"):
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""), max(6, int(size * S)))
        s.d.text((x * S, y * S), t, font=f, fill=col, anchor=anchor)

# ------------------------------------------------------------------ people
def person(cv, x, y, r, s=1.0, coat=None, legs=None, hat="rand", pose="walk", face=None, prop=None, skin=None,
           dress=None, night=False, pcol=None):
    """a small figure standing on (x, y). ~17*s px tall."""
    h = 17 * s; ol = ICE if night else K
    coat = coat or r.choice(COATS); legs = legs or r.choice(LEGS); skin = skin or r.choice(SKINS)
    face = face or r.choice([-1, 1]); dress = r.random() < 0.3 if dress is None else dress
    if hat == "rand": hat = r.choice(["cap", "top", "hair", "hair", "bobble", "wide", "beret", "hair", "scarf"])
    pcol = pcol or r.choice([R, Y, B, G, WH])
    if night and coat == K: coat = NAVY
    if night and legs in (K, NAVY): legs = B
    hip, sh, hd = y - h * 0.42, y - h * 0.76, y - h * 0.88
    if pose == "sit":
        hip, sh, hd = y - h * 0.18, y - h * 0.52, y - h * 0.64
        cv.line([(x, hip), (x + face * h * 0.28, hip), (x + face * h * 0.3, y)], legs, 1.5 * s)
    else:
        st = {"walk": 0.2, "run": 0.4, "stand": 0.07, "wave": 0.07, "carry": 0.16, "reach": 0.1}.get(pose, 0.1) * h * r.uniform(0.7, 1.1)
        for sg in (-1, 1):
            kx = x + sg * st * 0.6 + (face * h * 0.06 if pose == "run" else 0)
            cv.line([(x, hip), (kx, (hip + y) / 2), (x + sg * st, y - (1.5 * s if sg * face > 0 and pose == "run" else 0))], legs, 1.5 * s)
            cv.line([(x + sg * st, y), (x + sg * st + face * 1.5 * s, y)], K if not night else ICE, 0.9 * s)
    bw = 2.5 * s
    if dress and pose != "sit":
        cv.poly([(x - bw, sh), (x + bw, sh), (x + bw * 1.9, y - h * 0.2), (x - bw * 1.9, y - h * 0.2)], coat, ol)
    else:
        cv.poly([(x - bw, sh), (x + bw, sh), (x + bw * 1.15, hip + 1.2 * s), (x - bw * 1.15, hip + 1.2 * s)], coat, ol)
    # arms
    hx, hy = x + face * h * 0.26, sh + h * 0.2            # leading hand
    if pose in ("wave", "reach"): hx, hy = x + face * h * 0.22, sh - h * 0.24
    if pose == "carry": hx, hy = x + face * h * 0.3, sh + h * 0.1
    if pose == "run": hx, hy = x + face * h * 0.3, sh + h * 0.02
    cv.line([(x + face * bw * 0.6, sh + s), (hx, hy)], coat, 1.4 * s)
    if pose in ("walk", "run", "wave"):
        cv.line([(x - face * bw * 0.6, sh + s), (x - face * h * 0.2, sh + h * 0.24)], coat, 1.4 * s)
    cv.circ(hx, hy, 0.8 * s, skin)
    cv.circ(x + face * 0.4 * s, hd - 1.0 * s, 2.3 * s, skin, ol)
    hy0 = hd - 1.0 * s
    hc = r.choice([K, BROWN, Y, R, WH, K]) if not night else r.choice([BROWN, Y, WH])
    if hat == "hair": cv.d.pieslice([(x - 2.5 * s) * S, (hy0 - 2.6 * s) * S, (x + 2.9 * s) * S, (hy0 + 2.4 * s) * S], 180, 360, fill=hc)
    elif hat == "cap": cv.d.pieslice([(x - 2.5 * s) * S, (hy0 - 2.7 * s) * S, (x + 2.9 * s) * S, (hy0 + 2.3 * s) * S], 180, 360, fill=pcol); cv.line([(x, hy0 - 0.3 * s), (x + face * 3.8 * s, hy0 - 0.3 * s)], pcol, 0.9 * s)
    elif hat == "top": cv.rect(x - 1.9 * s, hy0 - 6 * s, x + 2.5 * s, hy0 - 1.6 * s, K if not night else B); cv.line([(x - 3.2 * s, hy0 - 1.6 * s), (x + 3.8 * s, hy0 - 1.6 * s)], K if not night else B, 0.9 * s)
    elif hat == "bobble": cv.d.pieslice([(x - 2.5 * s) * S, (hy0 - 3.0 * s) * S, (x + 2.9 * s) * S, (hy0 + 2.3 * s) * S], 180, 360, fill=pcol); cv.circ(x + 0.3 * s, hy0 - 3.4 * s, 1.1 * s, WH)
    elif hat == "wide": cv.ell(x + 0.3 * s, hy0 - 1.8 * s, 4.6 * s, 1.1 * s, pcol, ol); cv.circ(x + 0.3 * s, hy0 - 2.6 * s, 1.7 * s, pcol)
    elif hat == "beret": cv.ell(x - face * 0.5 * s, hy0 - 2.2 * s, 3.1 * s, 1.3 * s, pcol)
    elif hat == "scarf": cv.d.pieslice([(x - 2.6 * s) * S, (hy0 - 2.7 * s) * S, (x + 3.0 * s) * S, (hy0 + 2.6 * s) * S], 150, 390, fill=pcol)
    elif hat == "chef": cv.rect(x - 2 * s, hy0 - 6.5 * s, x + 2.6 * s, hy0 - 1.8 * s, WH, ol); cv.circ(x + 0.3 * s, hy0 - 6.4 * s, 2.6 * s, WH, ol)
    elif hat == "helmet": cv.d.pieslice([(x - 2.8 * s) * S, (hy0 - 3.0 * s) * S, (x + 3.2 * s) * S, (hy0 + 2.3 * s) * S], 180, 360, fill=Y, outline=ol)
    elif hat == "crown": cv.poly([(x - 2.2 * s, hy0 - 1.6 * s), (x - 2.2 * s, hy0 - 5 * s), (x - 0.8 * s, hy0 - 3.4 * s), (x + 0.3 * s, hy0 - 5.2 * s), (x + 1.4 * s, hy0 - 3.4 * s), (x + 2.8 * s, hy0 - 5 * s), (x + 2.8 * s, hy0 - 1.6 * s)], Y, ol)
    # props
    if prop == "umbrella":
        cv.line([(hx, hy), (hx, hy - h * 0.62)], ol, 0.6 * s)
        cv.d.pieslice([(hx - h * 0.42) * S, (hy - h * 0.95) * S, (hx + h * 0.42) * S, (hy - h * 0.3) * S], 180, 360, fill=pcol, outline=ol)
    elif prop == "balloon":
        cv.line([(hx, hy), (hx + face * 2 * s, hy - h * 0.8)], ol, 0.4)
        cv.ell(hx + face * 2 * s, hy - h * 1.0, 2.6 * s, 3.2 * s, pcol, ol)
    elif prop == "bag": cv.rect(hx - 1.8 * s, hy, hx + 1.8 * s, hy + 3.6 * s, pcol, ol)
    elif prop == "basket": cv.d.pieslice([(hx - 2.8 * s) * S, (hy - 2 * s) * S, (hx + 2.8 * s) * S, (hy + 4 * s) * S], 0, 180, fill=BROWN, outline=ol); cv.circ(hx, hy + 0.6 * s, 1.1 * s, pcol)
    elif prop == "rod": cv.line([(hx, hy), (hx + face * h * 0.9, hy - h * 0.75)], BROWN if not night else ICE, 0.6 * s); cv.line([(hx + face * h * 0.9, hy - h * 0.75), (hx + face * h * 1.0, hy + h * 0.5)], ol, 0.35)
    elif prop == "broom": cv.line([(hx, hy - h * 0.5), (hx + face * 2 * s, y)], BROWN, 0.7 * s); cv.poly([(hx + face * 0.5 * s, y - 2.5 * s), (hx + face * 4.5 * s, y), (hx - face * 0.5 * s, y)], Y, ol)
    elif prop == "ladder":
        for dy in (0, 2.2 * s): cv.line([(x - h * 1.1, sh - 1 * s + dy), (x + h * 1.1, sh - 2.5 * s + dy)], BROWN if not night else ICE, 0.7 * s)
        for i in range(9): cv.line([(x - h * 1.05 + i * h * 0.26, sh - 1 * s - i * 0.18 * s), (x - h * 1.05 + i * h * 0.26, sh + 1.3 * s - i * 0.18 * s)], BROWN if not night else ICE, 0.5 * s)
    elif prop == "tray": cv.line([(hx - 3.5 * s, hy), (hx + 3.5 * s, hy)], K if not night else ICE, 0.8 * s); [cv.circ(hx + i * 2.2 * s, hy - 1.2 * s, 1.1 * s, ORANGE) for i in (-1, 0, 1)]
    elif prop == "flag": cv.line([(hx, hy + 2 * s), (hx, hy - h * 0.8)], ol, 0.6 * s); cv.poly([(hx, hy - h * 0.8), (hx + face * 6 * s, hy - h * 0.65), (hx, hy - h * 0.5)], pcol, ol)
    elif prop == "lantern": cv.circ(hx, hy + 2.5 * s, 3.4 * s, mix(Y, K, 0.55)); cv.circ(hx, hy + 2.5 * s, 1.7 * s, Y); cv.circ(hx, hy + 2.5 * s, 0.8 * s, WH)
    elif prop == "horn": cv.poly([(hx - face * 1 * s, hy - 0.6 * s), (hx + face * 5 * s, hy - 2.2 * s), (hx + face * 5 * s, hy + 1.6 * s)], Y, ol)
    elif prop == "drum": cv.ell(x + face * 3.4 * s, hip - 1 * s, 2.8 * s, 3.2 * s, WH, ol); cv.arc(x + face * 3.4 * s, hip - 1 * s, 2.8 * s, 3.2 * s, 0, 360, R, 0.6)
    elif prop == "pram": cv.d.pieslice([(hx + face * 1 * s - 3.5 * s) * S, (hy - 2 * s) * S, (hx + face * 1 * s + 3.5 * s) * S, (hy + 5 * s) * S], 0, 180, fill=pcol, outline=ol); [cv.circ(hx + face * 1 * s + d * 2.2 * s, y - 1.2 * s, 1.2 * s, K if not night else ICE) for d in (-1, 1)]
    elif prop == "sack": cv.ell(x - face * 3 * s, sh + 1 * s, 3.2 * s, 4 * s, WH if not night else ICE, ol)
    elif prop == "box": cv.rect(hx - 2.6 * s, hy - 3 * s, hx + 2.6 * s, hy + 1.5 * s, BROWN, ol)
    elif prop == "scope": cv.line([(hx - face * 1 * s, hy), (hx + face * 6 * s, hy - 5 * s)], Y, 1.2 * s)
    elif prop == "kite": cv.line([(hx, hy), (hx + face * h * 1.6, hy - h * 3.2)], ol, 0.35); kx, ky = hx + face * h * 1.6, hy - h * 3.2; cv.poly([(kx, ky - 5 * s), (kx + 3.4 * s, ky), (kx, ky + 6 * s), (kx - 3.4 * s, ky)], pcol, ol)
    return hx, hy

def child(cv, x, y, r, s=1.0, **kw): return person(cv, x, y, r, s * 0.66, **kw)

# ------------------------------------------------------------------ animals
def dog(cv, x, y, r, s=1.0, col=None, face=1, night=False):
    col = col or r.choice([BROWN, WH, K, ORANGE, BUFF]); ol = ICE if night else K
    if night and col == K: col = NAVY
    cv.ell(x, y - 4 * s, 4.2 * s, 2 * s, col, ol)
    for dx in (-3, -1.6, 1.8, 3.2): cv.line([(x + dx * s, y - 3 * s), (x + (dx + r.uniform(-.8, .8)) * s, y)], col, 0.9 * s)
    cv.circ(x + face * 4.6 * s, y - 5.6 * s, 1.9 * s, col, ol); cv.line([(x + face * 5.8 * s, y - 5 * s), (x + face * 7.4 * s, y - 4.8 * s)], col, 1.0 * s)
    cv.line([(x + face * 4 * s, y - 7 * s), (x + face * 3.4 * s, y - 8.4 * s)], col, 0.9 * s)
    cv.line([(x - face * 4 * s, y - 4.6 * s), (x - face * 6 * s, y - 7.5 * s)], col, 0.8 * s)
def cat(cv, x, y, r, s=1.0, col=K, face=1, night=False):
    ol = ICE if night else K
    cv.ell(x, y - 2.6 * s, 3 * s, 2.4 * s, col, ol); cv.circ(x + face * 2.6 * s, y - 5.4 * s, 1.8 * s, col, ol)
    for d in (-1, 1): cv.poly([(x + face * 2.6 * s + d * 1.6 * s, y - 6 * s), (x + face * 2.6 * s + d * 1.2 * s, y - 8.2 * s), (x + face * 2.6 * s + d * 0.2 * s, y - 6.8 * s)], col)
    cv.arc(x - face * 3.6 * s, y - 4 * s, 2.2 * s, 3.6 * s, 90 if face > 0 else 300, 250 if face > 0 else 450, col, 0.8 * s)
    if night: [cv.circ(x + face * 2.6 * s + d * 0.7 * s, y - 5.6 * s, 0.45 * s, Y) for d in (-1, 1)]
def goose(cv, x, y, r, s=1.0, face=1, col=WH, night=False):
    ol = ICE if night else K
    cv.ell(x, y - 3.4 * s, 3.4 * s, 2.2 * s, col, ol); cv.line([(x + face * 2.4 * s, y - 4 * s), (x + face * 3.6 * s, y - 8 * s)], col, 1.3 * s)
    cv.circ(x + face * 3.8 * s, y - 8.4 * s, 1.2 * s, col); cv.line([(x + face * 4.6 * s, y - 8.3 * s), (x + face * 6.2 * s, y - 8 * s)], ORANGE, 0.8 * s)
    for d in (-0.8, 1): cv.line([(x + d * s, y - 1.6 * s), (x + d * s, y)], ORANGE, 0.6 * s)
def duck(cv, x, y, r, s=1.0, face=1):
    cv.ell(x, y, 2.6 * s, 1.4 * s, r.choice([WH, BROWN, WH]), K); cv.circ(x + face * 2.4 * s, y - 1.8 * s, 1.1 * s, G); cv.line([(x + face * 3.2 * s, y - 1.7 * s), (x + face * 4.4 * s, y - 1.5 * s)], Y, 0.6 * s)
def bird(cv, x, y, r, s=1.0, col=K):
    f = r.uniform(-0.4, 0.9)
    cv.line([(x - 3.5 * s, y - 2.2 * s * f), (x - 1.2 * s, y - 0.6 * s), (x, y), (x + 1.2 * s, y - 0.6 * s), (x + 3.5 * s, y - 2.2 * s * f)], col, 0.7 * s)
def gull(cv, x, y, r, s=1.0, night=False):
    f = r.uniform(-0.3, 1.0); c = WH if not night else ICE
    cv.line([(x - 5 * s, y - 2.6 * s * f), (x - 1.8 * s, y - 1.2 * s), (x, y), (x + 1.8 * s, y - 1.2 * s), (x + 5 * s, y - 2.6 * s * f)], K, 1.5 * s)
    cv.line([(x - 4.6 * s, y - 2.5 * s * f), (x - 1.8 * s, y - 1.2 * s), (x, y), (x + 1.8 * s, y - 1.2 * s), (x + 4.6 * s, y - 2.5 * s * f)], c, 0.8 * s)
def horse(cv, x, y, r, s=1.0, col=None, face=1, night=False):
    col = col or r.choice([BROWN, WH, K, BROWN]); ol = ICE if night else K
    if night and col == K: col = NAVY
    cv.ell(x, y - 9 * s, 6.5 * s, 3.4 * s, col, ol)
    for dx in (-5, -3, 3.4, 5.2): cv.line([(x + dx * s, y - 7 * s), (x + (dx + r.uniform(-1, 1)) * s, y)], col, 1.3 * s)
    cv.poly([(x + face * 4 * s, y - 11 * s), (x + face * 8 * s, y - 16.5 * s), (x + face * 10 * s, y - 15.5 * s), (x + face * 7 * s, y - 8.5 * s)], col, ol)
    cv.ell(x + face * 10 * s, y - 15.4 * s, 2.6 * s, 1.5 * s, col, ol)
    cv.line([(x - face * 6 * s, y - 10 * s), (x - face * 8 * s, y - 4 * s)], K if col != K else BROWN, 1.0 * s)
def cow(cv, x, y, r, s=1.0, face=1, col=WH):
    cv.rect(x - 6 * s, y - 10 * s, x + 6 * s, y - 4.5 * s, col, K)
    for i in range(3): cv.circ(x + r.uniform(-4, 4) * s, y - r.uniform(5.5, 9) * s, r.uniform(1, 1.9) * s, K if col == WH else WH)
    for dx in (-5, -3, 3, 5): cv.line([(x + dx * s, y - 5 * s), (x + dx * s, y)], col if col != WH else K, 1.1 * s)
    cv.rect(x + face * 5.5 * s - 2 * s, y - 11.5 * s, x + face * 5.5 * s + 2.6 * s, y - 7.5 * s, col, K); cv.circ(x, y - 4.2 * s, 1.2 * s, PINK)
def sheep(cv, x, y, r, s=1.0, face=1, night=False):
    for dx in (-2.4, 2.4): cv.line([(x + dx * s, y - 3 * s), (x + dx * s, y)], K if not night else ICE, 0.8 * s)
    for i in range(6): cv.circ(x + r.uniform(-3, 3) * s, y - r.uniform(3.5, 6) * s, 2.2 * s, WH if not night else ICE)
    cv.circ(x + face * 4.2 * s, y - 5.6 * s, 1.6 * s, K if not night else B)
def elephant(cv, x, y, r, s=1.0, face=1):
    c = GREY
    cv.ell(x, y - 13 * s, 10 * s, 7 * s, c, K)
    for dx in (-7, -3.5, 3.5, 7): cv.rect(x + dx * s - 1.7 * s, y - 9 * s, x + dx * s + 1.7 * s, y, c, K)
    cv.circ(x + face * 10 * s, y - 16 * s, 5 * s, c, K); cv.ell(x + face * 7 * s, y - 16 * s, 3 * s, 4.6 * s, c, K)
    cv.line([(x + face * 13.5 * s, y - 14 * s), (x + face * 15.5 * s, y - 7 * s), (x + face * 18 * s, y - 6 * s)], c, 2.2 * s)
    cv.circ(x + face * 11.5 * s, y - 17.2 * s, 0.6 * s, K); cv.rect(x - 5 * s, y - 20 * s, x + 5 * s, y - 14 * s, R, K); cv.line([(x - 5 * s, y - 17 * s), (x + 5 * s, y - 17 * s)], Y, 0.8 * s)
def deer(cv, x, y, r, s=1.0, face=1, night=True):
    c = BUFF if not night else ICE
    cv.ell(x, y - 8 * s, 5 * s, 2.6 * s, c)
    for dx in (-4, -2.4, 2.6, 4): cv.line([(x + dx * s, y - 7 * s), (x + dx * s, y)], c, 0.8 * s)
    cv.line([(x + face * 4 * s, y - 9 * s), (x + face * 6 * s, y - 14 * s)], c, 1.6 * s); cv.ell(x + face * 7 * s, y - 14.4 * s, 2 * s, 1.2 * s, c)
    for d in (-1, 1): cv.line([(x + face * 6 * s, y - 15 * s), (x + face * 6 * s + d * 2 * s, y - 19 * s), (x + face * 6 * s + d * 3.4 * s, y - 18 * s)], c, 0.5 * s)
def owl(cv, x, y, r, s=1.0):
    cv.ell(x, y - 4 * s, 2.8 * s, 4 * s, WH, ICE); [cv.circ(x + d * 1.2 * s, y - 5.6 * s, 1.0 * s, Y) for d in (-1, 1)]; [cv.circ(x + d * 1.2 * s, y - 5.6 * s, 0.4 * s, K) for d in (-1, 1)]

# ------------------------------------------------------------------ vehicles
def bike(cv, x, y, r, s=1.0, face=1, frame=K, night=False, **kw):
    ol = ICE if night else K
    for d in (-1, 1): cv.circ(x + d * 5 * s, y - 3.2 * s, 3.2 * s, None, ol, 0.5); 
    cv.line([(x - 5 * s, y - 3.2 * s), (x, y - 3.4 * s), (x + 3 * s * face, y - 8 * s), (x - 2 * s * face, y - 8 * s), (x, y - 3.4 * s)], frame, 0.8 * s)
    cv.line([(x + 3 * s * face, y - 8 * s), (x + 5 * s * face, y - 3.2 * s)], frame, 0.8 * s); cv.line([(x + 3 * s * face, y - 8 * s), (x + 3.6 * s * face, y - 10.5 * s), (x + 5 * s * face, y - 10.5 * s)], ol, 0.6 * s)
    person(cv, x - 2 * s * face, y - 1.5 * s, r, s * 0.9, pose="sit", face=face, night=night, **kw)
    if night: cv.circ(x + 6.5 * s * face, y - 9 * s, 1.5 * s, Y)
def cart(cv, x, y, r, s=1.0, face=1, load=None, night=False, col=None):
    ol = ICE if night else K; load = load or r.choice(["hay", "barrels", "crates", "milk"])
    horse(cv, x + face * 17 * s, y, r, s, face=face, night=night)
    cv.line([(x + face * 8 * s, y - 7 * s), (x + face * 14 * s, y - 9 * s)], ol, 0.6 * s)
    cv.rect(x - 9 * s, y - 9 * s, x + 8 * s, y - 4 * s, col or BROWN, ol)
    for d in (-5.5, 5): cv.circ(x + d * s, y - 3 * s, 3 * s, None, ol, 0.8); cv.circ(x + d * s, y - 3 * s, 0.8 * s, ol)
    if load == "hay": cv.ell(x - 0.5 * s, y - 11.5 * s, 9 * s, 5.5 * s, Y, ol); [cv.line([(x + r.uniform(-8, 7) * s, y - r.uniform(8, 15) * s)] * 1 + [(x + r.uniform(-8, 7) * s, y - r.uniform(8, 15) * s)], ORANGE, 0.4) for _ in range(12)]
    elif load == "barrels": [cv.ell(x + d * s, y - 12 * s, 2.6 * s, 3.4 * s, BROWN, ol) or cv.line([(x + d * s - 2.4 * s, y - 12 * s), (x + d * s + 2.4 * s, y - 12 * s)], Y, 0.5) for d in (-6, -0.5, 5)]
    elif load == "crates": [cv.rect(x + d * s - 2.6 * s, y - (13 + (i % 2) * 4.4) * s, x + d * s + 2.6 * s, y - (9 + (i % 2) * 4.4) * s, r.choice([ORANGE, BUFF, G]), ol) for i, d in enumerate((-6, -6, -0.5, 5, 5))]
    else: [cv.rect(x + d * s - 1.4 * s, y - 13.5 * s, x + d * s + 1.4 * s, y - 9 * s, WH, ol) for d in (-6, -2.5, 1, 4.5)]
    person(cv, x + face * 6 * s, y - 8 * s, r, s * 0.85, pose="sit", face=face, night=night)
def car(cv, x, y, r, s=1.0, face=1, col=None, night=False, kind="car"):
    col = col or r.choice([R, B, G, Y, WH, K]); ol = ICE if night else K
    if night and col == K: col = NAVY
    L = {"car": 11, "bus": 20, "van": 14, "fire": 19}[kind]; Ht = {"car": 6, "bus": 12, "van": 10, "fire": 9}[kind]
    if kind == "fire": col = R
    cv.rect(x - L * s, y - (Ht + 2) * s, x + L * s, y - 2 * s, col, ol)
    if kind == "car": cv.poly([(x - 6 * s, y - 8 * s), (x - 4 * s, y - 13 * s), (x + 4.5 * s, y - 13 * s), (x + 7 * s, y - 8 * s)], col, ol); cv.rect(x - 3.4 * s, y - 12 * s, x + 4 * s, y - 8.6 * s, Y if night else ICE, ol)
    else:
        n = int(L / 3.4)
        for i in range(n): cv.rect(x - L * s + (1.5 + i * 2 * (L - 1.5) / n) * s, y - (Ht + 0.6) * s, x - L * s + (1.5 + (i + 0.78) * 2 * (L - 1.5) / n) * s, y - (Ht - 3.4) * s, Y if night else ICE, ol)
        if kind == "bus": cv.rect(x - L * s, y - 6.2 * s, x + L * s, y - 5 * s, WH); 
    for d in (-0.62, 0.62): cv.circ(x + d * L * s, y - 2 * s, 2.5 * s, K, ol if night else GREY, 0.6); cv.circ(x + d * L * s, y - 2 * s, 0.9 * s, GREY)
    cv.circ(x + face * (L - 0.6) * s, y - 4.5 * s, 1.1 * s, Y)
    if night: cv.poly([(x + face * L * s, y - 5 * s), (x + face * (L + 14) * s, y - 7 * s), (x + face * (L + 14) * s, y)], mix(Y, K, 0.6))
def rowboat(cv, x, y, r, s=1.0, n=2, col=None, night=False, rod=False):
    ol = ICE if night else K; col = col or r.choice([R, WH, Y, G, BROWN])
    for i in range(n): person(cv, x + (i - (n - 1) / 2) * 6 * s, y - 0.5 * s, r, s * 0.8, pose="sit", face=1, night=night, prop="rod" if rod and i == 0 else None)
    cv.poly([(x - (5 + 3.2 * n) * s, y - 3 * s), (x + (5 + 3.2 * n) * s, y - 3 * s), (x + (3 + 3.2 * n) * s, y + 1.5 * s), (x - (3 + 3.2 * n) * s, y + 1.5 * s)], col, ol)
    if not rod: cv.line([(x - 2 * s, y - 4 * s), (x + 5 * s, y + 4 * s)], BROWN if not night else ICE, 0.7 * s)
    cv.line([(x - (6 + 3.2 * n) * s, y + 2.4 * s), (x + (6 + 3.2 * n) * s, y + 2.4 * s)], WH if not night else ICE, 0.5)
def sailboat(cv, x, y, r, s=1.0, col=None, sail=None, night=False):
    ol = ICE if night else K; col = col or r.choice([R, B, WH, G, K]); sail = sail or r.choice([WH, R, Y, WH, ORANGE])
    if night: sail = ICE if sail == WH else mix(sail, K, 0.4)
    cv.line([(x, y - 3 * s), (x, y - 27 * s)], ol, 0.7 * s)
    cv.poly([(x + 1 * s, y - 26 * s), (x + 12 * s, y - 5 * s), (x + 1 * s, y - 5 * s)], sail, ol); cv.poly([(x - 1 * s, y - 22 * s), (x - 8 * s, y - 5 * s), (x - 1 * s, y - 5 * s)], sail, ol)
    cv.poly([(x, y - 27 * s), (x + 5 * s, y - 28.5 * s), (x, y - 30 * s)], R)
    person(cv, x - 5 * s, y - 2.6 * s, r, s * 0.7, pose="sit", night=night)
    cv.poly([(x - 12 * s, y - 4 * s), (x + 13 * s, y - 4 * s), (x + 9 * s, y + 1.5 * s), (x - 9 * s, y + 1.5 * s)], col, ol)
    cv.line([(x - 13 * s, y + 2.4 * s), (x + 14 * s, y + 2.4 * s)], WH if not night else ICE, 0.5)
def steamer(cv, x, y, r, s=1.0, night=False, name="", L=44):
    ol = ICE if night else K
    cv.poly([(x - L * s, y - 9 * s), (x + (L + 5) * s, y - 9 * s), (x + (L - 3) * s, y + 2 * s), (x - (L - 3) * s, y + 2 * s)], K if not night else NAVY, ol)
    cv.rect(x - (L - 2) * s, y - 4.5 * s, x + (L - 1) * s, y - 2.5 * s, R)
    cv.rect(x - (L - 8) * s, y - 17 * s, x + (L - 12) * s, y - 9 * s, WH if not night else ICE, ol)
    for i in range(int((2 * L - 22) / 4)): cv.circ(x - (L - 10.5) * s + i * 4 * s, y - 13 * s, 1.0 * s, Y if night else B)
    cv.rect(x - (L - 16) * s, y - 23 * s, x + (L - 24) * s, y - 17 * s, WH if not night else ICE, ol)
    for d in (-8, 8): cv.rect(x + d * s - 3.2 * s, y - 34 * s, x + d * s + 3.2 * s, y - 23 * s, R, ol); cv.rect(x + d * s - 3.2 * s, y - 34 * s, x + d * s + 3.2 * s, y - 31 * s, K if not night else B)
    for d in (-8, 8):
        for i in range(7): cv.circ(x + d * s - i * 3.4 * s - r.uniform(0, 2) * s, y - (37 + i * 2.6) * s, (2 + i * 0.6) * s, GREY if not night else NAVY)
    cv.line([(x - (L - 5) * s, y - 9 * s), (x - (L - 5) * s, y - 30 * s)], ol, 0.6 * s); cv.line([(x + (L - 2) * s, y - 9 * s), (x + (L - 2) * s, y - 26 * s)], ol, 0.6 * s)
    for i in range(12): cv.poly([(x - (L - 5) * s + i * (2 * L - 7) / 12 * s, y - (30 - abs(i - 6) * 0.9) * s), (x - (L - 5) * s + (i + 0.5) * (2 * L - 7) / 12 * s, y - (27 - abs(i - 6) * 0.9) * s), (x - (L - 5) * s + (i + 1) * (2 * L - 7) / 12 * s, y - (30 - abs(i + 1 - 6) * 0.9) * s)], [R, Y, G, WH, B][i % 5])
    for i in range(int(L / 3)): person(cv, x - (L - 12) * s + i * 5.6 * s, y - 17 * s, r, s * 0.55, pose=r.choice(["stand", "wave"]), night=night)
    cv.line([(x - (L + 3) * s, y + 3 * s), (x + (L + 6) * s, y + 3 * s)], WH if not night else ICE, 0.7)
    if name: cv.text(x - (L - 12) * s, y - 6.6 * s, name, 3.2 * s, WH)
def train(cv, x, y, r, s=1.0, face=1, cars=5, night=False):
    """loco at x heading face; carriages trail behind."""
    ol = ICE if night else K
    for i in range(cars):
        cx = x - face * (27 + i * 30) * s; col = [R, G, B, Y, R, G][i % 6] if not night else [NAVY, mix(R, K, .5)][i % 2]
        cv.rect(cx - 14 * s, y - 14 * s, cx + 14 * s, y - 3 * s, col, ol); cv.rect(cx - 14.6 * s, y - 15.4 * s, cx + 14.6 * s, y - 14 * s, K if not night else B)
        for j in range(5):
            cv.rect(cx - 12 * s + j * 5 * s, y - 12 * s, cx - 8.6 * s + j * 5 * s, y - 7.6 * s, Y if night else ICE, ol)
            if r.random() < 0.6: cv.circ(cx - 10.3 * s + j * 5 * s, y - 9 * s, 1.0 * s, r.choice(SKINS))
        for d in (-9, 9): cv.circ(cx + d * s, y - 2.4 * s, 2.4 * s, K, ol if night else GREY, 0.5)
        cv.line([(cx + face * 14 * s, y - 5 * s), (cx + face * 16 * s, y - 5 * s)], ol, 0.8 * s)
    c = K if not night else NAVY
    cv.rect(x - 12 * s, y - 12 * s, x + 6 * s * face + (0 if face > 0 else 0), y - 3 * s, c, ol)
    cv.rect(x - face * 12 * s - (0 if face > 0 else 9 * s), y - 17 * s, x - face * 12 * s + (9 * s if face > 0 else 0), y - 3 * s, R, ol)
    cv.rect(x - face * 10 * s - (0 if face > 0 else 5 * s), y - 15 * s, x - face * 10 * s + (5 * s if face > 0 else 0), y - 10.6 * s, Y if night else ICE, ol)
    cv.ell(x + face * 2 * s, y - 9 * s, 10 * s, 4.4 * s, c, ol); cv.rect(x + face * 7 * s - 1.6 * s, y - 19 * s, x + face * 7 * s + 1.6 * s, y - 12 * s, c, ol); cv.rect(x + face * 7 * s - 2.4 * s, y - 20 * s, x + face * 7 * s + 2.4 * s, y - 18.4 * s, R)
    cv.circ(x + face * 1 * s, y - 14 * s, 1.6 * s, Y, ol)
    for d in (-8, -2, 4): cv.circ(x + face * d * s, y - 3.2 * s, 3.2 * s, R, ol, 0.6); cv.circ(x + face * d * s, y - 3.2 * s, 1 * s, K)
    cv.poly([(x + face * 12 * s, y - 5 * s), (x + face * 16 * s, y), (x + face * 12 * s, y)], R, ol)
    for i in range(14): cv.circ(x + face * 7 * s - face * i * 6 * s + r.uniform(-1, 1) * s, y - (22 + i * 2.2 + r.uniform(0, 2)) * s, (2.4 + i * 0.75) * s, WH if not night else mix(B, WH, 0.35))
    if night: cv.poly([(x + face * 12 * s, y - 9 * s), (x + face * 40 * s, y - 13 * s), (x + face * 40 * s, y - 1 * s)], mix(Y, K, 0.6)); cv.circ(x + face * 12 * s, y - 9 * s, 1.6 * s, Y)
def balloon(cv, x, y, r, s=1.0, cols=None, night=False):
    cols = cols or r.sample([R, Y, B, G, WH, ORANGE], 3); ol = ICE if night else K
    for i in range(8, 0, -1):
        w = 14 * s * math.sin(math.pi * i / 16 + 0.0); 
        cv.ell(x, y, 14 * s * abs(math.cos(math.pi * (i - 0.5) / 8 - math.pi / 2)) if False else 14 * s * (i / 8), 16 * s, cols[i % len(cols)])
    cv.ell(x, y, 14 * s, 16 * s, None, ol, 0.5)
    cv.poly([(x - 8.5 * s, y + 12.6 * s), (x + 8.5 * s, y + 12.6 * s), (x + 3.2 * s, y + 21 * s), (x - 3.2 * s, y + 21 * s)], cols[0], ol)
    for d in (-1, 1): cv.line([(x + d * 3 * s, y + 21 * s), (x + d * 2.6 * s, y + 25 * s)], ol, 0.4)
    cv.rect(x - 3 * s, y + 25 * s, x + 3 * s, y + 29.5 * s, BROWN, ol)
    for d in (-1.4, 1.4): cv.circ(x + d * s, y + 24.4 * s, 1.1 * s, r.choice(SKINS), ol)
    if night: cv.poly([(x - 1.2 * s, y + 22 * s), (x, y + 18.5 * s), (x + 1.2 * s, y + 22 * s)], Y)

# ------------------------------------------------------------------ plants & street furniture
def tree(cv, x, y, r, s=1.0, col=None, night=False, fruit=None, bare=False):
    col = col or r.choice([G, G, DG, LG]); h = r.uniform(20, 30) * s
    tk = BROWN if not night else NAVY
    cv.poly([(x - 1.8 * s, y), (x - 1.0 * s, y - h * 0.6), (x + 1.0 * s, y - h * 0.6), (x + 1.8 * s, y)], tk)
    if bare:
        for i in range(9):
            a = -math.pi / 2 + (i - 4) * 0.3; L = h * r.uniform(0.35, 0.6)
            cv.line([(x, y - h * 0.5), (x + L * 0.5 * math.cos(a), y - h * 0.5 + L * 0.6 * math.sin(a)), (x + L * math.cos(a) * 1.0, y - h * 0.5 + L * math.sin(a))], tk, 0.7 * s)
        return
    if night: col = mix(G, K, 0.62)
    blobs = [(x + r.uniform(-7, 7) * s, y - h * r.uniform(0.55, 1.0), r.uniform(4.5, 7.5) * s) for _ in range(8)]
    for bx, by, br in blobs: cv.circ(bx, by, br + 0.5 * s, K if not night else B)
    for bx, by, br in blobs: cv.circ(bx, by, br, col)
    for bx, by, br in blobs: cv.circ(bx - br * 0.3, by - br * 0.3, br * 0.5, mix(col, Y, 0.35) if not night else mix(G, K, 0.4))
    for _ in range(10):
        bx, by, br = r.choice(blobs); a = r.uniform(0, 6.28)
        cv.circ(bx + br * 0.6 * math.cos(a), by + br * 0.6 * math.sin(a), 0.7 * s, fruit if fruit else (DG if not night else B))
def fir(cv, x, y, r, s=1.0, night=False, col=None):
    h = r.uniform(24, 36) * s; col = col or (DG if not night else mix(G, K, 0.7)); ol = K if not night else B
    cv.rect(x - 1.1 * s, y - 4 * s, x + 1.1 * s, y, BROWN if not night else NAVY)
    for i in range(5):
        yy = y - 3 * s - h * i / 5.6; w = (9 - i * 1.5) * s
        cv.poly([(x - w, yy), (x, yy - h * 0.36), (x + w, yy)], col, ol)
        cv.line([(x - w * 0.5, yy - 1.5 * s), (x, yy - h * 0.3)], G if not night else mix(G, K, 0.45), 0.6 * s)
def lamp(cv, x, y, r, s=1.0, lit=False, night=False):
    ol = ICE if night else K
    cv.line([(x, y), (x, y - 18 * s)], ol, 0.9 * s)
    if lit: cv.circ(x, y - 19.5 * s, 6 * s, mix(Y, K, 0.6)); cv.circ(x, y - 19.5 * s, 3.4 * s, mix(Y, K, 0.25))
    cv.poly([(x - 1.8 * s, y - 18 * s), (x + 1.8 * s, y - 18 * s), (x + 1.3 * s, y - 22 * s), (x - 1.3 * s, y - 22 * s)], Y if lit else WH, ol)
def bench(cv, x, y, r, s=1.0, night=False, n=2):
    ol = ICE if night else K
    cv.line([(x - 7 * s, y - 4 * s), (x + 7 * s, y - 4 * s)], G if not night else B, 1.3 * s); cv.line([(x - 7 * s, y - 8 * s), (x + 7 * s, y - 8 * s)], G if not night else B, 1.1 * s)
    for d in (-6, 6): cv.line([(x + d * s, y - 8 * s), (x + d * s, y)], ol, 0.7 * s)
    for i in range(n): person(cv, x + (i - (n - 1) / 2) * 6 * s, y - 1 * s, r, s * 0.92, pose="sit", night=night)
def stall(cv, x, y, r, s=1.0, cols=None, goods=None, night=False):
    cols = cols or (r.choice([R, B, G, Y]), WH); ol = ICE if night else K
    goods = goods or r.choice([[R, ORANGE, Y], [G, LG, WH], [Y, BROWN], [R, PINK, WH], [B, ICE, WH]])
    for d in (-11, 11): cv.line([(x + d * s, y), (x + d * s, y - 20 * s)], ol, 0.8 * s)
    cv.rect(x - 11 * s, y - 9 * s, x + 11 * s, y - 2 * s, BROWN if not night else NAVY, ol)
    for i in range(9):
        for j in range(2): cv.circ(x - 9.2 * s + i * 2.3 * s, y - 10.2 * s - j * 1.8 * s, 1.15 * s, r.choice(goods), ol, 0.25)
    person(cv, x + r.uniform(-4, 4) * s, y - 3 * s, r, s * 0.95, pose="stand", night=night, hat=r.choice(["cap", "scarf", "hair"]))
    cv.rect(x - 11 * s, y - 9 * s, x + 11 * s, y - 2 * s, BROWN if not night else NAVY, ol)
    for i in range(9):
        for j in range(2): cv.circ(x - 9.2 * s + i * 2.3 * s, y - 10.2 * s - j * 1.8 * s, 1.15 * s, r.choice(goods), ol, 0.25)
    for i in range(8):
        x0 = x - 13 * s + i * 3.25 * s
        cv.poly([(x0, y - 20 * s), (x0 + 3.25 * s, y - 20 * s), (x0 + 3.25 * s + (i - 3.5) * 0.25 * s, y - 15.5 * s), (x0 + (i - 4.5) * 0.25 * s, y - 15.5 * s)], cols[i % 2], ol, 0.25)
    cv.poly([(x - 13 * s, y - 20 * s), (x + 13 * s, y - 20 * s), (x + 10 * s, y - 24 * s), (x - 10 * s, y - 24 * s)], cols[0], ol)
    if night: cv.circ(x, y - 14 * s, 1.6 * s, Y)

# ------------------------------------------------------------------ buildings
def house(cv, x, y, r, s=1.0, w=None, floors=None, wall=None, roof=None, kind=None, night=False, shop=None, lit=0.5, smoke=True, sign=None, glow=0.0):
    w = (w or r.uniform(22, 34)) * s; floors = floors or r.choice([2, 2, 3, 3, 4]); fh = 9.5 * s; h = floors * fh + 2 * s
    wall = wall or r.choice([WH, Y, R, BUFF, ORANGE, ICE, PINK, LG]); roof = roof or r.choice([R, K, BROWN, B, R])
    kind = kind or r.choice(["gable", "side", "side", "step", "mansard"])
    ol = K
    if night: wall = mix(wall, NAVY, 0.82) if wall != WH else mix(B, K, 0.45); roof = K if roof != R else mix(R, K, 0.7); ol = B
    x0, x1, yt = x - w / 2, x + w / 2, y - h
    cv.rect(x0, yt, x1, y, wall, ol, 0.5)
    # roof
    rh = r.uniform(9, 14) * s
    if kind == "gable":
        cv.poly([(x0 - 1.5 * s, yt), (x, yt - rh * 1.2), (x1 + 1.5 * s, yt)], wall, ol, 0.5)
        cv.line([(x0 - 2 * s, yt + 0.5 * s), (x, yt - rh * 1.2), (x1 + 2 * s, yt + 0.5 * s)], roof, 1.8 * s)
        cv.circ(x, yt - rh * 0.45, 1.8 * s, (Y if night and r.random() < lit else (K if night else B)), ol)
        top = yt - rh * 1.2
    elif kind == "step":
        n = 4
        for i in range(n): cv.rect(x0 + i * w / (2 * n), yt - (i + 1) * rh / n * 1.1, x1 - i * w / (2 * n), yt - i * rh / n * 1.1 + 0.5, wall, ol, 0.4)
        cv.rect(x - 1.5 * s, yt - rh * 0.6, x + 1.5 * s, yt - rh * 0.25, K if not night else (Y if r.random() < lit else K), ol)
        top = yt - rh * 1.1
    elif kind == "mansard":
        cv.poly([(x0 - 1 * s, yt), (x0 + 2.5 * s, yt - rh * 0.8), (x1 - 2.5 * s, yt - rh * 0.8), (x1 + 1 * s, yt)], roof, ol, 0.5)
        for i in range(max(1, int(w / (9 * s)))):
            dx = x0 + (i + 0.5) * w / max(1, int(w / (9 * s)))
            cv.rect(dx - 2 * s, yt - rh * 0.66, dx + 2 * s, yt - rh * 0.12, (Y if night and r.random() < lit else (NAVY if night else ICE)), ol)
        top = yt - rh * 0.8
    else:
        cv.poly([(x0 - 1.5 * s, yt), (x0 + 3 * s, yt - rh), (x1 - 3 * s, yt - rh), (x1 + 1.5 * s, yt)], roof, ol, 0.5)
        for i in range(1, 4): cv.line([(x0 - 1.5 * s + i * 1.1 * s, yt - i * rh / 4), (x1 + 1.5 * s - i * 1.1 * s, yt - i * rh / 4)], mix(roof, K, 0.35) if roof != K else (GREY if not night else B), 0.4)
        top = yt - rh
    # chimney + smoke
    for _ in range(r.choice([1, 1, 2])):
        cx = x + r.uniform(-0.3, 0.3) * w; ct = top - r.uniform(2, 5) * s
        cv.rect(cx - 1.6 * s, ct, cx + 1.6 * s, ct + 8 * s, BROWN if not night else NAVY, ol)
        if smoke and r.random() < 0.4:
            for i in range(r.randint(3, 5)): cv.circ(cx + i * 1.5 * s + r.uniform(-0.6, 0.6) * s, ct - 1.6 * s - i * 2.4 * s, (1.0 + i * 0.3) * s, WH if not night else mix(B, K, 0.3), GREY if not night else None, 0.25)
    # windows
    cols = max(2, int(w / (8.5 * s)))
    for f in range(floors):
        fy = y - (f + 1) * fh + 1.5 * s
        if f == 0 and shop: continue
        for c in range(cols):
            wx = x0 + (c + 0.5) * w / cols
            if f == 0 and c == cols // 2:
                cv.rect(wx - 2 * s, y - 7.5 * s, wx + 2 * s, y, r.choice([BROWN, G, B, R]) if not night else K, ol); cv.circ(wx + 1.2 * s, y - 3.6 * s, 0.4 * s, Y); continue
            on = (night and r.random() < lit) or (not night and r.random() < glow)
            cv.rect(wx - 2.1 * s, fy, wx + 2.1 * s, fy + 5.6 * s, Y if on else (K if night else B), ol if not on else K, 0.3)
            if not night or on: cv.line([(wx, fy), (wx, fy + 5.6 * s)], WH if not on else ORANGE, 0.4); cv.line([(wx - 2.1 * s, fy + 2.6 * s), (wx + 2.1 * s, fy + 2.6 * s)], WH if not on else ORANGE, 0.4)
            q = r.random()
            if q < 0.14 and (not night or on): cv.circ(wx, fy + 3.4 * s, 1.4 * s, r.choice(SKINS) if not night else K); cv.rect(wx - 1.6 * s, fy + 4.4 * s, wx + 1.6 * s, fy + 5.6 * s, r.choice(COATS) if not night else K)
            elif q < 0.4 and not night: cv.rect(wx - 2.6 * s, fy + 5.6 * s, wx + 2.6 * s, fy + 6.8 * s, BROWN); [cv.circ(wx + d * 1.3 * s, fy + 5.2 * s, 0.9 * s, r.choice([R, Y, PINK, WH])) for d in (-1.3, 0, 1.3)]
            elif q < 0.5 and not night: cv.rect(wx - 3.4 * s, fy, wx - 2.1 * s, fy + 5.6 * s, G, K, 0.25); cv.rect(wx + 2.1 * s, fy, wx + 3.4 * s, fy + 5.6 * s, G, K, 0.25)
    if shop:
        cv.rect(x0 + 1.5 * s, y - 7.8 * s, x1 - 1.5 * s, y - 1 * s, Y if night else ICE, ol)
        for i in range(int(w / (3.2 * s))): cv.circ(x0 + 3.2 * s + i * 3.0 * s, y - 2.6 * s - (i % 2) * 2.4 * s, 1.1 * s, r.choice([R, G, ORANGE, BROWN, WH, B]), K, 0.25)
        cv.rect(x - 2 * s, y - 7.8 * s, x + 2 * s, y, BROWN if not night else K, ol)
        n = max(4, int(w / (3.5 * s))); a = shop if isinstance(shop, tuple) else r.choice([R, G, B])
        for i in range(n): cv.poly([(x0 + i * w / n, y - 9.6 * s), (x0 + (i + 1) * w / n, y - 9.6 * s), (x0 + (i + 1) * w / n + 1 * s, y - 6.6 * s), (x0 + i * w / n - 1 * s, y - 6.6 * s)], a if i % 2 else WH, ol, 0.25)
    if sign: cv.rect(x0 + 2 * s, y - (floors - 0) * fh + (-1.5 if not shop else 0) * s + fh * (floors - 1) - 4.6 * s, x1 - 2 * s, y - 10.2 * s, WH if not night else Y, ol); cv.text(x, y - 12.4 * s, sign, 3.6 * s, K)
    return top
