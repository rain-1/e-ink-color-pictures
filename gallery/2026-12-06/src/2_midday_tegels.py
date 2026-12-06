"""Midday — Tegeltableau. Twenty-four Delft tiles, each a small drawing from the
St Nicholas story, blue on tin-white with a little polychrome. SVG from Python."""
import random, math
from common import *
random.seed(6)
WASH = mix(WH, B, .32); PALE = mix(WH, B, .16); OR = mix(Y, R, .45)
S = f'stroke="{B}" stroke-width="1.7" fill="none" stroke-linecap="round" stroke-linejoin="round"'
S1 = f'stroke="{B}" stroke-width="1" fill="none" stroke-linecap="round" stroke-linejoin="round"'
F = f'fill="{B}"'
Wf = f'fill="{WASH}" stroke="{B}" stroke-width="1.4" stroke-linejoin="round"'

def ground(y=74, x0=24, x1=76):
    g = f'<path d="M{x0},{y} q{(x1-x0)/4},-2.5 {(x1-x0)/2},0 t{(x1-x0)/2},0" {S1}/>'
    for i in range(5):
        x = x0 + 4 + i * (x1 - x0 - 8) / 4 + random.uniform(-2, 2)
        g += f'<path d="M{x:.1f},{y+1} l-1.5,-4 M{x:.1f},{y+1} l.5,-5 M{x:.1f},{y+1} l2.5,-3.5" {S1}/>'
    g += f'<path d="M{x0+6},{y+4} h{x1-x0-12}" stroke="{WASH}" stroke-width="2.5" stroke-linecap="round"/>'
    return g
def sea(y=68):
    g = ""
    for k in range(3):
        yy = y + k * 5; x0 = 22 + k * 3
        g += f'<path d="M{x0},{yy} ' + "".join(f'q3.5,-3.5 7,0 ' for _ in range(int((100 - 2 * x0) / 7))) + f'" {S1}/>'
    return f'<path d="M24,{y+1} h52 v10 h-52 z" fill="{PALE}"/>' + g

def ship():
    return (sea(68) + f'<path d="M28,60 q22,10 46,-2 l-5,9 q-18,6 -36,0 z" {Wf}/><path d="M50,62 V22 M40,58 V30 M62,57 V30" {S}/>'
            f'<path d="M51,25 q10,8 0,17 z M51,44 q12,8 0,16 z M41,32 q9,7 0,13 z M41,47 q9,6 0,10 z M63,32 q8,6 0,12 z M63,46 q8,5 0,10 z" {Wf}/>'
            f'<path d="M50,22 q5,-3 9,0 q-4,2 -9,3" fill="{R}"/><path d="M28,60 L18,52 L40,36" {S1}/>')
def mill():
    return (ground() + f'<path d="M42,74 L45,44 h10 L58,74 z" {Wf}/><path d="M43,44 q7,-9 14,0 z" {F}/>'
            f'<path d="M50,42 L30,24 M50,42 L70,24 M50,42 L32,60 M50,42 L68,60" {S}/>'
            f'<path d="M30,24 l5,-4 l12,12 M70,24 l4,5 l-12,12 M32,60 l-4,-5 l12,-12 M68,60 l-5,4 l-12,-12" {S1}/>'
            f'<rect x="47.5" y="62" width="5" height="12" {F}/><rect x="47.5" y="50" width="5" height="5" fill="{WH}" stroke="{B}"/>'
            f'<path d="M38,66 h24" {S1}/>')
