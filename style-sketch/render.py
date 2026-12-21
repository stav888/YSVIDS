"""Sketch: black starfield, white stick figures, big title + small tracked subtitle (style reference: a 'Nolledge' style video).
Standalone (does not use engine.py). Usage: python render.py <outdir> [ffmpeg]   PREVIEW=0,3,... for PNGs only."""
import json, math, random, sys, subprocess, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
FFMPEG = sys.argv[2] if len(sys.argv) > 2 else "ffmpeg"
PREVIEW = os.environ.get("PREVIEW")
W_, H_, S, FPS = 1080, 1920, 2, 30
WORDS = json.load(open(os.path.join(OUT, "words.json")))
T = lambda i: WORDS[i]["t"]
DUR = WORDS[-1]["t"] + WORDS[-1]["d"] + 1.4
FD = "C:/Windows/Fonts/"
WHITE, GREY, DIM = (255, 255, 255), (185, 185, 190), (120, 120, 126)

_fc = {}
def font(size, black=True):
    k = (int(size), black)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + ("arialbd.ttf" if not black else "arialbd.ttf"), int(size))
    return _fc[k]

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(u): u = clamp(u); return u * u * (3 - 2 * u)
def lerp(a, b, u): return a + (b - a) * u

# scene start times from words.json (word indexes of the script)
TA, TB, TC, TD, TE = 0.0, T(7), T(11), T(17), T(34)
SCENES = [  # (start, small line above, title lines, small line below)
    (TA, "TWO SELLERS. ONE REQUEST.", ["FIRST TO", "REPLY WINS"], "SAME QUOTE REQUEST"),
    (TB, "YOU REPLIED ON", ["TUESDAY"], ""),
    (TC, "YOUR RIVAL REPLIED ON", ["FRIDAY"], ""),
    (TD, "SAME PRICE. SAME PRODUCT.", ["SPEED FEELS", "LIKE CARE"], "THE BUYER ALREADY CHOSE"),
    (TE, "ONE RULE", ["REPLY FIRST.", "THEN SELL."], ""),
]

def make_bg():
    rnd = random.Random(7)
    im = Image.new("RGB", (W_ * S, H_ * S), (0, 0, 0))
    d = ImageDraw.Draw(im)
    for _ in range(170):
        x, y, r = rnd.randint(0, W_ * S), rnd.randint(0, H_ * S), rnd.choice([1, 1, 2, 2, 3])
        g = rnd.randint(50, 140)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(g, g, g))
    return im
BG = None
def init():
    global BG
    BG = make_bg()

def P(*v): return [c * S for c in v]
def spaced(d, cx, cy, text, size, fill, gap):
    f = font(size * S)
    ws = [d.textlength(ch, font=f) for ch in text]
    total = sum(ws) + gap * S * (len(text) - 1)
    x = cx * S - total / 2
    for ch, w in zip(text, ws):
        d.text((x, cy * S), ch, font=f, fill=fill, anchor="lm"); x += w + gap * S

def title_block(d, t):
    i = max(k for k, s in enumerate(SCENES) if t >= s[0] - 1e-6)
    t0, top, lines, bottom = SCENES[i]
    u = ease((t - t0) / 0.18) if t0 > 0 else 1.0   # hook scene is fully there at frame 0
    off = (1 - u) * 24
    a = lambda c: tuple(int(v * u) for v in c)
    spaced(d, 540, 250 + off, top, 34, a(GREY), 7)
    f = font(112 * S)
    y = 350 + off
    for ln in lines:
        d.text((540 * S, y * S), ln, font=f, fill=a(WHITE), anchor="mm"); y += 125
    if bottom: spaced(d, 540, y + 20 + off, bottom, 30, a(DIM), 7)

def line(d, pts, w=5, col=WHITE):
    d.line([(x * S, y * S) for x, y in pts], fill=col, width=int(w * S), joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = w * S / 2; d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=col)
def circ(d, x, y, r, w=5, fill=None, col=WHITE):
    d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], outline=col, width=int(w * S), fill=fill)
def rrect(d, x0, y0, x1, y1, r=10, w=4, col=WHITE, fill=None):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, outline=col, width=int(w * S), fill=fill)
def txt(d, x, y, s, size, col=WHITE, anchor="mm"): d.text((x * S, y * S), s, font=font(size * S), fill=col, anchor=anchor)

