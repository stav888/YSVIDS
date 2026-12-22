"""Stick-figure style library (black starfield, white stick figures, big title, tracked small lines).
Day script (render.py) does:  import stick; stick.setup(OUT, scenes, world, cta); then stick.main()
scenes = [(start_sec, small_line_above, [title lines], small_line_below), ...]  (first start must be 0: hook shows at frame 0)
world(d, t) draws figures/props using helpers below. Usage: python render.py <outdir> [ffmpeg]; PREVIEW=0,3 writes PNGs."""
import json, math, random, sys, subprocess, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

W_, H_, S, FPS = 1080, 1920, 2, 30
FD = "C:/Windows/Fonts/"
WHITE, GREY, DIM = (255, 255, 255), (185, 185, 190), (120, 120, 126)
OUT = FFMPEG = WORDS = SCENES = WORLD = CTA = DUR = None
BG = None
TITLE_SIZE = 112
ACC = None   # accent colour (rgb tuple) for the last title line and tags; None = all white (old look)
WOB = 0.0    # hand-drawn wobble in px (0 = off); lines re-jitter about 8 times a second
TQ = 0
ANIM = False   # True = pop-in titles/tags, draw-on ground, planted-foot walk, jump, camera push + shake
TCUR = 0.0
SHAKES = []    # impact times (s): the picture shakes briefly
PUSH = 0.035   # slow camera push-in per scene (fraction)
def pop(u):    # ease-out-back: overshoots then settles (0 before start, 1 after)
    if u <= 0: return 0.0
    if u >= 1: return 1.0
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2

def setup(out, scenes, world, cta="FOLLOW FOR MORE SALES RULES", ffmpeg="ffmpeg"):
    global OUT, FFMPEG, WORDS, SCENES, WORLD, CTA, DUR
    OUT, FFMPEG, SCENES, WORLD, CTA = out, ffmpeg, scenes, world, cta
    WORDS = json.load(open(os.path.join(out, "words.json")))
    DUR = WORDS[-1]["t"] + WORDS[-1]["d"] + 1.4
def T(i): return WORDS[i]["t"]

_fc = {}
def font(size):
    k = int(size)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + "arialbd.ttf", k)
    return _fc[k]
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u

def make_bg():
    rnd = random.Random(7)
    im = Image.new("RGB", (W_ * S, H_ * S), (0, 0, 0)); d = ImageDraw.Draw(im)
    for _ in range(170):
        x, y, r = rnd.randint(0, W_ * S), rnd.randint(0, H_ * S), rnd.choice([1, 1, 2, 2, 3]); g = rnd.randint(50, 140)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(g, g, g))
    return im
def init():
    global BG
    BG = make_bg()

def spaced(d, cx, cy, text, size, fill, gap):
    f = font(size * S); ws = [d.textlength(ch, font=f) for ch in text]
    x = cx * S - (sum(ws) + gap * S * (len(text) - 1)) / 2
    for ch, w in zip(text, ws): d.text((x, cy * S), ch, font=f, fill=fill, anchor="lm"); x += w + gap * S

def title_block(d, t):
    i = max(k for k, s in enumerate(SCENES) if t >= s[0] - 1e-6)
    t0, top, lines, bottom = SCENES[i]
    u = ease((t - t0) / 0.18) if t0 > 0 else 1.0
    off = (1 - u) * 24; a = lambda c: tuple(int(v * u) for v in c)
    spaced(d, 540, 250 + off, top, 34, a(GREY), 7)
    f = font(TITLE_SIZE * S); y = 350 + off
    for n, ln in enumerate(lines):
        col = ACC if (ACC and n == len(lines) - 1) else WHITE
        if ANIM and t0 > 0:
            k = pop((t - t0 - 0.10 * n) / 0.38)
            if k > 0.02: d.text((540 * S, y * S), ln, font=font(max(8, int(TITLE_SIZE * S * k))), fill=tuple(int(v * min(1, k * 1.6)) for v in col), anchor="mm")
        else:
            d.text((540 * S, y * S), ln, font=f, fill=a(col), anchor="mm")
        y += 125
    if bottom: spaced(d, 540, y + 20 + off, bottom, 30, a(DIM), 7)

def line(d, pts, w=5, col=WHITE):
    if WOB:
        r = random.Random(hash((TQ, round(pts[0][0]), round(pts[0][1]), round(pts[-1][0]), round(pts[-1][1]))))
        n = max(2, int(math.dist(pts[0], pts[-1]) / 40)) if len(pts) == 2 else 1
        if len(pts) == 2: pts = [(pts[0][0] + (pts[1][0] - pts[0][0]) * i / n, pts[0][1] + (pts[1][1] - pts[0][1]) * i / n) for i in range(n + 1)]
        pts = [(x + r.uniform(-WOB, WOB), y + r.uniform(-WOB, WOB)) for x, y in pts]
    d.line([(x * S, y * S) for x, y in pts], fill=col, width=int(w * S), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = w * S / 2; d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=col)
def circ(d, x, y, r, w=5, fill=None, col=WHITE):
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=col, width=int(w * S), fill=fill)
def rrect(d, x0, y0, x1, y1, r=10, w=4, col=WHITE, fill=None):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, outline=col, width=int(w * S), fill=fill)
def txt(d, x, y, s, size, col=WHITE, anchor="mm"): d.text((x * S, y * S), s, font=font(size * S), fill=col, anchor=anchor)

