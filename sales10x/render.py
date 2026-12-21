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

SCENES = [
 (0,  ["Most|s salespeople|h", "lose|b the|s deal|b", "before|s it|s even|s starts.|i"]),
 (9,  ["They|s set|s small|i goals.|i", "They|s hit|s them.|i", "And|s they|s still|s wonder|s", "why|s they're|s broke.|b"]),
 (23, ["Try|B this|s", "INSTEAD.|h"]),
 (26, ["Set|s a|s target|s", "10X|g |- bigger.|i", "Then|s take|s 10X|b |- the|s", "action.|i"]),
 (38, ["Five|s calls|s", "becomes|s 50.|g", "One|s follow-up|s", "becomes|s 10.|g"]),
 (46, ["Because|s the|s money|i isn't|s", "in|s the|s first|s call.|b", "It's|s in|s the|s fifth.|i", "The|s seventh.|i", "The|s tenth.|g"]),
 (62, ["Your|s biggest|s problem|i", "isn't|s the|s price.|b", "It's|s that|s nobody|b", "knows|s you|s exist.|i"]),
 (74, ["So|s get|s seen.|g", "Everywhere.|h", "Every|s single|s day.|b"]),
 (81, ["Average|i is|s a|s", "failing|b formula.|b", "Go|s 10X|g |- or|s go|s home.|i"]),
 (92, ["Follow|s for|s more", "sales|g rules.|g"]),
]

def build_layouts():
    lays = []
    idx = 0
    for si, (start, lines) in enumerate(SCENES):
        assert idx == start, (si, idx, start)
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
            y += amax + dmax * 0.35 + 6
        lays.append(L)
    assert idx == len(WORDS), (idx, len(WORDS))
    return lays

LAYOUTS = build_layouts()
SCENE_T = [max(0, T(s) - 0.08) for s, _ in SCENES]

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

GROUND = 1640
def step_xy(k):
    if k <= 0: return 255, GROUND
    if k >= 10: return 905, GROUND - 360
    return 300 + (k - 0.5) * 60, GROUND - 36 * k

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

