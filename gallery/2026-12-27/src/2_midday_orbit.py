"""Midday: a plate of the three laws — the ellipse, equal areas in equal times, and the harmony of periods."""
import math, random
from common import *
c = C(WH)
INK = mix(K, B, 0.25); ROSE = mix(R, WH, 0.55); PALEY = mix(Y, WH, 0.25)
for m, w in ((6, 1.6), (10, 0.6)): c.line([(m, m), (400 - m, m), (400 - m, 600 - m), (m, 600 - m), (m, m)], INK, w)
c.text(200, 24, "ASTRONOMIA NOVA", 14, INK, SERB, spacing=3)
c.text(200, 39, "the motion of the star Mars  ·  MDCIX", 9.5, R, SER)
# ---- the great figure
CX, CY, A, E = 200, 218, 138, 0.5
Bm = A * math.sqrt(1 - E * E); FX = CX - A * E                       # sun at the left focus
def pos(M):
    Ea = M
    for _ in range(30): Ea = M + E * math.sin(Ea)
    return (CX - A * math.cos(Ea), CY - Bm * math.sin(Ea)), Ea       # perihelion on the left
# zodiac ring
for r, w in ((A + 8, 0.6), (A + 15, 0.6), (A + 31, 1.2)): c.line([(CX + r * math.cos(a), CY + r * math.sin(a)) for a in [i * 6.2832 / 180 for i in range(181)]], INK, w)
for d in range(0, 360, 2):
    a = math.radians(d); r1 = A + 15 if d % 10 == 0 else A + 12 if d % 5 == 0 else A + 10.5
    c.line([(CX + (A + 8) * math.cos(a), CY + (A + 8) * math.sin(a)), (CX + r1 * math.cos(a), CY + r1 * math.sin(a))], INK, 0.45)
for k in range(12):
    a = -math.radians(k * 30 + 15); a0 = -math.radians(k * 30)
    c.line([(CX + (A + 15) * math.cos(a0), CY + (A + 15) * math.sin(a0)), (CX + (A + 31) * math.cos(a0), CY + (A + 31) * math.sin(a0))], INK, 0.6)
    c.text(CX + (A + 23) * math.cos(a), CY + (A + 23) * math.sin(a), chr(0x2648 + k), 11.5, R if k % 3 == 0 else INK, SAN)
# the eccentric circle, dotted — what everyone before him assumed
for i in range(120):
    a = i * 6.2832 / 120; c.circ(CX + A * math.cos(a), CY + A * math.sin(a), 0.7, B)
# twelve equal times -> twelve equal areas
N = 12; P = [pos(2 * math.pi * k / N) for k in range(N + 1)]
for k in range(N):
    E0, E1 = P[k][1], P[k + 1][1]
    arc = [(CX - A * math.cos(E0 + (E1 - E0) * i / 24), CY - Bm * math.sin(E0 + (E1 - E0) * i / 24)) for i in range(25)]
    c.poly([(FX, CY)] + arc, PALEY if k % 2 == 0 else WH)
    if k % 2:                                                          # the white ones are hatched
        for i in range(1, 24, 2): c.line([(FX + (arc[i][0] - FX) * 0.16, CY + (arc[i][1] - CY) * 0.16), arc[i]], ROSE, 0.5)
    else:
        for q in (0.35, 0.6, 0.82):
            c.line([(FX + (p[0] - FX) * q, CY + (p[1] - CY) * q) for p in arc], mix(Y, R, 0.35), 0.45)
for k in range(N): c.line([(FX, CY), P[k][0]], INK, 0.7)
c.line([(CX - A * math.cos(t), CY - Bm * math.sin(t)) for t in [i * 6.2832 / 200 for i in range(201)]], K, 1.8)
c.line([(CX - A - 6, CY), (CX + A + 6, CY)], INK, 0.5); c.line([(CX, CY - Bm), (CX, CY + Bm)], B, 0.5)
ROM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
for k in range(N):
    (x, y), _ = P[k]; d = math.hypot(x - CX, y - CY) or 1
    c.circ(x, y, 3.6, R, K, 0.7); c.circ(x - 1, y - 1.1, 1.0, WH)
    ux, uy = (x - CX) / d, (y - CY) / d
    c.text(x - ux * 13 + (9 if k == 0 else 0), y - uy * 12 + (-9 if k in (0, 6) else 0), ROM[k], 9, INK, SERB)
# the Sun at one focus, nothing at the other
for k in range(24):
    a = k * math.pi / 12; L = 21 if k % 2 == 0 else 15
    c.poly([(FX + 9 * math.cos(a - 0.12), CY + 9 * math.sin(a - 0.12)), (FX + L * math.cos(a), CY + L * math.sin(a)), (FX + 9 * math.cos(a + 0.12), CY + 9 * math.sin(a + 0.12))], Y if k % 2 == 0 else ORG, K, 0.4)