def figure(d, x, g, walk=0.0, hair=False, hold=None, cheer=0.0, k=1.0):
    """Stick figure on ground y=g, centre x. k = scale (1.3 is good for single-figure scenes). hold: 'phone'."""
    sw = (math.sin(walk) * 26 if walk else 0) * k
    if ANIM and cheer: g = g - abs(math.sin(TCUR * 8)) * 26 * k * min(1.0, cheer)   # jump for joy
    if ANIM and walk: g = g - abs(math.sin(walk)) * 5 * k                              # body bob while stepping
    hy = g - 125 * k; lw = 5 * k
    circ(d, x, hy, 27 * k, lw)
    if hair:
        for n in range(5):
            ang = math.radians(200 + n * 35); circ(d, x + math.cos(ang) * 28 * k, hy + math.sin(ang) * 28 * k, 8 * k, 4)
    line(d, [(x, hy + 27 * k), (x, g - 52 * k)], lw)
    lift = (lambda ph: max(0.0, ph) * 12 * k) if (ANIM and walk) else (lambda ph: 0.0)   # the swinging foot lifts
    fy = g + (abs(math.sin(walk)) * 5 * k if (ANIM and walk) else 0.0) if not (ANIM and cheer) else g
    line(d, [(x, g - 52 * k), (x - sw - 12 * k, fy - lift(math.cos(walk)))], lw); line(d, [(x, g - 52 * k), (x + sw + 12 * k, fy - lift(-math.cos(walk)))], lw)
    ay = g - 98 * k
    if cheer:
        line(d, [(x, ay), (x - 28 * k, ay - 34 * k * cheer)], lw); line(d, [(x, ay), (x + 28 * k, ay - 34 * k * cheer)], lw)
    else:
        line(d, [(x, ay), (x + 30 * k, ay + 20 * k + sw * 0.3)], lw); line(d, [(x, ay), (x - 30 * k, ay + 20 * k - sw * 0.3)], lw)
    if hold == "phone": rrect(d, x + 22 * k, ay + 2 * k, x + 50 * k, ay + 52 * k, 6, 4)

def envelope(d, x, y, col=WHITE):
    rrect(d, x - 24, y - 16, x + 24, y + 16, 4, 4, col); line(d, [(x - 24, y - 16), (x, y + 4), (x + 24, y - 16)], 4, col)
def tag(d, cx, cy, s, size=34, pad=18, t0=None):
    if ANIM and t0 is not None:
        k = pop((TCUR - t0) / 0.30)
        if k <= 0.02: return
        size = size * k; pad = pad * k
    w = d.textlength(s, font=font(size * S)) / S
    c = ACC or WHITE
    rrect(d, cx - w / 2 - pad, cy - size * 0.75, cx + w / 2 + pad, cy + size * 0.75, 10, 4, c, fill=(0, 0, 0)); txt(d, cx, cy, s, size, c)
def ground(d, g, x0=70, x1=1010, t0=None):
    if ANIM and t0 is not None: x1 = x0 + (x1 - x0) * ease((TCUR - t0) / 0.7)   # pen draws the ground left to right
    if x1 > x0 + 2: line(d, [(x0, g), (x1, g)])
def ticks(d, g, xs, names):
    for x, n in zip(xs, names): line(d, [(x, g), (x, g + 14)], 4, GREY); txt(d, x, g + 38, n, 24, GREY)

def render(t):
    global TQ, TCUR
    TQ = int(t * 8); TCUR = t
    im = BG.copy(); d = ImageDraw.Draw(im)
    title_block(d, t); WORLD(d, t)
    if CTA and t > SCENES[-1][0]:
        k = ease((t - SCENES[-1][0]) / 0.3); spaced(d, 540, 1800, CTA, 30, tuple(int(v * k) for v in GREY), 5)
    if ANIM:
        i = max(k for k, sc in enumerate(SCENES) if t >= sc[0] - 1e-6)
        end = SCENES[i + 1][0] if i + 1 < len(SCENES) else DUR
        z = 1 + PUSH * ease((t - SCENES[i][0]) / max(0.5, end - SCENES[i][0]))
        dx = dy = 0.0
        for ts in SHAKES:
            if 0 <= t - ts < 0.35:
                a = 14 * (1 - (t - ts) / 0.35); dx += math.sin((t - ts) * 70) * a; dy += math.cos((t - ts) * 55) * a * 0.6
        w, h = W_ * S / z, H_ * S / z; x0 = (W_ * S - w) / 2 + dx * S; y0 = (H_ * S - h) / 2 + dy * S
        x0 = max(0.0, min(x0, W_ * S - w)); y0 = max(0.0, min(y0, H_ * S - h))
        return im.resize((W_, H_), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))
    return im.resize((W_, H_), Image.LANCZOS)
def frame_bytes(i): return render(i / FPS).tobytes()

def main():
    pv = os.environ.get("PREVIEW")
    if pv:
        init()
        for s in pv.split(","): render(float(s)).save(os.path.join(OUT, f"prev_{float(s):05.2f}.png"))
        return
    N = int(DUR * FPS)
    p = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", str(FPS),
        "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", os.path.join(OUT, "video_only.mp4")], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get("RW", max(2, os.cpu_count() - 4))), initializer=init) as pool:
        for b in pool.imap(frame_bytes, range(N), chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait(); print("done", N)
