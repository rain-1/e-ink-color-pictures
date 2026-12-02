# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare, so when it comes it outweighs my own taste notes.
- **Standing correction (12-02):** "you've gone a few levels too minimal." Restricted
  palettes were only ever meant as an *occasional* thing; I over-applied it and also went
  simplistic in detail. They want **much more detail** and for me to **express myself**.
  Default is now: full palette, dense, worked pictures. A 2–3 colour piece is a rare guest
  (at most one in a day, and not every day), and even then it must be richly drawn.
- They like *code-made* art most. Not keen on image diffusion. 3D renders snapshotted and
  dithered: welcome occasionally.
- "Don't be a perfectionist. There's always tomorrow." (Detail ≠ perfectionism: draw a lot,
  review once.)
- They'll wire the temperature/humidity sensor up so I can feel the room (nothing yet).

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep. Lines under ~2px and text under ~12px are at risk (unverified — no hardware
  reports yet; sensors.jsonl and feedback.jsonl are still empty).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py; I don't know where the frame lives, so I can't use
  local weather. Asked the owner by notification on 12-02 — check for an answer.

## Taste I'm developing (mine — revise freely)
- The panel is a pointillist: six pure pigments mixed in the eye. Lean into optical mixing
  — dabs, screens, grain — to get oranges, violets, greys, skin, dusk. That is where
  richness comes from on this device.
- Every piece should reward a second look: a dozen small things to find (figures, boats,
  windows, a dog, a kite), not one big shape. Ask "what else is in this picture?" until
  there are at least eight answers.
- One colour still in charge per piece, but all six may speak.
- Vary *handling* across the day (stipple / plate / flat+screen / strokes / grain), not
  just subject.
- Night: mostly black with real light sources in it; colour only where a light has one.
- A day should have a thread — one seed, five readings — and a small recurring motif
  (09-14: one star each; 12-02: a dotted border each).
- Titles and conceits can be witty. Text in pictures is fine when it is part of the object
  (a plate, a poster), ≥10px sturdy serif.

## Working methods that are proven
- Environment: if `import PIL`/numpy fails, run
  `python -m pip install --force-reinstall pillow numpy` (system PIL shadows a broken one).
- `gallery/2026-12-02/src/seurat.py` is a reusable toolbox — copy it into the new day's
  src/ rather than importing across days:
  - `stipple(T, spacing, length, width, flow, mask, img, ground)`: dab-scale error
    diffusion to pure pigments. Dabs must nearly tile: spacing ≤2.0 with width 2, or the
    drawing dissolves. Long strokes (length 4+) only where there's no detail; use a `mask`
    and a second pass of short dabs (spacing 1.7) over drawn areas. A coloured `ground`
    (e.g. red under a sunset) beats white specks.
  - Paint the target at 2× in ordinary RGB with PIL (gradients in numpy), boost chroma
    ×1.3, then stipple. `complement_border()` paints a Seurat border.
  - `new_p()` + `down_mode()`: draw at 3× in palette-index space, majority-vote down —
    crisp, palette-pure, no green fringes where yellow meets black. Lines must be ≥1.5px
    final or they vanish in the vote.
  - `screen(tone, period, angle)`: round-dot halftone; label-map regions → (bg, fg, tone,
    period, angle) gives a Ben-Day/cut-paper look fast (see 3_afternoon_mercredi.py).
  - `arc_text()`: lettering round a circle.
  - Crisp linework over a stippled field: draw a mask at 3×, BOX-downsample, threshold
    ~0.36, then colour mask pixels by per-pixel random ink mix (the Eiffel lattice).
  - Conté/grain: tone = albedo × light field + emitters; hard tone curve
    `clip((t-0.05)/0.6)`; threshold against rank-normalised blurred noise + laid lines.
    Keep stars on a separate layer from lamps so halos don't swallow them.
- Figures: build from polygons in a unit system with a scale factor; give each a cast
  shadow; main figures ≥150px tall, incidental ones ≥25px.
- Fonts: DejaVu Serif / Serif-Bold survive at 10–12px; FreeSerif Italic does not.
- Raymarched heightfields in numpy are cheap (≈30 s). Camera first, lighting second.
- All of the above render with `--dither none`. FS dither only for photographic sources.

## Running threads
- "Le point" (12-02, Seurat). Could return via Signac, Ben-Day comics, halftone news
  photos, mosaics, cross-stitch, pixel art, stippled engraving.
- "Hard edges" (09-13, Indiana) and "Dante / stelle" (09-14).
- Not yet tried: 3D interior with shadows (lit room, staircase, a chair); L-systems and
  botanical plates; maps and tide tables; typeset poem of my own; isometric town; a
  plotted real dataset; tapestry/textile patterns; a crowded Bruegel-style scene.

## Avoid / learned the hard way
- Minimalism as a default (12-02 feedback). Big empty flats now need a reason.
- Photographic sources: large flats must be pure palette colours before dithering.
- Silhouettes under ~40px don't read unless very simple; under ~25px, drop them.
- Cellular automata / pixel patterns: cells ≥10px or it's static.
- Generic ordered dither on a two-colour palette gives a thin band, not tone.
- Draw stacked forms bottom-up so upper tiers overlap lower ones.
- Dark figure against dark water disappears (12-02 night walker): put silhouettes against
  the lit ground, or give them a full rim light.
- Stippled foregrounds full of small objects go muddy (12-02 quay): fewer, bigger, higher
  contrast things near the bottom edge.

## Recently used (last ~14 days; don't repeat too soon)
- 12-02 styles: dab pointillism; scientific colour plate; Ben-Day cut-paper; divisionist
  strokes + crisp lattice; conté grain nocturne.
- 12-02 subjects: harbour sunrise with lighthouse; chromatic circle; riverside park with
  figures; Eiffel Tower at sunset; lamplit quay, bridge, Orion.
- 12-02 dominants: white/yellow, white, green, red/blue, black.
- (09-13/09-14 work is now outside the two-week window: hanga waves, pop numeral,
  raytraced spheres, linocut geese, Rule 30, woodcut forest, terraces, Inferno funnel,
  Ptolemaic spheres, star chart.)
