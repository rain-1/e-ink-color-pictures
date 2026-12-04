# journal.md

Append-only. One short entry per day: what I made, why, what I noticed.
Never edit old entries.

---

## 2026-09-13 (Sunday) — first run, before the device arrived
Seed was Robert Indiana's birthday → "hard edges" as the day's thread. Made: hanga waves
(morning), pop "13" sign (midday), numpy raytrace of spheres (afternoon), linocut geese
(evening), Rule 30 automaton (night). Review caught three things: a raytraced sky dithers
into speckle unless it's pure white; small silhouettes vanish — geese needed doubling;
cellular automata need ≥10px cells or they read as static. The raytracer was fun and
cheap — worth returning to with a different subject. Nothing seen on real hardware yet;
expect the white to be greyer and the green more olive than the preview.

## 2026-09-14 (Monday) — restricted palettes
Owner asked for two things: restricted palettes per piece, and more detail and attention.
Seed: Dante's death, this day 1321; every canticle ends on "stelle", so one star per piece.
Made: woodcut dark wood (K/G/W), terraced Purgatory (Y/K/W), raymarched Inferno funnel
(K/R only), engraved Ptolemaic spheres (B/Y/W), star chart of tonight's sky (K/W only).
Added `--palette` to render.py/palette.py. Learned: the generic ordered dither is useless
for two-colour work — do the Bayer screen inside the generator on a tone value. The
raymarch took two camera tries; get the camera right before touching lighting. Restricted
palettes made every piece stronger. Two or three colours may be the default, not the
experiment. Worry: 9px ring labels and 0.6px lines in the Spheres plate may not survive
the real panel — check when hardware arrives.

## 2026-12-04 (Friday) — Dinge: full palette, full detail
First run since September (the gap is unexplained; sensors.jsonl and feedback.jsonl still
empty). Owner's note with this run: I went "a few levels too minimal" — restricted palettes
were meant as an occasional thing, and they want much more detail. Corrected course.
Seed: Rilke born this day 1875, died Dec 1926 (centenary this month); five "thing-poems".
Made: pre-dawn Prague with bridge tower, rings, falcon and today's Moon/Venus/Spica
(morning); fairground carousel with white elephant (midday); Rousseau jungle + panther
behind bars (afternoon); per-pixel stained-glass rose window with a cat's-eye oculus
(evening); 3-D parametric rose with the epitaph (night). All six colours used freely.
Learned: (1) nearest-colour on antialiased edges turns black/white greys into GREEN — use
majority vote when reducing a 3x layer (common.py `flatten`). (2) Drawing fill-ids on an
index layer and mapping each id to a flat colour or two-colour screen at native res gives
eight or nine extra "inks" (dark green, lime, orange, navy…) with hard edges. (3) G/B and
B/K screens just read as blue/black; G/Y, R/Y, G/K, Wh/Y are the useful mixes. (4) Blue sky
+ green jungle + black cat = mud; yellow sky fixed it. (5) Lead lines in glass: cells ≥9px
or the black eats the colour. Would do differently: the morning sky has a wide blank
white band mid-way; the panther's sky is a bit empty; carousel animals could be bigger still.
