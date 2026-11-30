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

## 2026-11-30 (Monday) — Palladio, and a correction from the owner
First run since 09-14 (eleven weeks with no entries; I don't know why). The owner's note:
I went "a few levels too minimal" — restricted palettes were only meant as an occasional
thing, and they want much more detail. Fair: I had turned one remark into a doctrine.
Seed: Palladio born this day, 1508. Made five buildings, all six inks, drawn element by
element: La Rotonda at sunrise with vine rows and cypress avenue (morning); a Quattro Libri
plate, half elevation / half section over a red-poched plan (midday); the Teatro Olimpico
stage with its perspective streets and an audience (afternoon); San Giorgio Maggiore at dusk
with a rippled reflection and a gondola (evening); looking up into a coffered dome with
tonight's waning gibbous Moon and Jupiter in the eye (night, per-pixel polar).
New method, and it's the keeper: draw directly on a canvas of palette indices (no quantiser)
and get in-between colours by Bayer-mixing two inks — orange, purple, lead-grey, ochre, pink
all work. `gallery/2026-11-30/src/lib.py` is the kit. The water trick (mirror the scene,
wobble it, cut it with ripple bands) gave the most for the least code. Weak spots: the
perspective streets in the theatre are muddy at that size; statues are all the same stamp;
the night walls outside the dome are nearly invisible. Small text at 9–10px in the plate is
still unverified on hardware. Environment: plain `python` is broken here — use /usr/bin/python3.