def figure(d, x, g, walk=0.0, hair=False, hold=None, cheer=0.0):
    """Stick figure standing on ground y=g, centre x. walk: phase while moving (0 = standing)."""
    sw = math.sin(walk) * 26 if walk else 0
    hy = g - 125
    circ(d, x, hy, 27)
    if hair:
        for k in range(5):
            ang = math.radians(200 + k * 35); circ(d, x + math.cos(ang) * 28, hy + math.sin(ang) * 28, 8, 4)
    line(d, [(x, hy + 27), (x, g - 52)])                       # body
    line(d, [(x, g - 52), (x - sw - 12, g)]); line(d, [(x, g - 52), (x + sw + 12, g)])  # legs
    ay = g - 98
    if cheer:
        line(d, [(x, ay), (x - 28, ay - 34 * cheer)]); line(d, [(x, ay), (x + 28, ay - 34 * cheer)])
    else:
        line(d, [(x, ay), (x + 30, ay + 20 + sw * 0.3)]); line(d, [(x, ay), (x - 30, ay + 20 - sw * 0.3)])
    if hold == "phone":
        rrect(d, x + 22, ay + 2, x + 50, ay + 52, 6, 4)

def envelope(d, x, y, col=WHITE):
    rrect(d, x - 24, y - 16, x + 24, y + 16, 4, 4, col)
    line(d, [(x - 24, y - 16), (x, y + 4), (x + 24, y - 16)], 4, col)

def tag(d, cx, cy, s, size=34, pad=18):
    f = font(size * S); w = d.textlength(s, font=f) / S
    rrect(d, cx - w / 2 - pad, cy - size * 0.75, cx + w / 2 + pad, cy + size * 0.75, 10, 4, WHITE, fill=(0, 0, 0))
    txt(d, cx, cy, s, size)

DAYS = ["MON", "TUE", "WED", "THU", "FRI"]
DX = [230, 390, 550, 710, 870]   # day tick x
BUYER_X = 975

def lane(d, t, g, name, send_day, t_start, walk_dur, hair, result, t_result):
    # ground + day ticks
    line(d, [(70, g), (1010, g)])
    for dx, nm in zip(DX, DAYS):
        line(d, [(dx, g), (dx, g + 14)], 4, GREY); txt(d, dx, g + 38, nm, 24, GREY)
    txt(d, 70, g + 80, name, 28, WHITE, "lm")
    # you / rival walks from x=120 to its send day tick
    tx = DX[send_day]
    u = ease((t - t_start) / walk_dur) if t > t_start else 0.0
    x = lerp(120, tx - 40, u)
    moving = 0 < u < 1
    figure(d, x, g, walk=(t * 11) if moving else 0.0, hair=hair, hold="phone" if u >= 1 else None)
    # envelope flies to the buyer after arriving
    t_send = t_start + walk_dur + 0.15
    if t > t_send:
        v = ease((t - t_send) / 0.7)
        if v < 1: envelope(d, lerp(tx + 20, BUYER_X - 70, v), g - 150 - math.sin(v * math.pi) * 60)
    # buyer
    figure(d, BUYER_X, g, cheer=0.0)
    txt(d, BUYER_X, g + 80, "BUYER", 24, GREY)
    if t > t_result:
        k = ease((t - t_result) / 0.25); tag(d, BUYER_X - 25, g - 215 - (1 - k) * 18, result, 32)

def render(t):
    im = BG.copy(); d = ImageDraw.Draw(im)
    title_block(d, t)
    lane(d, t, 1090, "YOU", 1, TB, 1.1, True, "SOLD", TD + 0.2)
    lane(d, t, 1570, "YOUR RIVAL", 4, TC, 2.2, False, "TOO LATE", TD + 0.7)
    if t > TE:  # closing: both lanes dim stays; bottom call to action
        k = ease((t - TE) / 0.3)
        spaced(d, 540, 1800, "FOLLOW FOR MORE SALES RULES", 30, tuple(int(v * k) for v in GREY), 5)
    return im.resize((W_, H_), Image.LANCZOS)

def frame_bytes(i): return render(i / FPS).tobytes()

def main():
    if PREVIEW:
        init()
        for s in PREVIEW.split(","): render(float(s)).save(os.path.join(OUT, f"prev_{float(s):05.2f}.png"))
        return
    N = int(DUR * FPS)
    p = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                          os.path.join(OUT, "video_only.mp4")], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get("RW", max(2, os.cpu_count() - 4))), initializer=init) as pool:
        for b in pool.imap(frame_bytes, range(N), chunksize=4): p.stdin.write(b)
    p.stdin.close(); p.wait(); print("done", N)

if __name__ == "__main__":
    main()
