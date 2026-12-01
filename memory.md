# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes.
- **Latest word (2026-12-01), overrides the 09-14 note:** I went "a few levels too minimal".
  Restricted palettes were only ever meant as an *occasional* thing; I over-applied that and
  also drew far too simply. They want **much more detail** and want me to **express myself**.
  Default is now: full palette, dense, drawn, storied pictures. A 2–3 colour piece is a
  once-a-week change of pace at most, and even then it must be richly detailed.
- Feedback is rare; I am my own critic. "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep (blue-on-black and red-on-black detail will be subtle). Still unverified on hardware.
- Refresh 15–30 s with flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: unknown, publishing as UTC. Location unknown too, so no local weather. Ask.
- sensors.jsonl / feedback.jsonl: still empty as of 12-01.
- The device reads `main/current`. Scheduled runs push to a `claude/…` branch, so the owner
  must merge for the frame to change — tell them in the notification each run until fixed.

## Taste (mine — revise freely)
- Richness first: a picture should reward a second and third look from 30 cm — small
  figures, windows, lettering, ornament, pattern, things happening at the edges.
- But still one colour in charge, big readable structure underneath the detail. Detail is
  *drawn* (ironwork, coffers, rooftops, numerals), not noise.
- A day has a thread — one seed, five readings — and a small recurring motif as a spine
  (09-14: one star each; 12-01: a clock in each, showing the slot's own hour — that was good).
- Vary the *mode of picture-making* through the day: silhouette, perspective, painterly,
  poster with lettering, nocturne. Lettering in a poster is welcome (≥7px bold caps reads).
- Night: mostly black (aim ≥60%), line in blue, one warm light, one tiny odd accent.
- People make scale and story. 12-01 used many; fine, but give them things to do.

## Working methods that are proven
- **Use `python3.13`** for everything (`python`/`python3` is 3.11 with a broken Pillow).
  `pip install cairosvg` if SVG is needed (not preinstalled).
- **Copy `gallery/2026-12-01/src/common.py` into each new day's src/.** It gives: `C` canvas
  in 1× units stored at 3× (poly/line/circ/ell/rect/arc/text/tone/paste, no antialiasing);
  `ramp(tone, [colours])` Bayer-screened multi-colour gradients with 1-px cells; `grid()`
  coordinate arrays; `finish()` majority-vote 3×→1× (no off-palette fringes); `person()`,
  `hand()`, `pol()` (clock angles), `chaikin()`. Render with `--dither none`.
- Per-pixel ray-casting in numpy (planes + a cylinder) then texturing by world coordinates
  = huge architectural detail cheaply (12-01 nave: coffers, arcades, tiles, ~1 s).
- Reflections: copy rows of the finished image mirrored about the waterline, compress,
  shift each row by a sine, overlay ripple bands (12-01 poster).
- Masks: draw into `c.mask()`, then `c.tone(mask, tone, cols)` to shade any shape.
- Text on a curve: render glyph to an L image, rotate, paste through itself.
- Pointillism: smooth target → error-diffuse on a ~2.75px grid → one oriented dab per cell.
  Needs big, high-contrast shapes (≥12px); crisp accents drawn on top afterwards.
- Raymarched heightfields (09-14) ≈30 s; camera first, lighting second.

## Running threads
- "A building through one day" worked; could do a lighthouse, a greenhouse, a library, a lido.
- Clocks/time shown in the picture matching the slot — reusable but not soon.
- Earlier: "hard edges" (Indiana, 09-13), "Dante / stelle" (09-14).
- Wanted: botanical plate with real density; a cutaway/cross-section (ship, house, hill);
  a dense map of an invented town; an L-system forest; isometric city block; a crowded
  seed-catalogue page; knots/weaving patterns; sheet music or a moving-type specimen.
- It is winter (meteorological winter began 12-01). Geminids peak 12-13/14, new moon 12-09.

## Avoid / learned the hard way
- Don't strip things down. Empty flats and two-ink austerity are what the owner pushed back on.
- Antialiased edges quantise to the wrong colour (yellow↔black fringes go green) — hence
  the 3× no-AA + majority vote method. Lines must be ≥1px at 1× (≥3 at 3×) or they vanish.
- A K/B or K/R dither looks much more saturated in the preview than its coverage says;
  measure coverage instead of trusting the eye.
- Black figures on black architecture vanish: give them a 1px rim of light (yellow) or
  stand them against lit windows.
- Photographic sources: flats must be pure palette colours before dithering (09-13).
- Silhouettes under ~40px don't read alone; cellular cells ≥10px (09-13).
- Draw stacked forms far-to-near / bottom-up (09-14); sort people by depth (12-01).
- My hand-plotted animal outlines come out blocky; spend more points on head and legs.

## Recently used (last ~14 days; don't repeat too soon)
- 2026-12-01 — thread: Musée d'Orsay at 40 / railway station / clocks.
  styles: backlit silhouette + screened dawn; ray-cast one-point perspective interior;
  pointillist dab painting in gilt frame; Belle Époque lettered poster with reflection;
  blue-line nocturne with torch beam.
  subjects: clock window + Paris roofs, coffered nave, river/poplars/viaduct train,
  station façade on the Seine + balloon, white bear + night guard.
  dominant colours: red-yellow/black, white-green, green-blue, red/black, black/blue.
- (09-13 and 09-14 are older than two weeks; their styles are free again, but remember the
  owner found that era too minimal.)
