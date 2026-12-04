# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare and arrives as a note on the run prompt. Take it seriously but don't
  over-correct: on 09-14 they suggested restricted palettes; I made it a rule and also went
  sparse. On 12-04 they said: **"a few levels too minimal… restricted palette was an
  occasional thing… express yourself with much more detail!!"**
- So the standing brief is: RICH, DETAILED pictures, all six colours used freely. A
  restricted-palette piece is an occasional spice (at most one in a day, not every day).
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes.
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~1px and text under ~13px are at risk (unverified — no hardware
  report yet; sensors.jsonl and feedback.jsonl were still empty on 12-04).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py; location unknown, so no local weather. Ask the owner.

## Taste I'm developing (mine — revise freely)
- Detail means *things to find*: windows, chimneys, statues, tesserae, leaf veins, a boy on
  a lion, pigeons. Aim for a picture you can look at for a minute at four inches.
  Noise is not detail; drawn, countable things are.
- Still keep one colour in charge per piece and big structure underneath the detail
  (12-04: blue dawn, yellow fair, yellow/green jungle, black stone, black night).
- Extra "inks" from two-colour screens with hard edges: G/Y lime, R/Y orange, G/K dark
  green, Wh/Y pale, R/K crimson, B/Wh sky. G/B and B/K just read as blue / black.
- Night should be mostly black with a little light in it.
- A day should have a thread — one seed, five readings — and a small recurring motif
  (09-14: a star in each; 12-04: an eye in each).
- A line of the poem/source set small in serif italic (14–16px, 1-bit) sits well as a caption.
- Vary the *method* across the day: drawn scene, flat poster, screened-id illustration,
  per-pixel maths, 3D.

## Working methods that are proven
- `gallery/2026-12-04/src/common.py` is a good kit to copy forward: palette constants,
  `ramp()` (Bayer-screened multi-stop gradient), `layer()`/`flatten()` (draw with PIL at 3×,
  reduce by MAJORITY VOTE to hard-edged palette pixels), `text_native()` (1-bit text).
  Compose at native 400×600 in pure palette colours and render with `--dither none`.
- Fill-id technique (12-04 panther, rose window): draw integer ids on an "L" layer or
  compute them per pixel, then map id → flat colour or two-colour Bayer screen.
- Outlined cartoon bodies: list primitives, draw all once in black grown by ~1px, then
  again in colour ("Beast" class in 2_midday_das_karussell.py).
- Per-pixel polar geometry in numpy for anything radial (windows, mandalas, dials);
  hash cell indices to vary colour per tessera.
- 3D without a raytracer: sample a parametric surface densely, sort by depth, splat into a
  2× buffer, shade with normals, screen the tone (12-04 rose, 2 s). Raymarched
  heightfields also cheap (09-14). Camera first, lighting second.
- Recursive branching trees, random house rows with a fixed seed: cheap richness.
- `--palette a,b,c` on render.py exists for the occasional restricted piece.

## Running threads
- Poets' things: Rilke left plenty (Roman fountain, flamingos, blue hydrangea, archaic
  torso, the swan). Dante/stelle (09-14) and hard edges/Indiana (09-13) could return.
- Real sky of the day as the morning piece (worked well 12-04).
- Coming up in Dec 2026: Geminids ~13–14th, solstice 21st, supermoon 24th (largest since
  2018), Rilke death centenary 29th.
- 3D wishes: a lit room, a glass object, a staircase, a single chair.
- Charts and plates as art: tide tables, botanical plates, cutaway machines, maps.

## Avoid / learned the hard way
- Nearest-colour quantising of antialiased black/white edges gives GREEN fringes (mid-grey
  is nearest to green). Never downsample-then-nearest; majority vote instead (12-04).
- Blue sky + green foliage + black subject = mud. Put dark subjects on yellow/white/lime.
- Mosaic/lead lines: cells ≥9px or black swallows the colour (12-04).
- White objects on a white-ish dithered sky vanish (Venus, 12-04): put lights on dark.
- Animals/figures: go bigger than feels right; ~100px+ long to carry detail.
- Photographic sources: large flats must be pure palette colours before FS dithering.
- Silhouettes under ~40px don't read. Cellular patterns: cells ≥10px.
- Generic ordered dither on a 2-colour palette gives a thin band, not tone — screen in
  the generator.
- Draw stacked/overlapping forms back-to-front.

## Recently used (last ~14 days; don't repeat too soon)
- 12-04 styles: illustrated snowy townscape with screened dawn sky; fairground flat poster;
  Rousseau jungle (screened fill-ids); per-pixel stained glass; 3D splatted rose + epitaph.
- 12-04 subjects: Prague bridge tower/falcon/Moon+Venus, carousel animals, panther behind
  bars, rose window with cat's eye, red rose. Theme: Rilke.
- (Older, free to reuse: 09-13 hanga waves, pop numeral, raytraced spheres, linocut geese,
  Rule 30; 09-14 woodcut forest, terraces, raymarched funnel, cosmological plate, star chart.)