# ---------- drawing primitives ----------
def limb(d, p, ang, ln, wd, col, end_col=None, end_r=0):
    a = math.radians(ang)
    e = (p[0] + math.sin(a) * ln, p[1] + math.cos(a) * ln)
    d.line(S2(p[0], p[1], e[0], e[1]), fill=col, width=int(wd * S))
    r = wd / 2
    d.ellipse(S2(p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=col)
    d.ellipse(S2(e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=col)
    if end_col:
        d.ellipse(S2(e[0] - end_r, e[1] - end_r, e[0] + end_r, e[1] + end_r), fill=end_col)
    return e

GREEN = (40, 122, 72); GREEN_D = (30, 98, 58); SKIN = (236, 186, 142); HAIR = (60, 40, 30)
PANTS = (44, 52, 66); SHOE = (30, 30, 34)

def draw_char(d, x, y, P):
    lean = P.get("lean", 0)
    sw = P.get("swing", 0)
    # shadow
    d.ellipse(S2(x - 60, y - 9, x + 60, y + 9), fill=(0, 0, 0, 40) if False else (205, 200, 192))
    y = y - P.get("jump", 0)
    hip = (x, y - 112)
    for side, base in ((-1, -5), (1, 5)):
        e = limb(d, hip, base + side * sw, 104, 28, PANTS)
        d.rounded_rectangle(S2(e[0] - 18 + side * 2, e[1] - 6, e[0] + 22 + side * 2, e[1] + 10), radius=8 * S, fill=SHOE)
    sh_y = hip[1] - 118
    cx = x + lean * 0.3
    # torso
    d.rounded_rectangle(S2(cx - 44, sh_y - 6, cx + 44, hip[1] + 14), radius=26 * S, fill=GREEN)
    d.rectangle(S2(cx - 44, hip[1] - 4, cx + 44, hip[1] + 14), fill=PANTS)
    # arms
    aL, aR = P.get("aL", 20), P.get("aR", 20)
    hand_r = 14
    eL = limb(d, (cx - 38, sh_y + 14), -aL, 100, 26, GREEN_D, SKIN, hand_r)
    eR = limb(d, (cx + 38, sh_y + 14), aR, 100, 26, GREEN_D, SKIN, hand_r)
    if P.get("phone"):
        d.rounded_rectangle(S2(eR[0] - 6, eR[1] - 30, eR[0] + 14, eR[1] + 2), radius=4 * S, fill=(60, 120, 230))
    # neck + head
    hx, hy = cx + lean * 0.5, sh_y - 52
    d.rectangle(S2(hx - 11, sh_y - 16, hx + 11, sh_y + 4), fill=SKIN)
    d.ellipse(S2(hx - 50, hy - 4, hx - 36, hy + 16), fill=SKIN)
    d.ellipse(S2(hx + 36, hy - 4, hx + 50, hy + 16), fill=SKIN)
    d.ellipse(S2(hx - 44, hy - 46, hx + 44, hy + 46), fill=SKIN)
    d.chord(S2(hx - 46, hy - 50, hx + 46, hy + 22), 180, 360, fill=HAIR)
    d.ellipse(S2(hx - 46, hy - 30, hx - 30, hy - 4), fill=HAIR)
    d.ellipse(S2(hx + 30, hy - 30, hx + 46, hy - 4), fill=HAIR)
    mood = P.get("mood", "happy")
    ex = P.get("look", 0)
    for s in (-1, 1):
        d.ellipse(S2(hx + s * 16 + ex - 5, hy + 2, hx + s * 16 + ex + 5, hy + 13), fill=(30, 25, 25))
    if mood == "sad":
        for s in (-1, 1):
            d.line(S2(hx + s * 9 + ex, hy - 6, hx + s * 24 + ex, hy - 1), fill=HAIR, width=4 * S)
        d.arc(S2(hx - 14 + ex, hy + 22, hx + 14 + ex, hy + 40), 200, 340, fill=(120, 40, 40), width=4 * S)
    elif mood == "neutral":
        d.line(S2(hx - 10 + ex, hy + 28, hx + 10 + ex, hy + 28), fill=(120, 40, 40), width=4 * S)
    else:
        d.chord(S2(hx - 16 + ex, hy + 12, hx + 16 + ex, hy + 36), 0, 180, fill=(150, 45, 45))
    return hx, hy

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

def block(d, x0, x1, top, bottom):
    d.rectangle(S2(x0, top, x1, bottom), fill=(205, 160, 105))
    d.rectangle(S2(x0, top, x1, top + 8), fill=(226, 188, 135))
    d.rectangle(S2(x1 - 8, top, x1, bottom), fill=(176, 130, 80))
    for k in range(1, 3):
        yy = top + (bottom - top) * k / 3
        if bottom - top > 30:
            d.line(S2(x0 + 6, yy, x1 - 12, yy), fill=(190, 145, 92), width=2 * S)

def stairs(d, t, t0):
    for k in range(1, 11):
        u = ease((t - t0 - (k - 1) * 0.07) / 0.35)
        if u <= 0: continue
        if k < 10: x0, x1 = 300 + (k - 1) * 60, 300 + k * 60
        else: x0, x1 = 840, 1080
        top = GROUND - 36 * k * u
        block(d, x0, x1, top, GROUND)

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

# ---------- character timeline ----------
CLIMB = []  # (t_start, from_step, to_step)
def build_climb():
    c = [(T(37) + 0.1, 0, 1)]
    seq = [(T(38), 2), (T(41), 3), (T(43), 4), (T(53), 5), (T(57), 6), (T(57) + 0.35, 7),
           (T(59), 8), (T(59) + 0.35, 9), (T(61), 10)]
    prev = 1
    for tt, k in seq:
        c.append((tt, prev, k)); prev = k
    return c
CLIMB = build_climb()

def char_state(t):
    P = {"mood": "happy", "aL": 25, "aR": 25}
    x, y = 200, GROUND
    if t < T(13):
        pass
    elif t < T(23):
        u = ease((t - T(13)) / (T(15) + 0.3 - T(13)))
        x = lerp(200, 395, u)
        if 0 < u < 1: P["swing"] = math.sin((t - T(13)) * 14) * 22
        if t > T(15):
            P["aR"] = lerp(25, 150, ease((t - T(15)) / 0.25))
        if t > T(18):
            P["mood"] = "neutral"; P["aR"] = lerp(150, 25, ease((t - T(18)) / 0.3))
        if t > T(22) - 0.05:
            P["mood"] = "sad"; P["aL"] = P["aR"] = 6; P["lean"] = 0
    if T(9) <= t < T(13):
        P["look"] = 6
    if t >= T(23):
        x = 200
        P["mood"] = "neutral" if t < T(25) else "happy"
        P["aL"] = P["aR"] = 25
        if t > T(25): P["aR"] = 25 + 110 * math.sin(clamp((t - T(25)) / 0.6) * math.pi)
    # walk to stairs + climb
    if t >= T(37) - 0.5:
        if t < T(37) + 0.1:
            u = ease((t - (T(37) - 0.5)) / 0.6); x = lerp(200, 255, u); P["swing"] = math.sin(t * 14) * 20
        else: x = 255
        step_now = 0
        for ts, a, b in CLIMB:
            if t >= ts:
                u = clamp((t - ts) / 0.32)
                (xa, ya), (xb, yb) = step_xy(a), step_xy(b)
                x = lerp(xa, xb, ease(u)); y = lerp(ya, yb, ease(u)) - math.sin(u * math.pi) * 22
                if u < 1: P["swing"] = math.sin(u * math.pi * 2) * 18
                step_now = b
        if T(52) <= t < T(61): P["phone"] = True; P["aR"] = 150
    if t >= T(61):
        P["phone"] = False
        u = clamp((t - T(61)) / 0.3)
        P["aL"] = P["aR"] = lerp(25, 155, u); P["mood"] = "happy"
    if t >= T(62):
        P["aL"] = P["aR"] = 25
    if T(68) <= t < T(76):
        P["mood"] = "neutral"; P["aL"] = P["aR"] = 12
    if T(76) <= t < T(81):
        P["aL"] = 30; P["aR"] = 140 + 20 * math.sin((t - T(76)) * 9)
    if t >= T(86) and t < T(92):
        ph = (t - T(86)) * 2.4
        P["jump"] = abs(math.sin(ph * math.pi)) * 45
        P["aL"] = P["aR"] = 160
    if t >= T(92):
        P["aL"] = 25; P["aR"] = 140 + 25 * math.sin((t - T(92)) * 8)
    return x, y, P

# ---------- frame ----------
def render(t):
    im = BG.copy()
    d = ImageDraw.Draw(im, "RGBA")
    # small goal flag (scene 2)
    if T(11) <= t < T(23):
        sc = pop(t, T(11))
        if t > T(22): sc *= 1 - ease((t - T(22)) / 0.4) * 0.0
        flag(d, 470, GROUND, 130, "GOAL", (150, 150, 160), sc, t, size=26)
    # stairs + big flag
    if t >= T(28):
        stairs(d, t, T(28))
        col = (38, 140, 80) if t >= T(61) else (184, 51, 46)
        txt = "DEAL WON" if t >= T(61) else "10X"
        if t >= T(81): txt = "10X"
        sc = pop(t, T(29) + 0.2)
        flag(d, 1040, GROUND - 360, 480, txt, col, sc, t, size=50)
    # left tags scene 5
    if T(39) <= t < T(46):
        n = 5 if t < T(41) else int(lerp(5, 50, ease((t - T(41)) / 0.6)))
        tag(d, 175, 1040, f"CALLS  {n}", (47, 111, 223), sc=pop(t, T(39)), icon=" ")
        if t >= T(42):
            n2 = 1 if t < T(45) else int(lerp(1, 10, ease((t - T(45)) / 0.5)))
            tag(d, 190, 1130, f"FOLLOW-UPS  {n2}", (224, 165, 38), sc=pop(t, T(42)), icon=" ")
    # call bubbles scene 6
    cx, cy, P = char_state(t)
    if T(52) <= t < T(62):
        for tt, txt, colr in ((T(52), "CALL #1: NO", (150, 150, 160)), (T(57), "CALL #5: NO", (150, 150, 160)),
                              (T(59), "CALL #7: MAYBE", (224, 165, 38)), (T(61), "CALL #10  YES!", (38, 140, 80))):
            nxt = [T(57), T(59), T(61), 99][[T(52), T(57), T(59), T(61)].index(tt)]
            if tt <= t < nxt:
                tag(d, max(170, cx - 230), cy - 330, txt, colr, sc=pop(t, tt), size=36)
    # price tag strike scene 7
    if T(67) <= t < T(74):
        sc = pop(t, T(67))
        tag(d, 200, 1100, "PRICE", (184, 51, 46), sc=sc, size=44)
        if t > T(67) + 0.3:
            u = ease((t - T(67) - 0.3) / 0.25)
            d.line(S2(95, 1125, lerp(95, 305, u), lerp(1125, 1075, u)), fill=(30, 30, 30), width=9 * S)
    # everywhere icons scene 8
    if T(77) <= t < T(81):
        items = [("CALLS", (47, 111, 223), 150, 960), ("EMAIL", (224, 165, 38), 170, 1060), ("VIDEO", (184, 51, 46), 140, 1160),
                 ("SOCIAL", (160, 80, 200), 190, 1260), ("DMs", (38, 140, 80), 560, 980), ("EVENTS", (60, 60, 70), 560, 1080)]
        for i, (txt, c, x, y) in enumerate(items):
            tag(d, x, y, txt, c, sc=pop(t, T(77) + i * 0.09), size=34)
    if T(78) <= t < T(81):
        days = ["M", "T", "W", "T", "F", "S", "S"]
        for i, dd in enumerate(days):
            t0 = T(78) + i * ((T(80) + 0.3 - T(78)) / 7)
            sc = pop(t, t0)
            if sc > 0:
                x = 135 + i * 135
                tag(d, x, 1770, dd, (38, 140, 80), sc=sc, size=40)
    # average scene 9
    if T(81) <= t < T(92):
        sc = pop(t, T(81))
        fall = clamp((t - T(85) - 0.2) / 0.7)
        yy = 1100 + fall * fall * 700
        if yy < 1900:
            tag(d, 190, yy, "AVERAGE", (130, 130, 138), sc=sc, size=46)
            if t > T(84):
                u = ease((t - T(84)) / 0.2)
                d.line(S2(60, yy - 45 * u, 60 + 260 * u, yy + 45 * u), fill=(200, 40, 40), width=12 * S)
                d.line(S2(60, yy + 45 * u, 60 + 260 * u, yy - 45 * u), fill=(200, 40, 40), width=12 * S)
    # dim overlay before character for "nobody knows"
    dim = 0.0
    if T(68) <= t < T(76) + 0.4:
        dim = ease((t - T(68)) / 0.4) * (1 - ease((t - T(76)) / 0.4)) * 0.5
    if dim > 0:
        d.rectangle((0, 0, W_ * S, H_ * S), fill=(20, 22, 30, int(255 * dim)))
    # spotlight
    if T(76) <= t < T(81):
        a = ease((t - T(76)) / 0.3) * 70
        d.polygon(S2(cx - 30, 880, cx + 30, 880, cx + 190, cy + 10, cx - 190, cy + 10), fill=(255, 230, 120, int(a)))
    draw_char(d, cx, cy, P)
    if T(22) <= t < T(23):
        tag(d, cx, cy - 400, "$0", (184, 51, 46), sc=pop(t, T(22)), size=48)
    if T(70) <= t < T(76):
        for i, (ox, oy) in enumerate(((-90, -420), (0, -460), (90, -420))):
            tag(d, cx + ox, cy + oy, "?", (60, 60, 70), sc=pop(t, T(70) + i * 0.12), size=40)
    confetti(d, t, T(61) + 0.1, 905, 900, 1)
    confetti(d, t, T(86) + 0.05, 905, 950, 2, 130)
    confetti(d, t, T(91), 540, 900, 3, 110)
    # follow button scene 10
    if t >= T(92):
        tag(d, 540, 1780, "+  FOLLOW", (47, 111, 223), sc=pop(t, T(92) + 0.2), size=56)
    im = im.resize((W_, H_), Image.LANCZOS).convert("RGBA")
    # headline text
    si = 0
    for k, st in enumerate(SCENE_T):
        if t >= st: si = k
    for txt, st, wi, x, y, size in LAYOUTS[si]:
        t0 = T(wi) - 0.03
        if t < t0: continue
        u = clamp((t - t0) / 0.14)
        ti = tok_img(txt, st, size)
        if u < 1:
            ti = ti.copy(); al = ti.getchannel("A").point(lambda v: int(v * u)); ti.putalpha(al)
        im.alpha_composite(ti, (int(x), int(y + (1 - ease(u)) * 16)))
    return im.convert("RGB")

def init():
    global BG
    BG = make_bg()

def frame_bytes(i):
    return render(i / FPS).tobytes()

def events():
    ev = []
    for L in LAYOUTS:
        for txt, st, wi, *_ in L:
            if st in EMPH: ev.append(T(wi))
    ev += [T(11), T(22), T(29) + 0.2, T(39), T(42), T(52), T(57), T(59), T(61), T(67), T(81), T(92) + 0.2]
    ev += [T(77) + i * 0.09 for i in range(6)]
    ev += [T(78) + i * ((T(80) + 0.3 - T(78)) / 7) for i in range(7)]
    return sorted(ev)

if __name__ == "__main__":
    if PREVIEW:
        init()
        for s in PREVIEW.split(","):
            render(float(s)).save(os.path.join(OUT, f"prev_{s}.png"))
        sys.exit()
    json.dump({"dur": DUR, "pops": events(), "big": [T(61) + 0.1, T(86) + 0.05]}, open(os.path.join(OUT, "events.json"), "w"))
    N = int(DUR * FPS)
    p = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          os.path.join(OUT, "video_only.mp4")], stdin=subprocess.PIPE)
    with Pool(max(2, os.cpu_count() - 1), initializer=init) as pool:
        for k, b in enumerate(pool.imap(frame_bytes, range(N), chunksize=4)):
            p.stdin.write(b)
            if k % 150 == 0: print("frame", k, "/", N, flush=True)
    p.stdin.close(); p.wait()
    print("done", N)
