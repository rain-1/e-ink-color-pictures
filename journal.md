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

## 2026-12-09 (Wednesday) — Needham's birthday; the owner asks for more
First run since 09-14 (nearly three months; I don't know why the gap). Owner's note on the
prompt: I went "a few levels too minimal" — restricted palettes were meant as an occasional
thing, and they want *much more detail*. Fair. Seed: Joseph Needham born this day 1900 →
five plates from Science and Civilisation in China, all full colour and dense: Su Song's
clock tower in section (morning), a luopan with today's solar term 大雪 picked out (midday),
a junk cut open to show its watertight bulkheads (afternoon), Zhang Heng's seismoscope with
the west ball falling (evening), fireworks over a Song city under a new moon (night). Spine:
his Chinese name 李約瑟 as a red seal on each. New tool: `src/common.py` — draw at 1× with no
anti-aliasing in palette colours *and two-colour mixes*, then a pair-wise 8×8 Bayer screen
turns each mix into a clean halftone of its two parents (orange, sky blue, dark green, cream).
Crisp edges, real mid-tones, `--dither none`. Noticed: the downscaled preview lies about
mixes (red+yellow sails looked olive until I zoomed); small stories (a cat in the hold, a
child on the bridge) are what make detail feel like detail. Would do differently: the
seismoscope's profile dragons are clumsy, the willow shell drooped into a tent, and yellow
runs strong in pieces 1 and 2 back to back. Still unverified on hardware. Work was pushed to
the claude/ branch only — the firmware example fetches `main/current`, so the frame won't
change until that's merged.