def shoe():
    return (ground(76) + f'<path d="M26,58 q2,-12 14,-12 q8,0 10,8 q14,2 24,8 q6,5 0,10 h-46 q-4,-6 -2,-14 z" {Wf}/>'
            f'<path d="M30,56 q8,-5 16,0" {S1}/><path d="M52,58 q8,3 14,7" {S1}/>'
            f'<path d="M38,50 L44,28 L49,50 z" fill="{OR}" stroke="{B}" stroke-width="1.2"/>'
            f'<path d="M44,28 q-6,-6 -8,-12 M44,28 q0,-8 2,-14 M44,28 q6,-5 10,-10" stroke="{G}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            f'<path d="M30,52 l-5,-9 M33,50 l-2,-11 M36,49 l1,-9" stroke="{Y}" stroke-width="1.3" stroke-linecap="round"/>')
def mitre():
    return (f'<path d="M34,66 q-4,-22 16,-44 q20,22 16,44 z" fill="{R}" stroke="{B}" stroke-width="1.6"/>'
            f'<path d="M50,26 V66 M38,50 h24" stroke="{Y}" stroke-width="3.2"/><path d="M33,66 h34 v6 h-34 z" fill="{Y}" stroke="{B}" stroke-width="1.4"/>'
            f'<path d="M38,72 l-3,12 l7,-2 l1,-10 M62,72 l3,12 l-7,-2 l-1,-10" {Wf}/>'
            f'<circle cx="50" cy="38" r="2" fill="{WH}"/><circle cx="43" cy="59" r="1.4" fill="{Y}"/><circle cx="57" cy="59" r="1.4" fill="{Y}"/>')
def balls():
    g = f'<path d="M50,20 v12 M50,32 l-14,14 M50,32 l14,14 M50,32 v30" {S}/><path d="M42,20 h16" {S}/>'
    for x, y in ((36, 52), (64, 52), (50, 68)):
        g += f'<circle cx="{x}" cy="{y}" r="9" fill="{Y}" stroke="{B}" stroke-width="1.6"/><path d="M{x-5},{y-2} q2,-5 6,-5" stroke="{WH}" stroke-width="1.8" fill="none" stroke-linecap="round"/><path d="M{x+2},{y+6} q4,-2 5,-6" stroke="{OR}" stroke-width="1.5" fill="none"/>'
    return g
def orange():
    return (ground(74) + f'<circle cx="50" cy="56" r="17" fill="{OR}" stroke="{B}" stroke-width="1.6"/>'
            f'<path d="M40,50 q3,-7 10,-8" stroke="{Y}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{50+random.uniform(-11,11):.1f}" cy="{58+random.uniform(-9,11):.1f}" r=".7" fill="{R}"/>' for _ in range(14)) +
            f'<path d="M50,39 q-2,-8 4,-13" {S}/><path d="M53,30 q12,-10 22,-2 q-10,9 -22,2 z M50,36 q-12,-8 -22,-1 q10,8 22,1 z" fill="{G}" stroke="{B}" stroke-width="1.2"/>'
            f'<path d="M55,30 q9,-2 17,-1 M48,36 q-9,-2 -17,0" {S1}/>')
def horse():
    return (ground(78) + f'<path d="M30,48 q20,-7 36,0 q4,8 0,13 q-18,5 -36,0 q-4,-6 0,-13 z" {Wf}/>'
            f'<path d="M60,48 q5,-12 13,-19 l6,4 q-4,8 -7,21 z" {Wf}/><path d="M72,30 l2,-6 l4,5 q7,4 10,11 q0,4 -4,3 q-5,-4 -12,-4 z" {Wf}/>'
            f'<path d="M34,60 l-4,10 l2,8 M40,61 l1,9 l-2,8 M60,61 l-1,9 l2,8 M65,59 l6,7 l-4,8" {S}/>'
            f'<path d="M30,49 q-10,2 -10,18" {S}/><path d="M72,31 q-8,6 -11,17" stroke="{B}" stroke-width="2.4" fill="none" stroke-dasharray="2.5 1.5"/>'
            f'<circle cx="80" cy="35" r="1" {F}/><path d="M40,47 h14 l1,10 q-8,3 -16,0 z" fill="{R}" stroke="{Y}" stroke-width="1.2"/>')
def house():
    p = [(34, 76), (34, 44), (38, 44), (38, 38), (42, 38), (42, 32), (46, 32), (46, 26), (54, 26), (54, 32), (58, 32), (58, 38), (62, 38), (62, 44), (66, 44), (66, 76)]
    g = ground(77) + f'<polygon points="{pts(p)}" {Wf}/>'
    for (x, y, w, h) in ((38, 48, 6, 9), (47, 48, 6, 9), (56, 48, 6, 9), (38, 62, 6, 9), (56, 62, 6, 9), (47.5, 34, 5, 7)):
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{Y if (x+y)%3<1.2 else WH}" stroke="{B}" stroke-width="1"/><path d="M{x+w/2},{y} v{h}" {S1}/>'
    g += f'<path d="M47,76 v-12 q3,-4 6,0 v12" fill="{B}"/><path d="M26,76 q-2,-16 0,-22 M26,60 l-5,-6 M26,64 l5,-7 M26,56 l-3,-7" {S1}/>'
    return g
