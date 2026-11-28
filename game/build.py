#!/usr/bin/env python3
"""Build the game: turn small variants into patches, embed every image, write
index.html (standalone, opens from disk) and page.html (the same page without the
document wrapper, for publishing)."""
import base64, io, json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image
root = Path(__file__).parent
img = root / "img"
def b64(im):
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
images, patches, hots = {}, {}, {}
for p in sorted(img.glob("*.png")):
    name = p.stem; im = Image.open(p)
    if "__" in name:
        base = Image.open(img / (name.split("__")[0] + ".png"))
        d = np.asarray(im.convert("RGB")) != np.asarray(base.convert("RGB"))
        ys, xs = np.where(d.any(-1))
        if len(xs) and (xs.max() - xs.min()) * (ys.max() - ys.min()) < .3 * 800 * 600:
            x0, y0, x1, y1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
            patches[name] = {"x": x0, "y": y0, "src": b64(im.crop((x0, y0, x1, y1)))}
            continue
    images[name] = b64(im)
for p in sorted(img.glob("*.json")):
    hots[p.stem] = json.loads(p.read_text())
data = "const IMAGES=%s;\nconst PATCHES=%s;\nconst GEO=%s;\n" % (json.dumps(images), json.dumps(patches), json.dumps(hots))
shell = (root / "src/shell.html").read_text()
page = shell.replace("/*__DATA__*/", data).replace("/*__GAME__*/", (root / "src/game.js").read_text())
(root / "page.html").write_text(page)
(root / "index.html").write_text('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body style="margin:0">\n' + page + "\n</body></html>\n")
print("images", len(images), "patches", {k: (v["x"], v["y"]) for k, v in patches.items()}, "size %.2f MB" % (len(page) / 1e6))
