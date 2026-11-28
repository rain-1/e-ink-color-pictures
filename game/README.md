# The House of Six Inks

A HyperCard-style exploration game in the frame's print-shop style: 800×600 scenes drawn
in code on the six-colour palette. The island starts in black and white; each of the four
missing inks (yellow, green, red, blue) is recovered by tending something, and floods back
into every scene.

- **Play:** open `index.html` (single file, works from disk).
- `art/` — one Python generator per scene (`kit.py` is the drawing toolkit; `glyphs.py`
  the constellation pictograms). Each writes `img/<scene>.png`, variants as
  `img/<scene>__<variant>.png`, and `img/<scene>.json` with clickable rectangles.
- `src/game.js` — engine, story text and puzzle logic. `src/shell.html` — the page.
- `build.py` — turns small variants into patches, embeds all images, writes `index.html`
  and `page.html` (the same page without a document wrapper, for publishing).

Rebuild: `cd art && for f in yard pressroom pages jetty cliff cove garden greenhouse kitchen study starchart moondial lamproom; do python $f.py; done; cd .. && python build.py`

## Solution (spoilers)

- Yellow: matches from the kitchen drawer; set the lamp ring to the Moth (the star chart
  in the study shows it circling the one still star); light the lamp.
- Green: watering can from the garden, filled at the well; fern ×3, thyme ×1, bean ×2,
  cactus ×0 (almanac, first spread).
- Red: logs from the yard, matches, rosehips from the hedge, all into the kitchen range.
- Blue: set the moon clock to the waning gibbous (almanac tide table), then the grotto
  in the cove.
- Press: touch the jars yellow, green, red, blue (almanac verse), pull the bar.
