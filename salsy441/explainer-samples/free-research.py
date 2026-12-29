"""Sample long explainer (~50 s): "collect your nos". Black stage, white silhouettes, one new drawing per sentence.
Run: python -B free-research.py <output-folder-outside-the-repo>   (ffmpeg on PATH)
Free tools only: edge-tts voice, PIL + numpy picture, ffmpeg synth sound."""
import math, os, random, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "story-counter"))
from make import speak, seconds, FF, FP, run

W, H, FPS, S = 1080, 1920, 30, 2
GROUND = 1340
LINES = [
    "The best seller in the room has usually been rejected the most.",
    "Most people think great sellers just know the perfect words.",
    "So they wait, and rewrite the pitch again and again.",
    "Now picture two people selling the same thing.",
    "The first one asks three people. All three say no.",
    "They decide the product is bad, and quit.",
    "The second one asks thirty.",
    "Twenty seven say no.",
    "But every no comes with a reason.",
    "Too expensive. Too slow. Not what I need.",
    "So they change the price, the promise, and who they ask.",
    "Then people start saying yes, and they know why.",
    "This happens because rejection is free research.",
    "Some ideas really are bad. Asking is how you find out early.",
    "So don't just count your nos. Collect them.",
]

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def smooth(v): v = clamp(v); return v * v * (3 - 2 * v)
def back(v): v = clamp(v) - 1; return 1 + 2.7 * v ** 3 + 1.7 * v ** 2
def mix(a, b, k): return a + (b - a) * k

_fonts = {}
def font(sz, name="ariblk.ttf"):
    sz = max(2, int(sz))
    if (sz, name) not in _fonts: _fonts[(sz, name)] = ImageFont.truetype("C:\\Windows\\Fonts\\" + name, sz)
    return _fonts[(sz, name)]

class Pen:
    """Greyscale drawing in 1080x1920 units on a 2x canvas."""
    def __init__(self):
        self.im = Image.new("L", (W * S, H * S), 0)
        self.d = ImageDraw.Draw(self.im)
    def box(self, x0, y0, x1, y1, r=0, fill=None, line=None, w=0):
        if x1 - x0 < 1 or y1 - y0 < 1: return
        self.d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), min(r, (x1 - x0) / 2, (y1 - y0) / 2) * S, fill=fill, outline=line, width=int(w * S))
    def dot(self, x, y, r, fill=None, line=None, w=0):
        if r < 1: return
        self.d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=fill, outline=line, width=int(w * S))
    def line(self, pts, fill=255, w=6):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=max(1, int(w * S)), joint="curve")
        for x, y in (pts[0], pts[-1]): self.dot(x, y, w / 2, fill=fill)
    def poly(self, pts, fill=255): self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    def text(self, x, y, s, size=40, fill=255, space=0):
        f = font(size * S)
        if not space:
            self.d.text((x * S, y * S), s, font=f, fill=fill, anchor="mm"); return
        total = sum(self.d.textlength(c, font=f) for c in s) + space * S * (len(s) - 1)
        cx = x * S - total / 2
        for c in s:
            self.d.text((cx, y * S), c, font=f, fill=fill, anchor="lm"); cx += self.d.textlength(c, font=f) + space * S
    def label(self, x, y, s, k=1.0, size=40):  # small letter-spaced tag in a pill
        if k <= 0.05: return
        f = font(size * S)
        wd = (sum(self.d.textlength(c, font=f) for c in s) / S + 5 * (len(s) - 1)) * min(k, 1.05) + 60
        self.box(x - wd / 2, y - 42 * k, x + wd / 2, y + 42 * k, 42, fill=240)
        if k > .85: self.text(x, y, s, size, 0, 5)

    # ---- characters and props ----
    def person(self, x, y=GROUND, s=1.0, tone=255, arms=((-95, -105), (95, -105)), lean=0.0, sit=0.0):
        """x = centre, y = feet."""
        h = 250 * s * (1 - .3 * sit)
        top = y - h; tx = x + lean * s
        sh = 66 * s
        self.poly([(tx - sh * .55, top), (tx + sh * .55, top), (x + 70 * s, y), (x - 70 * s, y)], tone)
        self.box(tx - sh, top - 6 * s, tx + sh, top + 110 * s, 55 * s, fill=tone)
        self.box(x - 72 * s, y - 60 * s, x + 72 * s, y, 26 * s, fill=tone)
        for side, (ax, ay) in zip((-1, 1), arms):
            a = (tx + side * 52 * s, top + 34 * s); b = (tx + ax * s, y + ay * s * (1 - .3 * sit))
            mid = ((a[0] + b[0]) / 2 + side * 16 * s, (a[1] + b[1]) / 2 + 8 * s)
            self.line([a, mid, b], tone, 30 * s)
        self.dot(tx + lean * s * .4, top - 66 * s + sit * 22 * s, 52 * s, fill=tone)
    def product(self, x, y, s=1.0, tone=255):
        self.box(x - 55 * s, y - 55 * s, x + 55 * s, y + 55 * s, 14 * s, line=tone, w=7 * s)
        self.line([(x - 55 * s, y - 14 * s), (x + 55 * s, y - 14 * s)], tone, 6 * s)
        self.line([(x, y - 55 * s), (x, y - 14 * s)], tone, 6 * s)
    def cross(self, x, y, r, tone=255, w=14):
        self.line([(x - r, y - r), (x + r, y + r)], tone, w); self.line([(x + r, y - r), (x - r, y + r)], tone, w)
    def check(self, x, y, r, tone=255, w=14):
        self.line([(x - r, y), (x - r * .25, y + r * .7), (x + r, y - r * .65)], tone, w)
    def bubble(self, x, y, wd, ht, tone=255, tail=1, fill=12):
        self.poly([(x - 30 * tail, y + ht / 2 - 6), (x - 80 * tail, y + ht / 2 + 62), (x + 26 * tail, y + ht / 2 - 6)], tone)
        self.box(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 46, fill=fill, line=tone, w=7)
    def paper(self, x, y, s=1.0, tone=255, lines=6, typed=1.0):
        self.box(x - 150 * s, y - 200 * s, x + 150 * s, y + 200 * s, 18 * s, fill=10, line=tone, w=6 * s)
        for i in range(lines):
            p = clamp(typed * lines - i)
            if p > 0: self.line([(x - 110 * s, y - 140 * s + i * 56 * s), (x - 110 * s + (220 - (i % 3) * 45) * s * p, y - 140 * s + i * 56 * s)], 150, 13 * s)
    def counter(self, x, y, title, value, size=150):
        self.text(x, y - size * .72, title, 36, 170, 9)
        self.text(x, y + 16, value, size, 255)