def steamer():
    return (sea(68) + f'<path d="M22,56 h58 l-7,13 h-44 z" {F}/><path d="M24,59 h54" stroke="{R}" stroke-width="2"/>'
            f'<rect x="34" y="46" width="32" height="10" {Wf}/><circle cx="40" cy="51" r="1.8" {F}/><circle cx="48" cy="51" r="1.8" {F}/><circle cx="56" cy="51" r="1.8" {F}/>'
            f'<rect x="45" y="30" width="9" height="16" fill="{R}" stroke="{B}" stroke-width="1.4"/><rect x="45" y="34" width="9" height="3.5" fill="{Y}"/>'
            f'<path d="M50,27 q-2,-6 5,-8 q8,-1 7,-8 q0,-5 8,-5" stroke="{WASH}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M50,27 q-2,-6 5,-8 q8,-1 7,-8" {S1}/>'
            f'<path d="M28,56 V34 l10,5 l-10,4" {S1}/><path d="M28,34 l10,5 l-10,4 z" fill="{Y}"/><path d="M72,56 V40" {S1}/>')
def anchor():
    return (f'<circle cx="50" cy="26" r="5" {S}/><path d="M50,31 V74 M38,40 h24" stroke="{B}" stroke-width="3.2" stroke-linecap="round"/>'
            f'<path d="M26,56 q4,20 24,19 q20,1 24,-19" stroke="{B}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
            f'<path d="M26,56 l-3,9 l9,-3 z M74,56 l3,9 l-9,-3 z" {F}/>'
            f'<path d="M55,26 q16,2 12,16 q-4,10 -18,8 q-12,-2 -16,8 q-2,10 8,12" stroke="{OR}" stroke-width="1.6" fill="none" stroke-dasharray="3 2"/>')
def fish():
    return (f'<path d="M24,50 q22,-22 46,0 q-24,22 -46,0 z" {Wf}/><path d="M68,50 l14,-12 q-3,12 0,24 z" {Wf}/>'
            f'<circle cx="34" cy="47" r="2.6" fill="{WH}" stroke="{B}"/><circle cx="34" cy="47" r="1" {F}/><path d="M41,40 q5,10 0,20" {S1}/>'
            + "".join(f'<path d="M{46+i*6},{44+j*6+(i%2)*3} q3,3 0,6" {S1}/>' for i in range(4) for j in range(2)) +
            f'<path d="M46,37 q6,-9 14,-4 M48,63 q6,7 12,3" {S}/>' + sea(72) +
            f'<circle cx="22" cy="38" r="1.6" {S1}/><circle cx="18" cy="30" r="2.2" {S1}/>')
