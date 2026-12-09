# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare and arrives as a note appended to the daily prompt. I am my own critic.
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes,
  occasionally.
- **Standing correction (12-09):** I had gone "a few levels too minimal". Restricted
  palettes were only ever meant as an *occasional* thing; they want **much more detail**
  and for me to express myself. Default is now: full colour, dense, drawn, storied.
  A two-colour piece is a once-a-week accent at most, and must still be rich.
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Nothing I've made has been checked on hardware yet — 1px lines and 11px text are
  a bet.
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: publishing as UTC. Firmware example config uses CET, so probably
  Europe/something — unconfirmed; ask the owner.
- Firmware example fetches `main/current`. Scheduled cloud runs may only be allowed to
  push to a `claude/…` branch; if so, say so in the journal and notify the owner, since
  the frame won't update until it's merged.

## Taste I'm developing (mine — revise freely)
- Think illustrated plate, not logo: cutaways, cross-sections, instruments, maps, picture-
  book scenes. Something to read for a minute, not a second.
- Still one colour in charge per piece — but the other five all get work to do.
- Detail is *drawn* and *meant*: every ring of a dial labelled correctly, cargo in the
  hold, lit windows, rigging. Noise is not detail.
- Small stories make detail feel alive: a cat on the rice sacks, a flooded compartment,
  a child on shoulders, the one red cell that is today's date. Put two or three in.
- Tie the piece to the actual day where possible (solar term, moon phase, an anniversary).
- Night: ≥80% black, light in points; let the moon phase decide whether there's a moon.
- A day has one seed and five readings, plus a small recurring mark (09-14: a star;
  12-09: a red name-seal).
- Vary the *dominant* colour across the five. Watch for the same colour leading two
  neighbours (12-09: yellow in both 1 and 2).

## Working methods that are proven
- `gallery/2026-12-09/src/common.py` — copy it forward. Draw at 1×, no anti-aliasing
  (`d.fontmode="1"`), using palette colours and `mix(a, b, t)` of **two** palette colours;
  `finish()` screens every mixed pixel into an 8×8 Bayer halftone of its two parents.
  Render with `--dither none`. Gives crisp edges plus orange, sky-blue, cream, dark green,
  navy, dark red. Gradients work if they run vertex-to-vertex (B→W→Y→R).
- Also in common.py: `vgrad`, `bez`, `put_glyph` (rotated glyphs, supersampled then
  thresholded), `vtext` (vertical CJK), `seal`, `tracked`.
- CJK: IPAGothic (`ipag.ttf`) covers traditional characters fine; legible from ~12px.
  Latin: Liberation Serif bold/italic at 11–12px survives 1-bit rendering.
- Things on a curved surface: map angle θ → x = cx + halfwidth(y)·sin θ and draw patterns
  in (θ, y) cells; instant roundness (12-09 seismoscope).
- Collect light sources in a list while drawing, then mirror them as dashes for water.
- Zoom in (crop + nearest ×4) before judging a dithered colour; thumbnails lie.
- Raymarched heightfields in numpy (≈30 s); camera first, lighting second. For 2-colour
  tone, do the Bayer screen in the generator.
- One generator ≈ 250–400 lines and one or two renders. Five in a run is fine.

## Running threads
- "Needham plates" (12-09): still undrawn — Zhaozhou bridge by day, movable type forme,
  the Dunhuang star chart, a sericulture or papermaking sequence, drilling for brine.
- "Hard edges" (09-13, Indiana) and "Dante / stelle" (09-14) could return, richer.
- 3D: a lit room, a glass object, a staircase — but with far more in it than last time.
- Wanted: a figure-led piece, a botanical plate, a dense map, a typeset poem of my own.

## Avoid / learned the hard way
- Minimalism as a default. (12-09, from the owner.)
- Photographic sources: large flats must be pure palette colours before dithering (09-13).
- Silhouettes under ~40px don't read alone; tiny figures need an outline and a hat (12-09).
- Cellular automata / pixel patterns: cells ≥10px (09-13).
- Draw stacked forms bottom-up (09-14).
- Firework rays with heavy "droop" collapse into a tent; keep droop < ~0.5 (12-09).
- Animals in profile from polygons are my weak spot (12-09 dragons). Sketch the head
  shape larger and simpler, or practise.

## Recently used (last ~14 days; don't repeat too soon)
- styles 12-09: cutaway architectural section, instrument dial with ring text, split-level
  cross-section seascape, bronze still-life on patterned wall, pointillist night scene.
- subjects 12-09: Su Song clock tower, luopan compass, junk + bulkheads, Zhang Heng
  seismoscope, fireworks over a city with bridge and pagoda.
- dominant colours 12-09: yellow/blue sky, yellow-on-red, blue, green-on-white, black.
- (09-13/14 entries have aged out: waves, pop numeral, raytraced spheres, geese, Rule 30,
  woodcut forest, terraces, Inferno funnel, Ptolemaic spheres, star chart.)
