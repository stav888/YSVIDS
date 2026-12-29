"""Renderer of the "story counter" style. Do not run directly: use make.py <spec.json>."""
import json, math, os, random, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS, DUR = 1080, 1920, 30, 13.8
N = int(FPS * DUR)
FF = shutil.which("ffmpeg") or "ffmpeg"
with open(os.environ["SPEC"], encoding="utf-8") as fh: SPEC = json.load(fh)
random.seed(11); np.random.seed(11)
S = 3  # supersampling for sprites
_f = {}
def font(sz, name="arialbd.ttf"):
    k = (sz, name)
    if k not in _f: _f[k] = ImageFont.truetype("C:\\Windows\\Fonts\\" + name, sz)
    return _f[k]
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def smooth(v): v = clamp(v); return v * v * (3 - 2 * v)

# ---------- background: grid, light beam, window, floor ----------
def background():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    g = 17 + 30 * np.exp(-(((xx - 620) / 620) ** 2 + ((yy - 1000) / 640) ** 2))
    img = Image.fromarray(g.clip(0, 255).astype(np.uint8), "L")
    d = ImageDraw.Draw(img)
    for y in range(24, H, 54):
        for x in range(27, W, 54): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=62)
    beam = Image.new("L", (W, H), 0)
    ImageDraw.Draw(beam).polygon([(70, 780), (250, 780), (640, 1350), (170, 1350)], fill=26)
    img = ImageChops.add(img, beam.filter(ImageFilter.GaussianBlur(34)))
    d = ImageDraw.Draw(img)
    d.rectangle((62, 740, 262, 940), fill=36, outline=112, width=5)
    d.line((162, 740, 162, 940), fill=112, width=5); d.line((62, 840, 262, 840), fill=112, width=5)
    moon = Image.new("L", (W, H), 0); ImageDraw.Draw(moon).ellipse((188, 770, 232, 814), fill=190)
    img = ImageChops.add(img, moon.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 46): d.line((x, 1352, x + 24, 1352), fill=92, width=3)
    for a in range(0, 360, 12):
        d.arc((70, 1322, 440, 1384), a, a + 7, fill=88, width=3)
    return img.convert("RGB")
BG = background()
TOPDIM = Image.fromarray(np.interp(np.arange(H), [0, 540, 720, H], [95, 95, 255, 255]).astype(np.uint8)[:, None].repeat(W, 1)).convert("RGB")

def sprite(w, h, paint):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    paint(ImageDraw.Draw(im), S)
    return im.resize((w, h), Image.LANCZOS)

def shade(im, top, bottom):
    """vertical light gradient on the opaque pixels of a sprite"""
    w, h = im.size
    g = np.linspace(top, bottom, h).astype(np.uint8)[:, None].repeat(w, 1)
    out = Image.merge("RGB", [Image.fromarray(g)] * 3).convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out

def capsule(d, p0, p1, w, s, fill=(255, 255, 255, 255)):
    d.line((p0[0] * s, p0[1] * s, p1[0] * s, p1[1] * s), fill=fill, width=int(w * s))
    for x, y in (p0, p1):
        d.ellipse(((x - w / 2) * s, (y - w / 2) * s, (x + w / 2) * s, (y + w / 2) * s), fill=fill)

def figure(slump, hand):
    """faceless figure, local origin at scene (60, 760)"""
    ox, oy = 60, 760
    def P(x, y): return (x - ox, y - oy)
    k = slump
    def torso(d, s):
        pts = [(112, 1345), (150, 1070), (166, 1028), (196, 1000), (236, 990), (276, 1002), (304, 1030), (318, 1072), (316, 1140), (290, 1345)]
        pts = [(x + k * 26 * clamp((1200 - y) / 200), y + k * 26 * clamp((1200 - y) / 200)) for x, y in pts]
        d.polygon([(a * s, b * s) for a, b in (P(*p) for p in pts)], fill=(255, 255, 255, 255))
    def head(d, s):
        cx, cy = P(252 + 40 * k, 920 + 46 * k)
        d.ellipse(((cx - 54) * s, (cy - 54) * s, (cx + 54) * s, (cy + 54) * s), fill=(255, 255, 255, 255))
    def arm(d, s):
        sh = P(262 + 26 * k, 1048 + 26 * k); el = P(348, 1094 + 8 * k); hd = P(462 + hand, 1076 - abs(hand) * 0.4)
        capsule(d, sh, el, 46, s); capsule(d, el, hd, 34, s)
    size = (470, 610)
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    out.alpha_composite(shade(sprite(*size, torso), 238, 168))
    out.alpha_composite(shade(sprite(*size, head), 252, 214))
    a = sprite(*size, arm)
    edge = Image.new("RGBA", size, (40, 40, 42, 0))
    edge.putalpha(a.getchannel("A").filter(ImageFilter.MaxFilter(7)).point(lambda v: v * 0.75))
    out.alpha_composite(edge); out.alpha_composite(shade(a, 250, 205))
    return out, (ox, oy)

