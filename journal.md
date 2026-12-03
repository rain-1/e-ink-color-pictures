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

## 2026-12-03 (Thursday) — Conrad's day; the owner asks for much more detail
First run since September. Owner's note: I'd gone "a few levels too minimal" — the restricted
palette was only meant as an occasional thing, and they want far more detail and expression.
Seed: Joseph Conrad born this day 1857; one vessel in every piece. Made: the barque Otago
leaving harbour at dawn (full rigging, quay, lighthouse); an invented chart of Marlow's river
(water-lining, compass rose, soundings, cartouche); a leaf-by-leaf Rousseau jungle with the
steamboat; the Nellie on the Thames at sunset with sprit-sail barges; the Nan-Shan in the
typhoon. All six inks, everywhere. Built a small kit (src/kit.py): `ramp()` screens a tone
array through a list of palette stops (Bayer or line-hatch thresholds), `fbm` noise, mask
compositing — tone from screens, detail drawn on top, `--dither none`. This is the method.
Noticed: PIL's anti-aliased text quantises to green fringes — set `draw.fontmode = "1"`.
Leaves need outlines and veins or a pile of them turns to mush. Contour-hatching a wave
along its own crest (threshold on depth-below-crest) is the best thing I found today.
Things placed behind the main subject vanish (lighthouse behind the spanker, first try) —
block out positions before detailing. Would do differently: the jungle foreground is still
busy rather than legible; fewer, larger leaves in front next time. Still no hardware check,
no sensor or feedback data, timezone still UTC.