def crowd(i):  # 30 people, 6 x 5
    return 190 + (i % 6) * 140, 700 + (i // 6) * 150

YES = (8, 16, 27)

def draw(p, i, u, D, t):
    """i = sentence, u = seconds inside it, D = its length."""
    k = back(u / .35)
    if i == 0:
        m = smooth(u / (D * .85))
        p.counter(540, 390, "EXAMPLE SALES", f"${int(48200 * m ** 1.6):,}")
        n = 1 + int(m * 8)
        for j in range(n):
            x, y = 370 + j * 56, GROUND - j * 62
            p.box(x, y - 58, x + 150, y, 10, fill=20, line=255 if j == n - 1 else 130, w=5)
            p.text(x + 75, y - 28, "NO", 36, 255 if j == n - 1 else 150)
        p.person(445 + (n - 1) * 56, GROUND - n * 62, .72, arms=((-120, -270), (120, -270)) if m > .9 else ((-95, -105), (95, -105)))
        p.person(205, GROUND, .72, 105)
        p.text(205, GROUND + 60, "NOS: 0", 32, 130, 4)
        p.text(620, GROUND + 60, f"NOS: {int(m * 214)}", 32, 255, 4)
    elif i == 1:
        p.label(540, 420, "MOST PEOPLE THINK", k)
        p.bubble(600, 660, 620 * k, 290 * k)
        for j in range(3):
            q = clamp((u - .5 - j * .35) / .5)
            if q: p.line([(380, 600 + j * 62), (380 + 440 * q - j * 40, 600 + j * 62)], 255, 22)
        for j, (sx, sy, r) in enumerate(((190, 560, 26), (930, 480, 20), (900, 860, 32))):
            a = r * back((u - .8 - j * .2) / .3) * (1 + .15 * math.sin(t * 6 + j))
            if a > 2: p.poly([(sx, sy - a * 1.8), (sx + a * .35, sy - a * .35), (sx + a * 1.8, sy), (sx + a * .35, sy + a * .35), (sx, sy + a * 1.8), (sx - a * .35, sy + a * .35), (sx - a * 1.8, sy), (sx - a * .35, sy - a * .35)])
        p.person(400, GROUND, 1.25, arms=((-95, -105), (150, -250)))
    elif i == 2:
        n = 1 + int(smooth(u / D) * 46)
        p.counter(540, 460, "DRAFT", str(n), 130)
        p.paper(640, 860, 1.05, typed=(u * 1.5) % 1)
        p.person(270, GROUND, 1.05, arms=((-90, -90), (190, -230 + math.sin(t * 17) * 16)), lean=30)
        rnd = random.Random(7)
        for j in range(min(n // 2, 22)):
            x, y, r = rnd.uniform(430, 990), GROUND - 34 - rnd.random() * 30 * (j / 10), rnd.uniform(26, 36)
            p.poly([(x + math.cos(a) * r * (1 if a % 2 < 1 else .74), y + math.sin(a) * r * (1 if a % 2 < 1 else .74)) for a in [q * .7 + j for q in range(9)]], 170)
    elif i == 3:
        dx = 300 * (1 - smooth(u / .6))
        for side, name in ((-1, "FIRST"), (1, "SECOND")):
            x = 540 + side * (260 + dx)
            p.person(x, GROUND, 1.05, arms=((-70, -200), (70, -200)))
            p.product(x, GROUND - 190, 1.0 * k, 90)
            p.product(x, 800 + math.sin(t * 3) * 8, 1.1 * k)
            p.label(x, GROUND + 80, name, back((u - .7) / .3), 34)
        if u > 1.2:
            p.line([(505, 786), (575, 786)], 255, 12); p.line([(505, 818), (575, 818)], 255, 12)
            p.text(540, 610, "SAME PRODUCT", 36, 190, 8)
    elif i == 4:
        p.person(190, GROUND, .95, arms=((-90, -105), (150, -190)))
        p.product(350, GROUND - 180, .6)
        for j, x in enumerate((540, 740, 940)):
            if u > .2 + j * .18: p.person(x, GROUND, .7, 150)
            at = D * .55 + j * .3
            if u > at:
                q = back((u - at) / .25)
                p.bubble(x, GROUND - 400, 170 * q, 130 * q, fill=0)
                p.text(x, GROUND - 400, "NO", 62 * q)
        p.counter(540, 480, "ASKED", str(int(clamp((u - .3) / (D * .4)) * 3)), 130)
    elif i == 5:
        fall = smooth(u / .9)
        p.person(430, GROUND, 1.2, int(mix(255, 135, fall)), arms=((-110, -40), (110, -40)), lean=mix(0, 55, fall), sit=fall)
        p.product(760, mix(820, GROUND - 58, clamp(u / .7) ** 2), 1.0, int(mix(255, 100, fall)))
        if u > D * .55:
            q = back((u - D * .55) / .3)
            p.cross(760, GROUND - 58, 90 * q, 255, 20)
            p.label(540, 560, "QUIT", q, 70)
    elif i == 6:
        n = int(clamp(u / (D * .8)) * 30)
        p.counter(540, 440, "ASKED", str(n), 130)
        for j in range(n):
            x, y = crowd(j); p.person(x, y + 60, .34, 190)
    elif i == 7:
        n = int(clamp(u / (D * .85)) * 27)
        p.counter(540, 440, "NO", str(n), 130)
        order = [j for j in range(30) if j not in YES]
        crossed = set(order[:n])
        for j in range(30):
            x, y = crowd(j); p.person(x, y + 60, .34, 70 if j in crossed else 190)
            if j in crossed: p.cross(x, y, 34, 255, 9)
    elif i == 8:
        p.text(540, 470, "REASONS", 36, 170, 9)
        p.paper(540, 950, 1.25, typed=u / D)
        rnd = random.Random(3)
        for j in range(14):
            sx, sy = (rnd.choice((-80, 1160)), rnd.uniform(400, 1300))
            q = smooth((u - j * .11) / .7)
            if 0 < q < 1:
                x, y = mix(sx, 540, q), mix(sy, 900, q) - math.sin(q * math.pi) * 120
                p.bubble(x, y, 120, 84, fill=0); p.text(x, y, "...", 44)
    elif i == 9:
        for j, (word, at) in enumerate((("TOO EXPENSIVE", 0.0), ("TOO SLOW", .34), ("NOT WHAT I NEED", .62))):
            a = at * D
            if u < a: continue
            q = back((u - a) / .28); y = 520 + j * 320; x = 590 if j % 2 == 0 else 490
            p.bubble(x, y, 720 * q, 190 * q, tail=1 if j % 2 else -1)
            p.text(x, y, word, 50 * q)
            p.person(130 if j % 2 == 0 else 950, y + 160, .5, 140)
    elif i == 10:
        a, b, c = 0.0, D * .42, D * .68
        if u >= a:  # price tag
            q = back((u - a) / .3); x, y = 250, 700
            p.poly([(x - 130 * q, y), (x - 70 * q, y - 90 * q), (x + 130 * q, y - 90 * q), (x + 130 * q, y + 90 * q), (x - 70 * q, y + 90 * q)], 255)
            p.dot(x - 75 * q, y, 14 * q, fill=0)
            p.text(x + 30, y, "$99" if u < .9 else "$49", 62 * q, 0)
            p.label(x, 890, "PRICE", q, 34)
        if u >= b:  # promise
            q = back((u - b) / .3); x, y = 820, 700
            p.bubble(x, y - 10, 270 * q, 180 * q)
            p.check(x, y - 10, 55 * q, 255, 16)
            p.label(x, 890, "PROMISE", q, 34)
        if u >= c:  # who
            q = back((u - c) / .3); x, y = 540, 1140
            for r in (170, 115, 60): p.dot(x, y, r * q, line=255, w=9)
            p.person(x, y + 62 * q, .34 * q)
            p.label(x, 1400, "WHO", q, 34)
    elif i == 11:
        n = 0
        for m, j in enumerate(YES):
            if u > .5 + m * .45: n += 1
        p.counter(540, 440, "YES", str(n), 150)
        for j in range(30):
            x, y = crowd(j)
            if j in YES[:n]:
                q = back((u - .5 - YES.index(j) * .45) / .3)
                p.dot(x, y + 5, 78 * q, line=255, w=8)
                p.person(x, y + 60, .34 + .08 * q, 255, arms=((-110, -300), (110, -300)))
                p.check(x + 55, y - 62, 26 * q, 255, 11)
            else:
                p.person(x, y + 60, .34, 55)
    elif i == 12:
        x, y = 540 + math.sin(t * 1.7) * 130, 800 + math.cos(t * 2.1) * 50
        rnd = random.Random(11)
        for j in range(24):
            nx, ny = 180 + (j % 4) * 240 + rnd.uniform(-30, 30), 520 + (j // 4) * 120
            near = math.hypot(nx - x, ny - y) < 190
            p.text(nx, ny, "NO", 62 if near else 38, 255 if near else 60)
        p.dot(x, y, 195 * k, line=255, w=20)
        p.line([(x + 140 * k, y + 140 * k), (x + 270 * k, y + 270 * k)], 255, 44)
        p.label(540, 1310, "FREE RESEARCH", back((u - 1.0) / .3), 46)
    elif i == 13:
        early = u > D * .42
        p.text(540, 380, "FIND OUT", 36, 170, 9)
        for j in range(12):
            x, y = 204 + (j % 4) * 224, 620 + (j // 4) * 200
            hit = early and j == 0
            p.box(x - 90, y - 75, x + 90, y + 75, 18, fill=235 if hit else 8, line=120, w=5)
            p.box(x - 90, y - 75, x + 90, y - 40, 14, fill=130)
            p.text(x, y + 18, f"M{j + 1}", 44, 0 if hit else 140)
        if early:
            q = back((u - D * .42) / .3)
            p.dot(204, 620, 135 * q, line=255, w=10)
            p.label(430, 520 - 25 * q, "MONTH ONE", q, 34)
        p.person(540 + 260 * smooth(u / D), GROUND + 60, .8, arms=((-95, -105), (110, -240)))
    else:
        jx0, jx1, jy0, jy1 = 310, 770, 640, GROUND
        p.box(jx0, jy0, jx1, jy1, 60, line=255, w=10)
        p.box(jx0 + 50, jy0 - 56, jx1 - 50, jy0, 16, fill=255)
        rnd = random.Random(5)
        n = int(smooth(u / (D * .9)) * 44)
        for j in range(n):
            col, row = j % 4, j // 4
            x = jx0 + 75 + col * 103 + rnd.uniform(-9, 9); y = jy1 - 40 - row * 56
            if j == n - 1: y -= 180 * (1 - clamp((u * 30 % 3) / 3))
            p.box(x - 48, y - 25, x + 48, y + 25, 8, fill=int(rnd.uniform(150, 235)))
            p.text(x, y, "NO", 30, 0)
        p.person(150, GROUND, .8, arms=((-95, -105), (170, -330)))
        p.label(540, 470, "COLLECT THEM", back((u - D * .55) / .35), 56)

# ---------- stage ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_base = 3 + 11 * np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 980) / 760) ** 2))
_cone = np.exp(-(((xx - 540) / (90 + yy * .22)) ** 2)) * np.clip(yy / 260, 0, 1) * np.clip((GROUND + 40 - yy) / 120, 0, 1)
STAGE = Image.fromarray((_base + 17 * _cone).clip(0, 255).astype(np.uint8), "L")
_g = ImageDraw.Draw(STAGE)
for _x in range(0, W, 46): _g.line([(_x, GROUND + 2), (_x + 24, GROUND + 2)], fill=70, width=3)

TIMES = []  # (start, length), filled from the voice takes

def render(job):
    f, times = job
    t = f / FPS
    i = max(n for n, (s, _) in enumerate(times) if t >= s)
    start, D = times[i]
    u = t - start
    pen = Pen()
    draw(pen, i, u, D, t)
    fg = pen.im.reduce(S)
    z = 1 + .035 * clamp(u / D)  # slow push-in
    if z > 1.001:
        fg = fg.transform((W, H), Image.AFFINE, (1 / z, 0, 540 * (1 - 1 / z), 0, 1 / z, 960 * (1 - 1 / z)), resample=Image.BICUBIC)
    glow = fg.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BILINEAR)
    img = ImageChops.add(STAGE, glow.point(lambda v: int(v * .55)))
    img = ImageChops.lighter(img, fg)
    black = ImageDraw.Draw(img)
    # dark details drawn on white shapes must stay dark
    mask = fg.point(lambda v: 255 if v > 4 else 0)
    img.paste(fg, (0, 0), mask)
    if i and u < .14: img = img.point(lambda v: int(v * (.25 + .75 * u / .14)))
    return img.tobytes()

def main():
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
    wavs, times, t = [], [], 0.0
    for i, ln in enumerate(LINES):
        mp3, wav = os.path.join(out, f"v{i:02}.mp3"), os.path.join(out, f"v{i:02}.wav")
        speak(ln, mp3)
        trim = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"
        run(FF, "-y", "-v", "error", "-i", mp3, "-af", trim + ",atempo=1.06", "-ar", "44100", wav)
        length = seconds(wav) + (.3 if i < len(LINES) - 1 else .9)
        wavs += ["-i", wav]; times.append((t, length)); t += length
    total = t
    N = int(total * FPS)

    silent = os.path.join(out, "picture.mp4")
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-an", "-vf", "noise=alls=4:allf=t", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium", silent], stdin=subprocess.PIPE)
    with Pool(12) as pool:
        for buf in pool.imap(render, ((f, times) for f in range(N)), chunksize=3): p.stdin.write(buf)
    p.stdin.close(); p.wait()
    assert p.returncode == 0

    voice = [f"[{i+1}]adelay={int(s*1000)}|{int(s*1000)}[a{i}]" for i, (s, _) in enumerate(times)]
    hits = "+".join(f"between(t,{s:.2f},{s+.35:.2f})*exp(-14*(t-{s:.2f}))" for s, _ in times[1:])
    synth = [
        "0.05*(sin(2*PI*55*t)+0.6*sin(2*PI*82.4*t)+0.4*sin(2*PI*110*t))*(0.8+0.2*sin(2*PI*0.25*t))",  # low pad
        f"0.35*sin(2*PI*70*t)*({hits})",                                                             # soft hit per picture
    ]
    lavfi = []
    for e in synth: lavfi += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", f"aevalsrc='{e}':s=44100"]
    n = len(times)
    graph = ";".join(voice) + ";" + "".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0:duration=longest,volume=1.6[vo];" \
        f"[vo][{n+1}:a][{n+2}:a]amix=inputs=3:normalize=0:duration=longest,afade=t=out:st={total-.5:.2f}:d=0.5,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100,atrim=0:{total:.2f}[aout]"
    final = os.path.join(out, "free-research.mp4")
    run(FF, "-y", "-v", "error", "-i", silent, *wavs, *lavfi, "-filter_complex", graph, "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final)
    run(FF, "-v", "error", "-i", final, "-f", "null", "-")
    run(FP, "-v", "error", "-show_entries", "stream=codec_type,width,height,duration", "-of", "csv=p=0", final)
    picks = "+".join(f"eq(n,{int((s + d * .88) * FPS)})" for s, d in times)
    run(FF, "-y", "-v", "error", "-i", final, "-vf", f"select='{picks}',scale=360:640,tile=5x3", "-frames:v", "1", os.path.join(out, "sheet.png"))
    os.remove(silent)
    print("OK", final, round(total, 1))

if __name__ == "__main__":
    main()