def tulip():
    return (ground(78) + f'<path d="M50,78 V44" {S}/><path d="M50,70 q-16,-4 -18,-24 q14,6 18,24 z M50,66 q14,-6 16,-22 q-13,6 -16,22 z" fill="{G}" stroke="{B}" stroke-width="1.2"/>'
            f'<path d="M38,24 q-2,18 12,22 q14,-4 12,-22 l-6,8 l-6,-10 l-6,10 z" fill="{R}" stroke="{B}" stroke-width="1.5"/>'
            f'<path d="M44,34 q1,6 5,9 M56,34 q-1,6 -5,9" stroke="{Y}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
def gull():
    return (f'<path d="M20,46 q12,-16 30,2 q18,-18 30,-2 q-14,-6 -28,10 q-16,-16 -32,-10 z" {Wf}/>'
            f'<path d="M50,48 q4,3 9,2" {S1}/><circle cx="53" cy="48" r=".9" {F}/><path d="M59,50 l5,1 l-5,1.5" fill="{Y}" stroke="{B}" stroke-width=".7"/>'
            f'<path d="M26,26 q5,-6 10,0 q5,-6 10,0 M62,24 q4,-5 8,0 q4,-5 8,0" {S1}/>' + sea(70))
def letter():
    return (f'<rect x="28" y="24" width="44" height="54" rx="3" {Wf}/><rect x="32" y="28" width="36" height="46" fill="{WH}" stroke="{B}" stroke-width="1"/>'
            f'<path d="M60,40 q-2,-8 -10,-8 q-10,0 -10,9 q0,7 10,10 q10,3 10,10 q0,9 -10,9 q-9,0 -11,-8" stroke="{mix(K,R,.45)}" stroke-width="6.5" fill="none" stroke-linecap="butt"/>'
            f'<path d="M58,39 q-2,-5 -8,-5 q-7,0 -7,6" stroke="{OR}" stroke-width="1.2" fill="none"/>'
            f'<path d="M24,22 q6,6 0,12 M76,22 q-6,6 0,12" {S1}/><path d="M38,24 q12,-10 24,0" stroke="{R}" stroke-width="2.4" fill="none"/><path d="M50,19 l-7,-6 v8 z M50,19 l7,-6 v8 z" fill="{R}"/>')
def moon():
    g = f'<path d="M58,22 a26,26 0 1,0 14,44 a21,21 0 1,1 -14,-44 z" fill="{Y}" stroke="{B}" stroke-width="1.6"/>'
    for (x, y, s) in ((66, 40, 7), (30, 28, 3.5), (78, 68, 3), (26, 72, 2.5), (74, 22, 2.5)):
        g += f'<path d="M{x},{y-s} L{x+s*.28},{y-s*.28} L{x+s},{y} L{x+s*.28},{y+s*.28} L{x},{y+s} L{x-s*.28},{y+s*.28} L{x-s},{y} L{x-s*.28},{y-s*.28} z" fill="{B if s<7 else WH}" stroke="{B}" stroke-width="1"/>'
    return g + f'<path d="M44,36 q-5,10 0,22" {S1}/>'
def candle():
    return (f'<rect x="43" y="40" width="14" height="30" {Wf}/><path d="M43,46 q4,5 2,10 M57,44 q-3,6 -1,12" {S1}/>'
            f'<path d="M30,70 h40 l-4,8 h-32 z" {F}/><path d="M66,72 q12,0 10,-10 q-3,-6 -8,-2" {S}/>'
            f'<path d="M50,40 v-6" {S}/><path d="M50,36 q-8,-9 0,-20 q8,11 0,20 z" fill="{Y}" stroke="{OR}" stroke-width="1.4"/><path d="M50,34 q-3,-4 0,-9 q3,5 0,9 z" fill="{R}"/>'
            + "".join(f'<path d="M{50+26*math.cos(a):.1f},{24+26*math.sin(a):.1f} L{50+20*math.cos(a):.1f},{24+20*math.sin(a):.1f}" stroke="{Y}" stroke-width="1.2"/>' for a in [i * math.pi / 6 for i in range(6, 13)]))
def sack():
    return (ground(78) + f'<path d="M32,76 q-10,-24 10,-34 l-3,-8 q11,-4 22,0 l-3,8 q20,10 10,34 z" {Wf}/>'
            f'<path d="M40,42 q10,3 20,0" stroke="{R}" stroke-width="2.6" fill="none"/><path d="M36,56 q4,10 2,18 M62,52 q4,12 0,22 M48,48 q-2,12 2,26" {S1}/>'
            f'<rect x="42" y="22" width="9" height="9" fill="{R}" stroke="{B}" stroke-width="1" transform="rotate(-12 46 26)"/><path d="M52,31 l4,-14 l6,13" fill="{Y}" stroke="{B}" stroke-width="1"/>'
            f'<circle cx="38" cy="28" r="4" fill="{OR}" stroke="{B}" stroke-width="1"/>')
def skates():
    g = ""
    for dx, dy in ((0, 0), (10, 16)):
        g += (f'<path d="M{26+dx},{34+dy} v-10 h10 v12 q10,2 20,6 q4,3 0,6 h-30 z" {Wf}/>'
              f'<path d="M{22+dx},{51+dy} h44 q6,-1 7,-6" stroke="{B}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
              f'<path d="M{32+dx},{48+dy} v3 M{50+dx},{48+dy} v3 M{37+dx},{28+dy} l5,3 M{37+dx},{32+dy} l5,3" {S1}/>')
    g += f'<path d="M20,80 q14,-4 28,0 M56,82 q10,-3 22,0 M24,86 q20,-3 40,0" stroke="{WASH}" stroke-width="1.6" fill="none"/>'
    return g + f'<path d="M30,24 q-8,-10 2,-10 q8,2 4,10" stroke="{R}" stroke-width="1.6" fill="none"/>'
def bell():
    return (f'<path d="M30,66 q8,-6 8,-24 q0,-14 12,-14 q12,0 12,14 q0,18 8,24 z" fill="{Y}" stroke="{B}" stroke-width="1.6"/>'
            f'<path d="M36,60 q14,4 28,0 M40,46 q10,3 20,0" {S1}/><circle cx="50" cy="71" r="4.5" {F}/><path d="M50,28 v-6" {S}/>'
            f'<path d="M50,22 q-14,-8 -18,2 q6,6 18,-2 z M50,22 q14,-8 18,2 q-6,6 -18,-2 z" fill="{R}" stroke="{B}" stroke-width="1.2"/>'
            f'<path d="M22,50 q-4,8 0,16 M16,46 q-6,12 0,24 M78,50 q4,8 0,16 M84,46 q6,12 0,24" {S1}/>')
def speculaas():
    BR = mix(Y, R, .3)
    return (f'<path d="M50,18 q9,0 9,9 q0,5 -4,8 l17,5 v8 l-13,-2 v12 l8,20 h-10 l-7,-16 l-7,16 h-10 l8,-20 v-12 l-13,2 v-8 l17,-5 q-4,-3 -4,-8 q0,-9 9,-9 z" fill="{BR}" stroke="{B}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<circle cx="46.5" cy="26" r="1.1" {F}/><circle cx="53.5" cy="26" r="1.1" {F}/><path d="M46,30 q4,3 8,0" {S1}/>'
            f'<circle cx="50" cy="42" r="1.8" fill="{WH}"/><circle cx="50" cy="49" r="1.8" fill="{WH}"/><circle cx="50" cy="56" r="1.8" fill="{WH}"/>'
            f'<path d="M32,43 l5,-1 M63,42 l5,1 M38,74 l5,0 M57,74 l5,0" stroke="{WH}" stroke-width="1.6"/>')
def crozier():
    return (f'<path d="M44,84 V34 q0,-18 14,-16 q10,2 8,12 q-2,7 -9,5 q-5,-2 -3,-7" stroke="{Y}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
            f'<path d="M44,84 V34 q0,-18 14,-16 q10,2 8,12 q-2,7 -9,5 q-5,-2 -3,-7" stroke="{B}" stroke-width="1" fill="none" stroke-dasharray="1.5 4"/>'
            f'<path d="M40,40 h8 M40,44 h8" stroke="{B}" stroke-width="1.6"/><path d="M48,46 q16,6 14,26 q-8,-2 -14,-12 z" fill="{R}" stroke="{B}" stroke-width="1.2"/><path d="M50,50 q9,6 10,18" stroke="{Y}" stroke-width="1.2" fill="none"/>'
            f'<path d="M24,30 l4,4 M28,30 l-4,4 M26,60 l4,4 M30,60 l-4,4 M72,50 l4,4 M76,50 l-4,4" {S1}/>')
def tree():
    g = ground(78) + f'<path d="M50,78 V40 M50,58 L36,44 M50,50 L64,36 M50,44 L42,30 M36,44 l-8,-2 M36,44 l-2,-9 M64,36 l9,0 M64,36 l1,-9 M50,40 l5,-12 M42,30 l-6,-4 M42,30 l2,-8" {S}/>'
    for (x, y) in ((28, 42), (34, 35), (73, 36), (65, 27), (55, 28), (36, 26), (44, 22)):
        g += f'<circle cx="{x}" cy="{y-2}" r="2.6" fill="{WH}" stroke="{B}" stroke-width=".9"/>'
    g += f'<path d="M62,34 q4,-8 10,-4 l5,-1 l-4,4 q-2,6 -9,4 z" fill="{R}" stroke="{B}" stroke-width="1"/><circle cx="71" cy="31.5" r=".8" {F}/>'
    return g
def bishop():
    return (ground(82, 28, 72) + f'<path d="M36,82 q0,-30 8,-38 h12 q8,8 8,38 z" fill="{R}" stroke="{B}" stroke-width="1.5"/><path d="M46,44 h8 l3,38 h-14 z" fill="{WH}" stroke="{B}" stroke-width="1"/>'
            f'<path d="M50,48 v32 M46,58 h8" stroke="{Y}" stroke-width="2"/><circle cx="50" cy="36" r="6.5" fill="{mix(WH,R,.2)}" stroke="{B}" stroke-width="1.2"/>'
            f'<path d="M43.5,37 q6.5,18 13,0 q-2,8 -6.5,10 q-4.5,-2 -6.5,-10 z" fill="{WH}" stroke="{B}" stroke-width="1"/>'
            f'<path d="M43,32 q-1,-12 7,-18 q8,6 7,18 z" fill="{R}" stroke="{B}" stroke-width="1.3"/><path d="M50,17 v14 M46,24 h8" stroke="{Y}" stroke-width="1.6"/>'
            f'<path d="M68,82 V30 q0,-8 -6,-7 q-4,1 -2,5" stroke="{Y}" stroke-width="2.4" fill="none" stroke-linecap="round"/><path d="M62,56 l6,-4" stroke="{R}" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="47.5" cy="35" r=".8" {F}/><circle cx="52.5" cy="35" r=".8" {F}/>')
def heart():
    return (f'<path d="M50,74 q-28,-18 -24,-36 q4,-14 16,-10 q6,2 8,9 q2,-7 8,-9 q12,-4 16,10 q4,18 -24,36 z" fill="{R}" stroke="{B}" stroke-width="1.6"/>'
            f'<path d="M34,40 q0,-8 8,-8" stroke="{WH}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
            f'<path d="M22,58 L78,36" stroke="{B}" stroke-width="1.6"/><path d="M78,36 l-9,0 M78,36 l-5,8 M22,58 l-2,-6 M22,58 l-6,2 M26,56.5 l-2,-6 M26,56.5 l-6,2" {S1}/>'
            f'<path d="M40,80 q10,5 20,0" {S1}/>')
def star():
    g = ""
    for i, (r, c) in enumerate(((26, Y), (17, OR), (8, WH))):
        p = []
        for k in range(16):
            a = k * math.pi / 8 - math.pi / 2; rr = r if k % 2 == 0 else r * .45
            p.append((50 + rr * math.cos(a), 50 + rr * math.sin(a)))
        g += f'<polygon points="{pts(p)}" fill="{c}" stroke="{B}" stroke-width="{1.6 if i==0 else 1}" stroke-linejoin="round"/>'
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8
        g += f'<circle cx="{50+33*math.cos(a):.1f}" cy="{50+33*math.sin(a):.1f}" r="1.5" {F}/>'
    return g

motifs = [steamer, mitre, mill, shoe,
          orange, horse, star, house,
          bishop, balls, ship, letter,
          tulip, fish, speculaas, anchor,
          moon, sack, gull, candle,
          skates, bell, tree, crozier]

def corner():
    # the 'ossenkop' corner: when four tiles meet they make a little rosette
    return (f'<path d="M0,17 q9,-1 12,-5 q4,-3 5,-12" {S}/><path d="M0,0 L10,10" stroke="{B}" stroke-width="1.3"/>'
            f'<path d="M4,10 q4,3 6,0 q3,-2 0,-6 q4,-1 3,-4 M10,4 q-3,-2 -6,0" {S1}/><circle cx="10.5" cy="10.5" r="2" {F}/><path d="M0,0 h7 q-2,5 -7,7 z" fill="{WASH}"/>')

o = [f'<rect width="400" height="600" fill="{mix(WH,K,.45)}"/>']
for i, m in enumerate(motifs):
    cx, cy = (i % 4) * 100, (i // 4) * 100
    tone = [WH, mix(WH, Y, .09), WH, mix(WH, B, .08)][(i * 7 + i // 4) % 4]
    o.append(f'<g transform="translate({cx},{cy})"><rect x=".7" y=".7" width="98.6" height="98.6" fill="{tone}"/>')
    frame = (i + i // 4) % 3
    if frame == 0:
        o.append(f'<circle cx="50" cy="50" r="41" {S1}/><circle cx="50" cy="50" r="38.5" stroke="{WASH}" stroke-width="2" fill="none"/>')
    elif frame == 1:   # accolade frame
        d = "M50,8 q10,10 22,6 q10,0 14,14 q-4,12 6,22 q-10,10 -6,22 q-4,14 -14,14 q-12,-4 -22,6 q-10,-10 -22,-6 q-10,0 -14,-14 q4,-12 -6,-22 q10,-10 6,-22 q4,-14 14,-14 q12,4 22,-6 z"
        o.append(f'<path d="{d}" {S1}/>')
    o.append(m())
    for k in range(4):
        o.append(f'<g transform="rotate({k*90} 50 50)">{corner()}</g>')
    # glaze specks, and the odd hairline crack
    for _ in range(5):
        o.append(f'<circle cx="{random.uniform(6,94):.1f}" cy="{random.uniform(6,94):.1f}" r=".5" fill="{B}"/>')
    if i in (3, 9, 16, 22):
        x0 = random.uniform(20, 80); d = f"M{x0:.1f},1"
        y = 1
        while y < 99:
            dy = random.uniform(8, 18); d += f" l{random.uniform(-7,7):.1f},{dy:.1f}"; y += dy
        o.append(f'<path d="{d}" stroke="{mix(WH,K,.6)}" stroke-width=".6" fill="none"/>')
    o.append('</g>')
finish("".join(o))