c.circ(FX, CY, 10.5, Y, K, 0.8); c.circ(FX - 3.4, CY - 2, 1.1, K); c.circ(FX + 3.4, CY - 2, 1.1, K)
c.line([(FX - 4, CY + 3), (FX, CY + 5.2), (FX + 4, CY + 3)], K, 0.7); c.line([(FX, CY - 1), (FX - 1, CY + 2), (FX + 1, CY + 2)], K, 0.5)
F2 = CX + A * E
c.line([(F2 - 4, CY - 4), (F2 + 4, CY + 4)], INK, 0.9); c.line([(F2 - 4, CY + 4), (F2 + 4, CY - 4)], INK, 0.9); c.circ(F2, CY, 5.5, None, INK, 0.5)
c.text(F2, CY + 14, "empty focus", 9, INK, SER); c.text(FX + 6, CY + 30, "SOL", 9.5, R, SERB)
c.text(CX + 4, CY - Bm + 12, "aphelion: slowest  →", 9, B, SAN, anchor="lm") if False else None
c.text(CX + 56, CY - 62, "slow, far", 9, B, SER); c.text(CX - 94, CY - 78, "swift,", 9, B, SER); c.text(CX - 94, CY - 67, "near", 9, B, SER)
c.text(CX, CY + A + 44, "EQUAL AREAS IN EQUAL TIMES", 9.5, INK, SERB, spacing=1.6)
# ---- lower left: the third law, six planets on one line
PL = [("☿", 0.387, 0.241, GREY), ("♀", 0.723, 0.615, ORG), ("♁", 1.0, 1.0, B), ("♂", 1.524, 1.881, R), ("♃", 5.203, 11.86, mix(ORG, BRN, 0.4)), ("♄", 9.537, 29.46, mix(Y, BRN, 0.4))]
X0, Y0, GW, GH = 34, 566, 150, 132
gx = lambda a: X0 + GW * (math.log10(a) + 0.6) / 1.8; gy = lambda T: Y0 - GH * (math.log10(T) + 0.9) / 2.6
c.poly([(X0, Y0), (X0 + GW, Y0), (X0 + GW, Y0 - GH), (X0, Y0 - GH)], WH, INK, 0.8)
for v in (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40):
    if 0.26 < v < 15: c.line([(gx(v), Y0), (gx(v), Y0 - GH)], ICE if v not in (1, 10) else B, 0.4 if v not in (1, 10) else 0.7)
    if 0.13 < v < 50: c.line([(X0, gy(v)), (X0 + GW, gy(v))], ICE if v not in (1, 10) else B, 0.4 if v not in (1, 10) else 0.7)
c.line([(gx(0.3), gy(0.3 ** 1.5)), (gx(13), gy(13 ** 1.5))], R, 1.2)
for i, (sym, a, T, col) in enumerate(PL):
    c.circ(gx(a), gy(T), 3.4, col, K, 0.7); c.text(gx(a) + (-9 if i > 1 else 9), gy(T) + (-7 if i > 1 else 6), sym, 11.5, INK, SAN)
c.text(X0 + GW / 2, Y0 - GH - 8, "T² = a³   (1619)", 9.5, INK, SERB)
c.text(X0 + GW - 4, Y0 - 7, "distance  →", 9, INK, SER, anchor="rm")
# ---- lower right: the four inner orbits to scale, each an ellipse about the Sun
OX, OY, SC = 296, 502, 40
c.circ(OX, OY, 70, WH, INK, 0.8); c.circ(OX, OY, 66, None, INK, 0.4)
for sym, a, e, peri, col, M in (("☿", 0.387, 0.206, 77, GREY, 1.0), ("♀", 0.723, 0.007, 131, ORG, 3.9), ("♁", 1.0, 0.017, 103, B, 5.6), ("♂", 1.524, 0.093, 336, R, 2.4)):
    w = math.radians(peri); b = a * math.sqrt(1 - e * e)
    def at(Ea): 
        u, v = a * (math.cos(Ea) - e), b * math.sin(Ea)
        return (OX + SC * (u * math.cos(w) - v * math.sin(w)), OY - SC * (u * math.sin(w) + v * math.cos(w)))
    c.line([at(i * 6.2832 / 90) for i in range(91)], col, 1.1)
    c.line([(OX, OY), at(0)], col, 0.4)                                # line to perihelion
    px, py = at(M); c.circ(px, py, 3.2, col, K, 0.6); c.text(px + 8, py - 6, sym, 10.5, INK, SAN)
for k in range(12): a = k * math.pi / 6; c.line([(OX + 3 * math.cos(a), OY + 3 * math.sin(a)), (OX + 6.5 * math.cos(a), OY + 6.5 * math.sin(a))], ORG, 0.8)
c.circ(OX, OY, 3.6, Y, K, 0.6)
c.text(OX, OY - 78, "the inner orbits, to scale", 9, INK, SER)
# corner ornaments and the day's snowflake
for x, y in ((22, 22), (378, 22), (22, 578), (378, 578)):
    for k in range(8): a = k * math.pi / 4; c.line([(x, y), (x + 6 * math.cos(a), y + 6 * math.sin(a))], INK, 0.6)
    c.circ(x, y, 2, R, INK, 0.5)
crystal(c, 364, 70, 14, 7, mix(Y, R, 0.25), Y, Y)
crystal(c, 36, 70, 9, 3, B); crystal(c, 364, 372, 9, 5, B); crystal(c, 36, 372, 12, 9, B)
c.save()
