import json, math, random, sys, subprocess, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
FFMPEG = sys.argv[2] if len(sys.argv) > 2 else "ffmpeg"
PREVIEW = os.environ.get("PREVIEW")  # comma list of seconds -> png only
W_, H_ = 1080, 1920
S = 2
FPS = 30
WORDS = json.load(open(os.path.join(OUT, "words.json")))
T = lambda i: WORDS[i]["t"]
DUR = WORDS[-1]["t"] + WORDS[-1]["d"] + 1.6

FD = "C:/Windows/Fonts/"
_fc = {}
def font(kind, size):
    key = (kind, int(size))
    if key in _fc: return _fc[key]
    size = int(size)
    if kind in ("s", "h"):
        f = ImageFont.truetype(FD + "bahnschrift.ttf", size)
        want = b"SemiBold SemiCondensed" if kind == "s" else b"Bold Condensed"
        try:
            names = f.get_variation_names()
            if want in names: f.set_variation_by_name(want)
            else: f.set_variation_by_name(b"Bold")
        except Exception: pass
    elif kind in ("b", "g", "B"):
        f = ImageFont.truetype(FD + "ariblk.ttf", size)
    elif kind == "i":
        f = ImageFont.truetype(FD + "georgiaz.ttf", size)
    elif kind == "tag":
        f = ImageFont.truetype(FD + "arialbd.ttf", size)
    elif kind == "emoji":
        f = ImageFont.truetype(FD + "seguisym.ttf", size)
    _fc[key] = f
    return f

STYLE = {"s": ("s", 62, (45, 45, 45)), "h": ("h", 100, (30, 30, 30)),
         "b": ("b", 100, (184, 51, 46)), "g": ("g", 100, (38, 140, 80)),
         "i": ("i", 96, (35, 35, 35)), "B": ("B", 120, (25, 25, 25))}
EMPH = set("bghB")

def build_layouts():
    lays = []
    idx = 0
    for si, lines in enumerate(SCENES):
        STARTS.append(idx)
        L = []
        y = 250
        for ln in lines:
            toks = []
            for tk in ln.split(" "):
                if "|" in tk: txt, st = tk.split("|")
                else: txt, st = tk, "s"
                toks.append((txt, st, idx)); idx += 1
            def measure(sc):
                items, x = [], 0
                for txt, st, wi in toks:
                    if st == "-": continue
                    kind, sz, col = STYLE[st]
                    f = font(kind, sz * sc)
                    w = f.getlength(txt)
                    asc, desc = f.getmetrics()
                    items.append([txt, st, wi, x, w, asc, desc, sz * sc])
                    x += w + sz * sc * 0.22
                return items, x
            sc = 1.0
            items, wtot = measure(sc)
            if wtot > 960:
                sc = 960 / wtot; items, wtot = measure(sc)
            amax = max(it[5] for it in items); dmax = max(it[6] for it in items)
            for it in items:
                L.append((it[0], it[1], it[2], 70 + it[3], y + amax - it[5], it[7]))
            y += amax + dmax * 0.35 + 18
        lays.append(L)
    assert idx == len(WORDS), (idx, len(WORDS))
    return lays

_tc = {}
def tok_img(txt, st, size):
    key = (txt, st, int(size))
    if key in _tc: return _tc[key]
    kind, _, col = STYLE[st]
    f = font(kind, size)
    asc, desc = f.getmetrics()
    w = int(f.getlength(txt)) + 12
    im = Image.new("RGBA", (w, asc + desc + 6), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), txt, font=f, fill=col + (255,))
    _tc[key] = im
    return im

# ---------- helpers ----------
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def back(u):
    u = clamp(u); c = 1.9
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
def pop(t, t0, d=0.28): return 0.0 if t < t0 else back((t - t0) / d)
def lerp(a, b, u): return a + (b - a) * u

GROUND = 1490
def S2(*v): return [c * S for c in v]

# ---------- background ----------
def make_bg():
    bg = Image.new("RGB", (W_ * S, H_ * S))
    small = Image.new("RGB", (108, 192))
    px = small.load()
    for y in range(192):
        for x in range(108):
            if y * 10 >= GROUND:
                v = 0.0 + (y * 10 - GROUND) / 600
                px[x, y] = (int(236 - 10 * v), int(231 - 10 * v), int(222 - 10 * v))
            else:
                d = math.hypot((x - 54) / 70, (y - 80) / 120)
                v = clamp(d)
                px[x, y] = (int(255 - 22 * v), int(255 - 19 * v), int(255 - 15 * v))
    bg = small.resize((W_ * S, H_ * S), Image.BICUBIC)
    d = ImageDraw.Draw(bg)
    d.line(S2(0, GROUND, W_, GROUND), fill=(214, 207, 196), width=4)
    return bg
