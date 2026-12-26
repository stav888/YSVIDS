# Daily 9:16 photo post / story in the same look as the videos.
# usage: python still.py spec.json out.png
# spec: {"badge": "SAVE THIS", "lines": ["word|style ..."], "label": "tag text", "label_col": "red|green|blue",
#        "mood": "happy", "aL": 20, "aR": 150, "footer": "Follow for daily sales rules", "story": false}
import json, os, sys, tempfile
spec = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]
tmp = tempfile.mkdtemp()
json.dump([{"t": 0, "d": 1}], open(os.path.join(tmp, "words.json"), "w"))
sys.argv = [sys.argv[0], tmp]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E
from PIL import Image, ImageDraw

S = E.S
bg = E.make_bg().convert("RGBA")
d = ImageDraw.Draw(bg)

# badge at top (kept below TikTok's top overlay)
if spec.get("badge"):
    E.tag(d, 540, spec.get("badge_y", 250), spec["badge"], (30, 30, 30), size=38)

# headline lines, centred, auto-fit to 960 px
y = 360
for line in spec["lines"]:
    if not line.strip(): y += 50; continue
    toks = [(tk.split("|") + ["s"])[:2] for tk in line.split(" ")]
    def measure(sc):
        items, x = [], 0
        for t, st in toks:
            kind, sz, col = E.STYLE[st]
            f = E.font(kind, sz * sc * S)
            w = f.getlength(t) / S
            items.append((t, st, x, w, f, col))
            x += w + sz * sc * 0.22
        return items, items[-1][2] + items[-1][3]
    sc = spec.get("scale", 1.15)
    items, wt = measure(sc)
    if wt > 960: sc *= 960 / wt; items, wt = measure(sc)
    asc = max(it[4].getmetrics()[0] for it in items) / S
    dsc = max(it[4].getmetrics()[1] for it in items) / S
    x0 = 540 - wt / 2
    for t, st, x, w, f, col in items:
        d.text(((x0 + x) * S, (y + asc) * S), t, font=f, fill=col, anchor="ls")
    y += asc + dsc * 0.35 + 24

# character + label
cx = spec.get("char_x", 300)
E.draw_char(d, cx, E.GROUND, {"mood": spec.get("mood", "happy"), "aL": spec.get("aL", 20), "aR": spec.get("aR", 150)}, scale=1.4)
if spec.get("label"):
    col = {"red": E.RED, "green": E.GRN, "blue": E.BLU}[spec.get("label_col", "green")]
    E.tag(d, spec.get("label_x", 720), spec.get("label_y", 1000), spec["label"], col, size=spec.get("label_size", 44))

# footer in the ground area, above TikTok's bottom overlay
if spec.get("footer"):
    f = E.font("h", 54 * S)
    d.text((540 * S, spec.get("footer_y", 1500) * S), spec["footer"], font=f, fill=(60, 60, 66), anchor="mm")

img = bg.convert("RGB").resize((1080, 1920), Image.LANCZOS)
img.save(out, quality=95)
print(out, img.size)