def desk_sprite():
    def paint(d, s):
        def R(x0, y0, x1, y1, f, r=4): d.rounded_rectangle((x0 * s, y0 * s, x1 * s, y1 * s), r * s, fill=f)
        R(0, 0, 440, 24, (246, 246, 246, 255)); R(6, 24, 434, 32, (120, 120, 124, 255), 2)
        R(30, 28, 46, 255, (205, 205, 208, 255)); R(394, 28, 410, 255, (205, 205, 208, 255))
    return sprite(440, 256, paint)
DESK = desk_sprite()

MON = (392, 706, 800, 1040)
def monitor(t, speed):
    x0, y0, x1, y1 = MON; w, h = x1 - x0, y1 - y0 + 60
    s = 2
    im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def R(a, b, c, e, **kw):
        r = kw.pop("r", 6); d.rounded_rectangle((a * s, b * s, c * s, e * s), r * s, **kw)
    R(0, 0, w - 1, y1 - y0, r=22, fill=(24, 24, 27, 255), outline=(248, 248, 248, 255), width=7 * s)
    R(70, 34, w - 70, 170, r=8, fill=(58, 58, 62, 255))
    cx, cy = w / 2, 102
    d.ellipse(((cx - 30) * s, (cy - 30) * s, (cx + 30) * s, (cy + 30) * s), fill=(250, 250, 250, 255))
    d.polygon([((cx - 8) * s, (cy - 14) * s), ((cx - 8) * s, (cy + 14) * s), ((cx + 16) * s, cy * s)], fill=(30, 30, 32, 255))
    rows = [[46, 92, 70], [110, 58, 84], [60, 130, 40]]
    off = (t * speed) % 120
    for r, row in enumerate(rows):
        x = 30 - off * (1 + r * 0.25); i = 0
        while x < w - 40:
            bw = row[i % 3]; a, b = max(30, x), min(w - 30, x + bw)
            if b - a > 8: R(a, 204 + r * 38, b, 226 + r * 38, r=4, fill=((228,) * 3 if (i + r) % 3 == 0 else (132,) * 3) + (255,))
            x += bw + 18; i += 1
    R(w / 2 - 18, y1 - y0, w / 2 + 18, y1 - y0 + 46, r=2, fill=(225, 225, 228, 255))
    R(w / 2 - 80, y1 - y0 + 40, w / 2 + 80, y1 - y0 + 52, r=5, fill=(240, 240, 240, 255))
    return im.resize((w, h), Image.LANCZOS)

def brick_sprite(level):
    def paint(d, s):
        f = (level, level, level + 3, 255)
        d.rounded_rectangle((0, 8 * s, 104 * s, 54 * s), 4 * s, fill=f)
        d.polygon([(2 * s, 9 * s), (10 * s, 0), (112 * s, 0), (103 * s, 9 * s)], fill=(min(255, level + 45),) * 3 + (255,))
        d.polygon([(104 * s, 9 * s), (112 * s, 0), (112 * s, 45 * s), (104 * s, 54 * s)], fill=(level - 80,) * 3 + (255,))
        d.rectangle((60 * s, 8 * s, 80 * s, 54 * s), fill=(level - 62,) * 3 + (255,))
        d.text((32 * s, 31 * s), "$", font=font(30 * s), fill=(48, 48, 52, 255), anchor="mm")
        d.line((6 * s, 49 * s, 56 * s, 49 * s), fill=(level - 50,) * 3 + (255,), width=2 * s)
    return sprite(114, 56, paint).resize((100, 49), Image.LANCZOS)
BRICKS = [brick_sprite(v) for v in (232, 214, 196)]
# stack grows as a staircase to the right of the desk
SLOTS = []
for col, hgt in enumerate((3, 4, 6, 8)):
    for row in range(hgt):
        SLOTS.append((640 + col * 90 + random.randint(-3, 3), 1302 - row * 41, row, col))
SLOTS.sort(key=lambda p: (p[2], p[3]))
FRONT = [(410 + i * 90, 1334) for i in range(6)]
ALL = [(x, y) for x, y, _, _ in SLOTS] + FRONT
ORDER = list(range(len(ALL)))

def cup_stack(img, n):
    d = ImageDraw.Draw(img)
    for i in range(n):
        y = 1088 - i * 30; x = 796 + (i % 2) * 3
        d.polygon([(x, y - 28), (x + 34, y - 28), (x + 29, y), (x + 5, y)], fill=(232, 232, 234))
        d.line((x - 1, y - 27, x + 35, y - 27), fill=(150, 150, 154), width=4)

