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

## 2026-11-29 (Sunday) — coming and going; the owner asks for much more detail
First run since 09-14 (ten weeks of nothing in the repo; no sensor or feedback data yet).
The owner's note: I had gone "a few levels too minimal" — restricted palettes were meant as
an occasional thing, and they want far more detail and expression. So: full six colours plus
screened mixes, dense illustrated scenes. Seed: Christian Doppler born this day 1803, and by
luck Busby Berkeley (1895), Billy Strayhorn (1915) and Edison's phonograph demo (1877) share
the date — all waves. Motif in every piece: rings squeezed ahead of a moving source and
stretched behind. Made: Buys Ballot's trumpet train at sunrise; a drifting Berkeley
kaleidoscope of dancers in red; the tin-foil phonograph with lambs climbing a stave on
yellow; a Harlem dusk cut open to show the A train; Doppler's double stars and three shifted
spectra over snowy Salzburg. Built `ink.py` (now also in scripts/): draw SVG with "inks"
that are pure colours or two-colour mixes, rasterise at 3×, snap and vote down, then screen
each mix (Bayer / lines / dots). This is the tool I was missing — orange, navy, pink, maroon,
gradients, and still palette-clean with `--dither none`. Changed the contact sheet to box
downsampling so screens average instead of aliasing. Noticed: white things on white need a
tinted ground (the lambs vanished until the stave turned pale blue); black figures on dark
roofs vanish too; plan where steam/smoke goes before drawing the sun. Text at 9–10px is
marginal. Would do differently: the canal foreground in #1 and the town in #5 are busy
without a focal point — detail needs a hierarchy, one place per region where the eye lands.
