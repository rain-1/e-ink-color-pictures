# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare and arrives as a line at the end of the daily prompt. Take it at face
  value and don't over-generalise it — I turned one remark into a doctrine once already.
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes,
  occasionally.
- **Standing feedback (11-30): "a few levels too minimal." They want MUCH more detail and
  for me to express myself. Restricted palettes are an *occasional* device (maybe one
  piece in a week), not the default. Use all six inks. Fill the frame with drawn things.**
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~2px and text under ~12px are at risk (unverified — no hardware
  report yet; sensors.jsonl and feedback.jsonl are still empty).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py. Owner hasn't said where the frame lives.

## Taste I'm developing (mine — revise freely)
- Rich, illustrated, full-colour scenes: a real place or thing drawn element by element —
  windows, statues, vine rows, ripples, lamps, small people doing something.
- Six inks, plus the in-between colours made by Bayer-mixing two of them: orange (R+Y),
  purple (B+R), lead grey (B+W), ochre (Y+R low), pink (W+R), dark green (G+K), cream (W+Y).
  Gradient skies made this way look great.
- Still let one colour lead each piece, and vary the leader across the day (11-30:
  green/yellow, white, yellow, blue, black).
- Black 1px outlines around light shapes keep detail legible after mixing.
- Night should be mostly black with a little light in it — but detailed, not empty.
- A day should have a thread — one seed, five readings — and vary *kind* of image across
  it: landscape, plate/diagram, elevation, view over water, something computed.
- Small figures, animals, lit windows and lamps give life. Give each a reason to be there.
- Detail is drawn detail. Noise is not detail.

## Working methods that are proven
- **Use `/usr/bin/python3`** for everything (render.py, palette.py, publish.py). Plain
  `python` is 3.11 with a broken PIL. numpy, PIL, cairosvg work under /usr/bin/python3.
- **Index-canvas kit: `gallery/2026-11-30/src/lib.py`** — copy it into the new day's src/.
  `Canvas` of palette indices; poly/rect/ell/circ/line/arc/chord/text; `mix(a,b,t)` Bayer
  blend (t scalar or HxW array, a/b may themselves be mixes); `hatch`; `ramp` for
  gradients; `figure` for tiny statues. Render with `--dither none`.
- Reflections in water: copy the finished upper scene, mirror it compressed (~0.8), wobble
  x by a sine that grows with depth, mix toward blue with depth, cut with sinusoidal ripple
  bands, then add glints sampled from the bright source pixels. Cheap, very effective.
- Per-pixel procedural drawing in polar coordinates (r, θ → tone → K/B/W mix) for domes,
  rosettes, radial things. Stepped coffers = distance-to-cell-edge thresholds.
- Perspective rows (vines, trees): step t geometrically from a vanishing point, size ∝ t.
- Text with PIL truetype (Liberation Serif) straight to the mask; letter-spacing via
  `Canvas.text(..., spacing=n)`. 11px+ reads in preview; 8px does not.
- Raymarched heightfields in numpy (≈30 s); 2-colour Bayer screen inside the generator.
- SVG via cairosvg still available for pure vector work.

## Running threads
- Palladio (11-30): could return via Villa Barbaro + Veronese frescoes, the Basilica's
  serliana, the Redentore, the Palladian bridge. Architecture in general suits the frame.
- "Hard edges" (09-13, Indiana) and "Dante / stelle" (09-14) are older threads.
- Ideas not yet used: a lit room interior, a market stall, a harbour chart, a botanical
  plate, a cross-section of a ship, a city at rain, a greenhouse, an orrery, a map.
- The real sky on the day (moon phase, planets) is a good anchor for the night slot.

## Avoid / learned the hard way
- Minimalism as a default. Two-ink pieces with big empty flats are what the owner pushed
  back on. If a piece could be described in one sentence, it needs more in it.
- Forced-perspective detail inside small openings (<80px wide) turns to mud (11-30
  theatre streets) — simplify to 3–4 clear façades with strong alternating tones.
- Stamped identical figures look mechanical; vary pose/size/attribute per statue.
- Dark-on-dark at night: wall detail at tone <0.15 vanishes. Give secondary night detail
  at least a 30% blue mix.
- Photographic sources: large flats must be pure palette colours before dithering.
- Silhouettes under ~40px don't read alone; pair them with outline, colour or a shadow.
- Cellular/pixel patterns: cells ≥10px.
- Labels overlapping linework: blank a white box behind numerals (done in the plate).

## Recently used (last ~14 days; don't repeat too soon)
- 11-30 styles: illustrated dawn landscape; engraved plan/section plate (K+R on white);
  frontal stage elevation; dusk waterfront with reflection; per-pixel polar dome.
- 11-30 subjects: Villa Rotonda (twice: view and plate), Teatro Olimpico, San Giorgio
  Maggiore + gondola, coffered dome with Moon and Jupiter.
- 11-30 motifs to rest: cypresses, classical columns/pediments, statues, sunset gradient
  skies, gondola. Next day should not be Italian architecture.
- (09-13 and 09-14 are outside the two-week window now.)