BG = None

CS = 1.4; CX = CY = 0
def C2(*v): return [((CX if i % 2 == 0 else CY) + (c - (CX if i % 2 == 0 else CY)) * CS) * S for i, c in enumerate(v)]
BLUE = ((47, 98, 190), (36, 78, 156)); ORANGE = ((214, 120, 40), (178, 96, 28)); GREY = ((140, 144, 152), (116, 120, 128))
def limb(d, p, ang, ln, wd, col, end_col=None, end_r=0):
    a = math.radians(ang)
    e = (p[0] + math.sin(a) * ln, p[1] + math.cos(a) * ln)
    d.line(C2(p[0], p[1], e[0], e[1]), fill=col, width=int(wd * S * CS))
    r = wd / 2
    d.ellipse(C2(p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)
    d.ellipse(C2(e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=col)
    if end_col:
        d.ellipse(C2(e[0] - end_r, e[1] - end_r, e[0] + end_r, e[1] + end_r), fill=end_col)
    return e

GREEN0 = (40, 122, 72); GREEN0_D = (30, 98, 58); SKIN = (236, 186, 142); HAIR0 = (60, 40, 30)
PANTS = (44, 52, 66); SHOE = (30, 30, 34)

def draw_char(d, x, y, P, scale=1.4):
    global CS, CX, CY
    CS, CX, CY = scale, x, y
    GREEN, GREEN_D = P.get("col", (GREEN0, GREEN0_D)); HAIR = P.get("hair", HAIR0)
    lean = P.get("lean", 0)
    sw = P.get("swing", 0)
    # shadow
    d.ellipse(C2(x - 60, y - 9, x + 60, y + 9), fill=(0, 0, 0, 40) if False else (205, 200, 192))
    y = y - P.get("jump", 0)
    hip = (x, y - 112)
    for side, base in ((-1, -5), (1, 5)):
        e = limb(d, hip, base + side * sw, 104, 28, PANTS)
        d.rounded_rectangle(C2(e[0] - 18 + side * 2, e[1] - 6, e[0] + 22 + side * 2, e[1] + 10), radius=8 * S * CS, fill=SHOE)
    sh_y = hip[1] - 118
    cx = x + lean * 0.3
    # torso
    d.rounded_rectangle(C2(cx - 44, sh_y - 6, cx + 44, hip[1] + 14), radius=26 * S * CS, fill=GREEN)
    d.rectangle(C2(cx - 44, hip[1] - 4, cx + 44, hip[1] + 14), fill=PANTS)
    # arms
    aL, aR = P.get("aL", 20), P.get("aR", 20)
    hand_r = 14
    eL = limb(d, (cx - 38, sh_y + 14), -aL, 100, 26, GREEN_D, SKIN, hand_r)
    eR = limb(d, (cx + 38, sh_y + 14), aR, 100, 26, GREEN_D, SKIN, hand_r)
    if P.get("phone"):
        d.rounded_rectangle(C2(eR[0] - 6, eR[1] - 30, eR[0] + 14, eR[1] + 2), radius=4 * S * CS, fill=(60, 120, 230))
    # neck + head
    hx, hy = cx + lean * 0.5, sh_y - 52
    d.rectangle(C2(hx - 11, sh_y - 16, hx + 11, sh_y + 4), fill=SKIN)
    d.ellipse(C2(hx - 50, hy - 4, hx - 36, hy + 16), fill=SKIN)
    d.ellipse(C2(hx + 36, hy - 4, hx + 50, hy + 16), fill=SKIN)
    d.ellipse(C2(hx - 44, hy - 46, hx + 44, hy + 46), fill=SKIN)
    d.chord(C2(hx - 46, hy - 50, hx + 46, hy + 22), 180, 360, fill=HAIR)
    d.ellipse(C2(hx - 46, hy - 30, hx - 30, hy - 4), fill=HAIR)
    d.ellipse(C2(hx + 30, hy - 30, hx + 46, hy - 4), fill=HAIR)
    mood = P.get("mood", "happy")
    ex = P.get("look", 0)
    for s in (-1, 1):
        d.ellipse(C2(hx + s * 16 + ex - 5, hy + 2, hx + s * 16 + ex + 5, hy + 13), fill=(30, 25, 25))
    if mood == "sad":
        for s in (-1, 1):
            d.line(C2(hx + s * 9 + ex, hy - 6, hx + s * 24 + ex, hy - 1), fill=HAIR, width=int(4 * S * CS))
        d.arc(C2(hx - 14 + ex, hy + 22, hx + 14 + ex, hy + 40), 200, 340, fill=(120, 40, 40), width=int(4 * S * CS))
    elif mood == "neutral":
        d.line(C2(hx - 10 + ex, hy + 28, hx + 10 + ex, hy + 28), fill=(120, 40, 40), width=int(4 * S * CS))
    else:
        d.chord(C2(hx - 16 + ex, hy + 12, hx + 16 + ex, hy + 36), 0, 180, fill=(150, 45, 45))
    return CX + (hx - CX) * CS, CY + (hy - CY) * CS

def tag(d, cx, cy, text, bg, fg=(255, 255, 255), sc=1.0, size=34, border=None, icon=None):
    if sc <= 0.02: return
    f = font("tag", size * sc * S)
    tw = f.getlength(text)
    ic = (size * 0.9 * sc * S) if icon else 0
    pw, ph = 20 * sc * S, 12 * sc * S
    w = tw + 2 * pw + (ic + 8 * sc * S if icon else 0)
    h = size * sc * S + 2 * ph
    X, Y = cx * S - w / 2, cy * S - h / 2
    d.rounded_rectangle((X + 4 * S, Y + 5 * S, X + w + 4 * S, Y + h + 5 * S), radius=10 * sc * S, fill=(0, 0, 0, 0) if False else (200, 200, 200))
    d.rounded_rectangle((X, Y, X + w, Y + h), radius=10 * sc * S, fill=bg, outline=border, width=int(3 * S * sc) if border else 0)
    tx = X + pw
    if icon:
        d.ellipse((tx, Y + (h - ic) / 2, tx + ic, Y + (h + ic) / 2), fill=fg)
        fi = font("tag", ic * 0.75)
        d.text((tx + ic / 2, Y + h / 2), icon, font=fi, fill=bg, anchor="mm")
        tx += ic + 8 * sc * S
    d.text((tx, Y + h / 2), text, font=f, fill=fg, anchor="lm")

def flag(d, px, base, height, text, col, sc=1.0, t=0.0, size=44):
    if sc <= 0.02: return
    top = base - height * sc
    d.rectangle(S2(px - 5, top, px + 5, base), fill=(90, 90, 95))
    d.ellipse(S2(px - 10, top - 12, px + 10, top + 8), fill=(220, 170, 40))
    f = font("tag", size * S * sc)
    tw = f.getlength(text) / S + 50 * sc
    fh = size * 1.7 * sc
    pts = []
    n = 12
    for i in range(n + 1):
        u = i / n
        xx = px - 6 - tw * u
        pts.append((xx, top + 6 + math.sin(t * 5 + u * 5) * 7 * u * sc))
    for i in range(n, -1, -1):
        u = i / n
        xx = px - 6 - tw * u
        pts.append((xx, top + 6 + fh + math.sin(t * 5 + u * 5) * 7 * u * sc))
    d.polygon([(a * S, b * S) for a, b in pts], fill=col)
    d.text(((px - 6 - tw / 2) * S, (top + 6 + fh / 2) * S), text, font=f, fill=(255, 255, 255), anchor="mm")

def confetti(d, t, t0, x0, y0, seed, n=90):
    if t < t0 or t > t0 + 3: return
    rnd = random.Random(seed)
    cols = [(220, 60, 60), (40, 140, 80), (60, 120, 230), (240, 180, 40), (160, 80, 200)]
    dt = t - t0
    for i in range(n):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05)
        v = rnd.uniform(500, 1100)
        vx, vy = math.cos(a) * v, math.sin(a) * v
        x = x0 + vx * dt * 0.9
        y = y0 + vy * dt + 900 * dt * dt
        if y > GROUND + 200: continue
        r = rnd.uniform(0, 6.28) + dt * rnd.uniform(4, 10)
        s = rnd.uniform(8, 14)
        pts = [(x + math.cos(r + k * 1.57) * s * (1 if k % 2 else 0.5), y + math.sin(r + k * 1.57) * s * (1 if k % 2 else 0.5)) for k in range(4)]
        d.polygon([(a_ * S, b_ * S) for a_, b_ in pts], fill=rnd.choice(cols))


RED=(184,51,46); GRN=(38,140,80); BLU=(47,111,223); YEL=(224,165,38); DRK=(50,54,64); GRYC=(140,140,150)
def rr(d, x0, y0, x1, y1, r, fill, outline=None, w=0):
    if x1 <= x0 or y1 <= y0: return
    d.rounded_rectangle(S2(x0, y0, x1, y1), radius=min(r, (x1-x0)/2, (y1-y0)/2) * S, fill=fill, outline=outline, width=int(w * S))
def ci(d, x, y, r, fill, outline=None, w=0):
    if r > 0: d.ellipse(S2(x - r, y - r, x + r, y + r), fill=fill, outline=outline, width=int(w * S))
def ln(d, pts, col, w):
    d.line([(a * S, b * S) for a, b in pts], fill=col, width=int(w * S), joint="curve")
    for a, b in pts: ci(d, a, b, w / 2, col)
def poly(d, pts, col): d.polygon([(a * S, b * S) for a, b in pts], fill=col)
def txt(d, x, y, s, size, col, anchor="mm"):
    if size < 2: return
    d.multiline_text((x * S, y * S), s, font=font("tag", size * S), fill=col, anchor=anchor, align="center", spacing=8 * S)
def cross(d, x, y, r, u, col=(200, 40, 40), w=14):
    if u <= 0: return
    a = ease(u * 2); b = ease(u * 2 - 1)
    if a > 0: ln(d, [(x - r, y - r), (x - r + 2 * r * a, y - r + 2 * r * a)], col, w)
    if b > 0: ln(d, [(x + r, y - r), (x + r - 2 * r * b, y - r + 2 * r * b)], col, w)
def bubble(d, cx, cy, s, sc, tail=(0, 0), fill=(255, 255, 255), fg=(40, 40, 45), size=44, thought=False):
    if sc <= 0.02: return
    f = font("tag", size * S * sc)
    b = d.multiline_textbbox((0, 0), s, font=f, spacing=8 * S)
    w = (b[2] - b[0]) / S / 2 + 36 * sc; h = (b[3] - b[1]) / S / 2 + 30 * sc
    edge = (205, 208, 214)
    if thought:
        for u, r in ((0.35, 16), (0.7, 10)):
            ci(d, lerp(cx, tail[0], 0.5 + u / 2), lerp(cy + h, tail[1], u), r * sc, fill, edge, 3)
    else:
        bx = max(cx - w + 60, min(cx + w - 60, tail[0]))
        poly(d, [(bx - 24 * sc, cy + h - 6), (bx + 24 * sc, cy + h - 6), (lerp(bx, tail[0], .9), cy + h + (tail[1] - cy - h) * sc)], edge)
    rr(d, cx - w, cy - h, cx + w, cy + h, 34 * sc, fill, edge, 3)
    d.multiline_text((cx * S, cy * S), s, font=f, fill=fg, anchor="mm", align="center", spacing=8 * S)
def clock(d, x, y, r, ang, sc=1):
    if sc <= 0.02: return
    r *= sc; ci(d, x, y, r, (255, 255, 255), DRK, 9 * sc)
    for k in range(12):
        a = k * math.pi / 6
        ci(d, x + math.sin(a) * r * .78, y - math.cos(a) * r * .78, 4 * sc, DRK)
    a = math.radians(ang); ln(d, [(x, y), (x + math.sin(a) * r * .68, y - math.cos(a) * r * .68)], RED, 8 * sc)
    a /= 12; ln(d, [(x, y), (x + math.sin(a) * r * .45, y - math.cos(a) * r * .45)], DRK, 10 * sc)
def coin(d, x, y, r, sc=1):
    ci(d, x, y, r * sc, (240, 190, 50), (196, 146, 24), 5 * sc); txt(d, x, y, "$", r * 1.2 * sc, (150, 105, 10))
def phone(d, x, y, sc, cold=0.0):
    """x center, y bottom"""
    w, h = 150 * sc, 560 * sc
    rr(d, x - w, y - h, x + w, y, 40 * sc, DRK)
    c = tuple(int(lerp(a, b, cold)) for a, b in zip((250, 250, 252), (186, 220, 244)))
    rr(d, x - w + 14 * sc, y - h + 34 * sc, x + w - 14 * sc, y - 34 * sc, 18 * sc, c)
    if cold > 0:
        for k in range(7):
            xx = x - w + 22 * sc + k * 42 * sc; L = (50 + (k * 37) % 60) * cold * sc
            poly(d, [(xx - 19 * sc, y - h + 30 * sc), (xx + 19 * sc, y - h + 30 * sc), (xx, y - h + 34 * sc + L)], (225, 243, 255))
def walk(t, t0, t1, x0, x1):
    u = clamp((t - t0) / (t1 - t0))
    return lerp(x0, x1, ease(u)), (math.sin((t - t0) * 15) * 24 if 0 < u < 1 else 0)
def dimmer(d, a):
    if a > 0: d.rectangle((0, 0, W_ * S, H_ * S), fill=(20, 22, 30, int(255 * a)))

# ---------- generic runner ----------
SCENES = []; STARTS = []; LAYOUTS = []; SCENE_T = []; WORLD = None; EXTRA_POPS = []; BIG = []; HOOK = False
def setup(scenes, world, pops=(), big=(), hook=False):
    """hook=True: all of scene 0 is on screen from frame 0; each word pulses when spoken"""
    global SCENES, LAYOUTS, SCENE_T, WORLD, EXTRA_POPS, BIG, HOOK
    HOOK = hook
    SCENES = scenes; STARTS.clear(); LAYOUTS = build_layouts()
    SCENE_T = [max(0, T(s) - 0.08) for s in STARTS]
    WORLD = world; EXTRA_POPS = list(pops); BIG = list(big)
def scene(t):
    k = 0
    for i, st in enumerate(SCENE_T):
        if t >= st: k = i
    return k, SCENE_T[k]
def render(t):
    im = BG.copy(); d = ImageDraw.Draw(im, "RGBA")
    si, t0s = scene(t)
    light = WORLD(d, t, si, t0s)
    if t >= SCENE_T[-1]:
        tag(d, 540, 760, "+  FOLLOW", BLU, sc=pop(t, SCENE_T[-1] + .3) * (1 + .04 * math.sin(t * 7)), size=72)
    im = im.resize((W_, H_), Image.LANCZOS).convert("RGBA")
    for s, st, wi, x, y, size in LAYOUTS[si]:
        t0 = T(wi) - 0.03
        full = HOOK and si == 0
        if t < t0 and not full: continue
        u = 1.0 if full else clamp((t - t0) / 0.14)
        ti = tok_img(s, st, size)
        if light:
            a = ti.getchannel("A"); col = STYLE[st][2]
            col = (255, 255, 255) if max(col) < 60 else tuple(min(255, c + 70) for c in col)
            ti = Image.new("RGBA", ti.size, col + (0,)); ti.putalpha(a)
        if u < 1:
            ti = ti.copy(); ti.putalpha(ti.getchannel("A").point(lambda v: int(v * u)))
        if full and 0 < t - t0 < 0.3:
            k = 1 + 0.05 * math.sin((t - t0) / 0.3 * math.pi); w0, h0 = ti.size
            ti = ti.resize((int(w0 * k), int(h0 * k)), Image.LANCZOS)
            x = max(0, x - (ti.width - w0) / 2); y -= (ti.height - h0) / 2
        im.alpha_composite(ti, (int(x), int(y + (1 - ease(u)) * 16)))
    return im.convert("RGB")
def init():
    global BG
    BG = make_bg()
def frame_bytes(i): return render(i / FPS).tobytes()
def events():
    ev = [T(wi) for L in LAYOUTS for _, st, wi, *_ in L if st in EMPH]
    return sorted(ev + EXTRA_POPS + [SCENE_T[-1] + .3])
def main():
    if PREVIEW:
        init()
        for s in PREVIEW.split(","): render(float(s)).save(os.path.join(OUT, f"prev_{float(s):05.2f}.png"))
        return
    json.dump({"dur": DUR, "pops": events(), "big": BIG}, open(os.path.join(OUT, "events.json"), "w"))
    N = int(DUR * FPS)
    p = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          os.path.join(OUT, "video_only.mp4")], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get("RW", max(2, os.cpu_count() - 4))), initializer=init) as pool:
        for k, b in enumerate(pool.imap(frame_bytes, range(N), chunksize=4)): p.stdin.write(b)
    p.stdin.close(); p.wait(); print("done", N)