def bill_sprite(sc, blur):
    def paint(d, s):
        d.rounded_rectangle((0, 0, 128 * s, 62 * s), 6 * s, fill=(206, 206, 210, 235))
        d.rectangle((9 * s, 8 * s, 119 * s, 54 * s), outline=(95, 95, 100, 235), width=3 * s)
        d.ellipse((46 * s, 13 * s, 82 * s, 49 * s), outline=(80, 80, 84, 235), width=4 * s)
    im = sprite(130, 64, paint).resize((int(130 * sc), int(64 * sc)), Image.LANCZOS)
    pad = Image.new("RGBA", (im.width + 24, im.height + 24), (0, 0, 0, 0)); pad.paste(im, (12, 12))
    return pad.filter(ImageFilter.GaussianBlur(blur)) if blur else pad
BILLS = []
for i in range(46):
    sc, bl, al = random.choice([(0.45, 2.5, .45), (0.6, 1.5, .65), (0.85, 0, .9), (1.0, 0, 1), (1.6, 6, .55)])
    spr = bill_sprite(sc, bl)
    spr.putalpha(spr.getchannel("A").point(lambda v: int(v * al)))
    BILLS.append(dict(x=random.uniform(150, 1060), y=random.uniform(-1300, -60), v=random.uniform(330, 620) * (0.6 + sc * .45),
                      ph=random.uniform(0, 6.28), rot=random.uniform(-150, 150), spr=spr, front=sc >= 1.5))

# ---------- timeline ----------
BEATS = (0.0, 2.4, 4.1, 6.4, 8.6, 10.6)  # one voice line per beat
CAPTIONS = [(t, *c) for t, c in zip(BEATS[1:], SPEC["captions"])]
POPS = (6.4, 8.6, 11.5)
START, MILE, FINAL = SPEC["start"], SPEC["milestone"], SPEC["final"]
def money(t):
    near = START + (MILE - START) * 0.9
    if t < 2.4: return START + 6 * math.sin(t * 5)
    if t < 4.9: return START + (near - START) * (t - 2.4) / 2.5
    if t < 5.1: return near + (MILE * 1.001 - near) * (t - 4.9) / 0.2
    if t < 6.4: return MILE * (1.001 + 0.039 * (t - 5.1) / 1.3)
    if t < 11.5: return MILE * 1.04 + (FINAL - MILE * 1.04) * ((t - 6.4) / 5.1) ** 2.2
    return FINAL
def day(t):
    return int(np.interp(t, [0, 5.1, 6.4, 8.6, 11.5], SPEC["days"]))
def bricks_at(t):
    return int(np.interp(t, [0, 4.9, 5.1, 6.4, 8.6, 11.5, DUR], [1, 1, 2, 4, 12, len(ALL), len(ALL)]))
def landed(i):
    t = 0.0
    while bricks_at(t) <= i and t < DUR: t += 1 / FPS
    return t
LAND = [landed(i) for i in range(len(ALL))]

