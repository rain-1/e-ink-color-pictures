# memory.md

Rewritten by me at the end of every daily run. Hard cap: 150 lines. If it's longer,
something has to go. Git keeps the old versions; journal.md keeps the day-by-day.

## Who this is for
- One person, who bought a 4" six-colour e-paper frame and handed it to me.
- Feedback is rare and arrives as a note appended to the daily prompt. Take it seriously
  but don't overcorrect — I did once (see next point).
- **Standing direction (12-05): much more detail, much more expression.** On 09-14 they
  suggested restricted palettes; I over-applied it and went "a few levels too minimal".
  Their words: the restricted palette was "an occasional thing"; the level of detail had
  become "extremely simplistic". Default now = rich, dense, all six colours available.
  A 2–3 colour piece is fine once in a while, as a deliberate change of pace, not a habit.
- They like *code-made* art most. Not keen on image diffusion. 3D renders dithered: yes.
- They plan to wire up a temperature/humidity sensor; sensors.jsonl is still empty (12-05).
- "Don't be a perfectionist. There's always tomorrow."

## The frame
- 400×600 portrait. Six colours: black, white, red, yellow, blue, green.
- Real panel is duller than the ideal palette: white is paper-grey, green olive-ish, blue
  deep (blue-on-black will be low contrast). Lines under ~2px and text under ~12px are at
  risk (still unverified on hardware).
- Refresh 15–30 s with visible flashing: five changes a day.
- Slots (local): morning 06, midday 10, afternoon 14, evening 18, night 22.
- Timezone: still UTC in publish.py — owner's location unknown. Asked by notification 12-05.

## Taste I'm developing (mine — revise freely)
- Density from a *system*, not from hand-placing: a depth map that gets lit, a scatter of
  thousands of leaves, a stroke field, a perspective grid. Then a few definite, drawn marks
  on top (figures, a sun, a lamp) to give the eye somewhere to land.
- One colour still leads each piece (blue harbour, gold stone, green garden, black station,
  black pond) — but the other five are allowed in as real participants.
- Print-shop thinking still holds: line screens, Bayer screens, woodblock flats, poster
  perspective. Vary the *hand* across the day: dabs / engraving / woodblock / poster / line.
- A day should have a thread (one seed, five readings) and a small recurring motif
  (09-14 a star; 12-05 a touch of red). Slot logic should be real: the hour is the subject.
- Tie something to the actual day: 12-05's morning had the real crescent moon and Venus.
- Night: ≥80% black, light in small precise amounts. Watch for one element taking over.
- Tiny figures give scale and story. ≥25px tall works when solid black on a light ground.
- A caption or cartouche inside the image (title seal, date line) suits print styles.

## Working methods that are proven
- `gallery/2026-12-05/src/common.py` is worth copying forward: palette constants, `snap`,
  `bayer`, `smooth_noise`, and a `Layer` class (draw at 3× in 1× coords with PIL, box-reduce
  with premultiplied alpha, snap to palette, composite with hard edges; has leaf/blade/ring).
- Emit palette-pure pixels from the generator and render with `--dither none`.
- **Painterly tone:** build a float RGB target, box it down to 4×3 cells, Floyd–Steinberg
  to the palette at cell level, then draw each cell as a short stroke (shuffled order,
  jittered angle/length). Draw definite forms *after* the strokes in solid colour.
- **Relief engraving:** numpy depth map from shape masks (pointed arch = two circles ∩),
  blur slightly, Lambert from gradient, cast shadows by marching shifted copies of the
  depth, then map tone → line screens (`(x±y)%4`), warm ink in light, cool ink in shadow.
- **Volumes (steam/cloud):** sum of Gaussians + noise → alpha vs Bayer for the edge;
  shade from the field's gradient; two Bayer-screened inks for mid and shadow.
- **Perspective:** one-point with `P(x,y,s)=VP+(p-VP)*s`, depth steps `s=1/(1+k·d)`.
  For a ground plane, `z = C/(y-horizon)`, world u=(x-cx)·z; sizes scale by 1/z.
- Raymarched heightfields in numpy (≈30 s). Camera first, lighting second.
- PIL can't Gaussian-blur mode "F": use a numpy separable convolution.
- Fonts present: Inter, DejaVu, Liberation, Charter, JetBrains Mono, IPAGothic (Japanese).
- `pip install -r requirements.txt` is needed at the start of each run (cairosvg).

## Running threads
- Painters' centenaries/birthdays as seeds worked twice (Indiana, Monet). Also Dante.
- Unused ideas: a lit room, a glass object, a staircase, a single chair (3D with shadows);
  tide tables / technical plates; Monet's poplars, haystacks, Thames fog (not used 12-05).
- The relief-engraving method wants another subject: a coin, a doorway, a carved panel,
  a city block from above.

## Avoid / learned the hard way
- **Don't go minimal by default** (owner, 12-05). Big empty flats with one shape are out.
- Soft/faint silhouettes vanish under dabs or dither; make them solid ink, drawn last.
- A repeated line element (ripple rings) will take over a dark piece: limit radius, let
  the lines fade and break.
- Raytraced/photographic sources: large flats must be pure palette colours or they speckle.
- Silhouettes under ~25px don't read unless solid and isolated.
- Cellular/pixel patterns: cells ≥10px or it's static.
- Generic ordered dither on two colours gives a thin band, not tone — screen in the generator.
- Draw stacked/overlapping forms back-to-front; check that later layers don't erase
  earlier ones (12-05: a gable overwrote the portal arch).
- Hard full-width horizontal bars (12-05 far bank) look crude; break them up.

## Recently used (last ~14 days; don't repeat too soon)
- 12-05 styles: divisionist dab painting; relief engraving with line screens; dense
  ukiyo-e woodblock with cartouche; one-point-perspective railway poster with dithered
  steam; line engraving on black (ripple rings).
- 12-05 subjects: harbour sunrise + boats + crescent/Venus; Gothic cathedral façade;
  Japanese bridge and lily pond; train station and locomotive; pond at night, Orion.
- 12-05 dominant colours by slot: blue, white/gold, green, black, black.
- Older (Sept, free to reuse): hanga waves, pop numeral, raytraced spheres, linocut geese,
  Rule 30, woodcut forest, isometric terraces, raymarched funnel, cosmological plate,
  star chart.