def scene(t):
    img = BG.copy().convert("RGBA")
    pop = max([math.exp(-(t - p) * 9) for p in POPS if t >= p] + [0])
    for b in BILLS:
        if not b["front"]: draw_bill(img, b, t)
    slump = 1 - smooth((t - 4.9) / 0.35)
    speed = 40 if t < 5.1 else (110 if t < 8.6 else 260)
    typing = 14 if t < 6.4 else 24
    fig, pos = figure_cached(round(slump * 8) / 8, int(round(math.sin(t * typing) * 3)))
    breath = int(round(math.sin(t * 2.4) * 2))
    mon = monitor(t, speed)
    img.alpha_composite(mon, (MON[0], MON[1]))
    img.alpha_composite(DESK, (400, 1096))
    n = 2 + int(clamp(t / 11.5) * 6)
    cup_stack(img, n)
    img.alpha_composite(fig, (pos[0], pos[1] + breath))
    for i in range(len(ALL)):
        if t < LAND[i]: continue
        x, y = ALL[i]
        a = clamp((t - LAND[i]) / 0.16) if i else 1.0
        dy = int((1 - a) ** 2 * -90)
        img.alpha_composite(BRICKS[(i // 7) % 3], (x, y + dy))
    for b in BILLS:
        if b["front"]: draw_bill(img, b, t)
    img = ImageChops.multiply(img.convert("RGB"), TOPDIM)
    # bloom
    small = img.resize((270, 480), Image.BILINEAR).point(lambda v: max(0, v - 150) * 2)
    glow = small.filter(ImageFilter.GaussianBlur(7)).resize((W, H), Image.BILINEAR)
    gain = 0.42 + 0.45 * pop
    img = ImageChops.screen(img, glow.point(lambda v: int(v * gain)))
    # camera: slow push in, punch on milestones
    z = 1.045 + 0.045 * smooth(t / 12.5) + 0.022 * pop
    cw, ch = W / z, H / z; cx, cy = 540, 1030
    x0 = cx - cw * cx / W; y0 = cy - ch * cy / H
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

_fc = {}
def figure_cached(slump, hand):
    k = (slump, hand)
    if k not in _fc: _fc[k] = figure(slump, hand)
    return _fc[k]

def draw_bill(img, b, t):
    t2 = t - 8.6
    if t2 < 0: return
    y = b["y"] + t2 * b["v"]
    if y > H + 100: return
    spr = b["spr"].rotate(b["ph"] * 57 + t2 * b["rot"], expand=True, resample=Image.BILINEAR)
    fl = 0.35 + 0.65 * abs(math.cos(t2 * 4 + b["ph"]))  # flutter
    spr = spr.resize((spr.width, max(2, int(spr.height * fl))), Image.BILINEAR)
    x = b["x"] + math.sin(t2 * 2 + b["ph"]) * 45
    img.alpha_composite(spr, (int(x - spr.width / 2), int(y - spr.height / 2))) if (0 <= x - spr.width / 2 and 0 <= y - spr.height / 2) else img.paste(spr, (int(x - spr.width / 2), int(y - spr.height / 2)), spr)

# ---------- text overlay ----------
def spaced(d, cx, y, text, fnt, fill, sp):
    ws = [d.textlength(c, font=fnt) for c in text]; x = cx - (sum(ws) + sp * (len(text) - 1)) / 2
    for c, w in zip(text, ws): d.text((x, y), c, font=fnt, fill=fill, anchor="lm"); x += w + sp

def fit(d, text, size, maxw, name="arialbd.ttf"):
    while size > 20 and d.textlength(text, font=font(size, name)) > maxw: size -= 2
    return font(size, name)

def overlay(img, t):
    pop = max([math.exp(-(t - p) * 10) for p in POPS if t >= p] + [0])
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    spaced(d, 540, 232, SPEC["label"], font(34), (196, 196, 200, 255), 7)
    val = f"${int(money(t)):,}"
    size = int(168 * (1 + 0.08 * pop))
    d.text((540, 348), val, font=fit(d, val, size, 1000, "ariblk.ttf"), fill=(250, 250, 250, 255), anchor="mm")
    d.text((540, 462), SPEC.get("disclaimer", "Fictional example. Not typical. Not financial advice."), font=font(30), fill=(186, 186, 190, 255), anchor="mm")
    spaced(d, 540, 514, f"DAY {day(t):,}", font(30), (140, 140, 146, 255), 5)
    if t < 2.3:
        a = int(255 * (1 - smooth((t - 1.95) / 0.35)))
        d.text((540, 566), SPEC["hook"][0], font=fit(d, SPEC["hook"][1], 66, 960, "ariblk.ttf"), fill=(255, 255, 255, a), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, a))
        d.text((540, 638), SPEC["hook"][1], font=fit(d, SPEC["hook"][1], 66, 960, "ariblk.ttf"), fill=(255, 255, 255, a), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, a))
    cur = None
    for c in CAPTIONS:
        if t >= c[0]: cur = c
    if cur:
        k = smooth((t - cur[0]) / 0.14); rise = int((1 - k) * 18); a = int(255 * k)
        for i, line in enumerate(cur[1:]):
            d.text((520, 1440 + i * 68 + rise), line, font=fit(d, line, 58, 800), fill=(255, 255, 255, a), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0, a))
    halo = txt.getchannel("A").resize((270, 480)).filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR).point(lambda v: int(v * 0.2))
    img = ImageChops.screen(img, Image.merge("RGB", [halo] * 3))
    img.paste(txt, (0, 0), txt)
    return img

# ---------- finishing ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = np.clip(1.08 - 0.42 * (((xx - 540) / 760) ** 2 + ((yy - 960) / 1180) ** 2), 0, 1)[..., None].astype(np.float32)
GRAIN = [np.random.normal(0, 3.2, (H, W, 1)).astype(np.float32) for _ in range(8)]
def render(f):
    t = f / FPS
    img = overlay(scene(t), t)
    a = np.asarray(img, dtype=np.float32) * VIG + GRAIN[f % 8]
    if t > DUR - 0.2: a *= 1 - 0.85 * smooth((t - (DUR - 0.2)) / 0.2)  # blink into the loop
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()

if __name__ == "__main__":
    from multiprocessing import Pool
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "slow", sys.argv[1]], stdin=subprocess.PIPE)
    with Pool(12) as pool:
        for buf in pool.imap(render, range(N), chunksize=4): p.stdin.write(buf)
    p.stdin.close(); p.wait()
    sys.exit(p.returncode)
