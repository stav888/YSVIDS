"""Sample "object story" explainer: the drill, the hole, the shelf, the photo.
Run: python -B sell-the-photo.py <output-folder-outside-the-repo>   (ffmpeg on PATH)
Free tools only: edge-tts voice, PIL + numpy picture, ffmpeg synth sound."""
import math, os, random, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "story-counter"))
from make import speak, FF, FP, run  # same voice and tool helpers

W, H, FPS, DUR, S = 1080, 1920, 30, 13.8, 2
N = int(FPS * DUR)
BEATS = [0.0, 2.3, 4.2, 6.5, 8.9, 11.2]
VOICE = ["Nobody wants your drill.", "They want the hole.", "Actually, not even the hole.",
         "They want a shelf on the wall.", "With their family photo on it.", "So sell the photo, not the drill."]
CAPS = [("NOBODY WANTS", "YOUR DRILL."), ("THEY WANT", "THE HOLE."), ("ACTUALLY,", "NOT EVEN THE HOLE."),
        ("THEY WANT A SHELF", "ON THE WALL."), ("WITH THEIR FAMILY", "PHOTO ON IT."), ("SELL THE PHOTO.", "NOT THE DRILL.")]
WHITE, GOLD, RED, GREY = (246, 246, 244), (255, 198, 64), (255, 78, 66), (120, 120, 126)

def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def smooth(v): v = clamp(v); return v * v * (3 - 2 * v)
def back(v):  # overshoot ease
    v = clamp(v) - 1; return 1 + 2.7 * v ** 3 + 1.7 * v ** 2
_f = {}
def font(sz, name="ariblk.ttf"):
    if (sz, name) not in _f: _f[(sz, name)] = ImageFont.truetype("C:\\Windows\\Fonts\\" + name, sz)
    return _f[(sz, name)]

def layer(w, h, paint):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    paint(ImageDraw.Draw(im))
    return im.resize((w, h), Image.LANCZOS)

def box(d, x0, y0, x1, y1, r=0, fill=None, outline=None, width=0):
    d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), r * S, fill=fill, outline=outline, width=width * S)
def poly(d, pts, fill): d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
def line(d, pts, fill, width): d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint="curve")
def dot(d, x, y, r, fill=None, outline=None, width=0):
    d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=fill, outline=outline, width=width * S)

# ---------- sprites ----------
def drill_paint(d):  # 700 x 520, bit tip at (690, 150)
    poly(d, [(170, 210), (300, 210), (255, 420), (135, 420)], (190, 190, 194))
    box(d, 100, 400, 300, 500, 26, fill=WHITE); box(d, 100, 432, 300, 444, fill=GREY)
    box(d, 60, 70, 400, 235, 62, fill=WHITE)
    for i in range(4): box(d, 105 + i * 34, 112, 120 + i * 34, 194, 7, fill=GREY)
    box(d, 262, 115, 380, 190, 30, fill=GOLD)
    poly(d, [(300, 232), (340, 232), (318, 296), (292, 290)], GOLD)
    poly(d, [(396, 92), (486, 112), (486, 190), (396, 212)], (205, 205, 208))
    poly(d, [(486, 126), (540, 136), (540, 164), (486, 176)], (165, 165, 170))
def bit(d, phase):
    box(d, 540, 138, 660, 162, fill=(222, 222, 226))
    for i in range(6):
        x = 540 + ((i * 22 + phase) % 120)
        line(d, [(x, 138), (min(660, x + 14), 162)], GREY, 6)
    poly(d, [(660, 138), (692, 150), (660, 162)], (222, 222, 226))
DRILL = [layer(700, 520, lambda d, p=p: (drill_paint(d), bit(d, p))) for p in range(0, 22, 4)]

def wall_paint(d):  # brick wall, 1100 x 1300
    box(d, 0, 0, 1100, 2000, fill=(46, 46, 50))
    for r in range(25):
        for c in range(-1, 8):
            x = c * 170 + (85 if r % 2 else 0)
            box(d, x + 5, r * 80 + 5, x + 165, r * 80 + 75, 8, fill=(62, 62, 67) if (r + c) % 3 else (70, 70, 75))
WALL = layer(1100, 2000, wall_paint)

def photo_paint(d):  # framed family, 420 x 360
    box(d, 10, 10, 410, 350, 18, fill=GOLD)
    box(d, 38, 38, 382, 322, 6, fill=(30, 30, 34))
    dot(d, 300, 100, 32, fill=GOLD)
    for x, hy, r, bw, top in ((130, 130, 36, 110, 175), (288, 150, 32, 96, 192), (212, 205, 27, 76, 240)):
        dot(d, x, hy, r, fill=WHITE, outline=(30, 30, 34), width=5)
        box(d, x - bw / 2, top, x + bw / 2, 322, 40, fill=WHITE, outline=(30, 30, 34), width=5)
    box(d, 38, 322, 382, 350, fill=GOLD)
PHOTO = layer(420, 360, photo_paint)

def shelf_paint(d):  # 760 x 190
    box(d, 0, 0, 760, 48, 10, fill=WHITE); box(d, 0, 36, 760, 48, fill=(150, 150, 155))
    for x in (110, 610):
        poly(d, [(x, 48), (x + 28, 48), (x + 28, 180), (x, 180)], (195, 195, 199))
        line(d, [(x + 20, 160), (x + 100, 56)], (195, 195, 199), 18)
        dot(d, x + 14, 80, 9, fill=GREY); dot(d, x + 14, 150, 9, fill=GREY)
SHELF = layer(760, 190, shelf_paint)

# ---------- background ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
def backdrop(tint):
    g = np.exp(-(((xx - 540) / 700) ** 2 + ((yy - 900) / 800) ** 2))[..., None]
    a = np.array([9, 9, 12], np.float32) + g * np.array(tint, np.float32)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
random.seed(4)
DUST = [(random.uniform(-1, 1), random.uniform(-1, .6), random.uniform(.4, 1), random.randint(4, 12), random.random()) for _ in range(90)]

def paste(img, spr, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if scale <= 0.02 or alpha <= 0.01: return
    s = spr
    if scale != 1: s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.LANCZOS)
    if rot: s = s.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 1:
        s = s.copy(); s.putalpha(s.getchannel("A").point(lambda v: int(v * alpha)))
    img.paste(s, (int(cx - s.width / 2), int(cy - s.height / 2)), s)

def draw_over(img, paint):
    img.alpha_composite(layer(W, H, paint))

def hole(img, x, y, r):
    def p(d):
        for i in range(9):
            a = i * 0.7 + 0.3; l = r * (1.45 + 0.35 * (i % 3))
            line(d, [(x + math.cos(a) * r, y + math.sin(a) * r), (x + math.cos(a + .08) * l, y + math.sin(a + .08) * l)], (20, 20, 22), 5)
        dot(d, x, y, r, fill=(2, 2, 3), outline=(215, 215, 218), width=7)
    draw_over(img, p)

def scene(i, t, u):
    """i = beat index, t = absolute time, u = seconds inside the beat"""
    spin = DRILL[int(t * 30) % len(DRILL)]
    if i == 0:
        img = backdrop((34, 34, 42))
        paste(img, spin, 540 + math.sin(t * 2) * 10, 960 + math.sin(t * 3) * 14, 1.15 * back(u / .35 + .45), -6 + math.sin(t * 2.2) * 3)
        k = back((u - 1.25) / .3)
        if u > 1.25:
            r = 330 * k
            draw_over(img, lambda d: (line(d, [(540 - r, 960 - r), (540 + r, 960 + r)], RED, 44), line(d, [(540 + r, 960 - r), (540 - r, 960 + r)], RED, 44)))
    elif i == 1:
        img = backdrop((34, 34, 42))
        wx = 1500 - 620 * smooth(u / .45)  # wall left edge ends at 790
        paste(img, WALL, max(790, wx) + 550, 960)
        push = smooth((u - .45) / .5)
        tip = 690 + 100 * push + 40 * smooth((u - .95) / .5)
        jit = math.sin(t * 90) * 5 if u > .7 else 0
        hx, hy = 800, 960
        if u > .8: hole(img, hx + 30, hy, 34 * smooth((u - .8) / .7))
        paste(img, spin, tip - 342 * 1.0, hy + 110 + jit)
        if u > .8:
            def p(d):
                for dx, dy, v, r, ph in DUST:
                    a = (u * 1.7 + ph) % 1
                    dot(d, hx - abs(dx) * 260 * a * v, hy + dy * 150 * a + 380 * a * a, r * (1 - a), fill=(205, 196, 186))
            draw_over(img, p)
    elif i == 2:
        img = backdrop((34, 34, 42))
        paste(img, WALL, 540, 960, 1.0 + .25 * smooth(u / 2.3))
        hole(img, 540, 990, 120 * (1 - .15 * smooth(u / 2)))
        k = back((u - .6) / .35)
        if u > .6:
            paste(img, layer(300, 360, lambda d: d.text((150 * S, 180 * S), "?", font=font(320 * S), fill=GOLD, anchor="mm", stroke_width=8 * S, stroke_fill=(10, 10, 12))),
                  540, 690 + math.sin(t * 5) * 10, k, math.sin(t * 4) * 7)
    else:
        warm = smooth((t - BEATS[4]) / .8)
        img = backdrop((34 + 80 * warm, 34 + 48 * warm, 42 - 12 * warm))
        if i < 5:
            sx = -420 + 960 * back(u / .55) if i == 3 else 540
            paste(img, SHELF, sx, 1190)
            if i == 4:
                drop = clamp(u / .45)
                y = 300 + (987 - 300) * drop * drop
                squash = math.sin(clamp((u - .45) / .3) * math.pi) * 16
                if u > .45:
                    def rays(d):
                        for n in range(14):
                            a = n / 14 * 6.283 + t * .5; r0 = 270; r1 = 270 + 110 * smooth((u - .45) / .4)
                            line(d, [(540 + math.cos(a) * r0, 990 + math.sin(a) * r0), (540 + math.cos(a) * r1, 990 + math.sin(a) * r1)], GOLD, 10)
                    draw_over(img, rays)
                paste(img, PHOTO, 540, y + squash)
                if u > .9:
                    k = back((u - .9) / .35) * (1 + .08 * math.sin(t * 7))
                    heart = layer(160, 150, lambda d: (dot(d, 52, 52, 40, fill=RED), dot(d, 108, 52, 40, fill=RED), poly(d, [(15, 68), (145, 68), (80, 140)], RED)))
                    paste(img, heart, 790, 760 - 20 * smooth((u - .9) / 1), k, -10)
        else:
            m = smooth(u / .45)
            paste(img, PHOTO, 540, 880 + math.sin(t * 2.5) * 8, 1 + .55 * m)
            paste(img, DRILL[0], 540, 1290, .42 * back(u / .4), alpha=.55)
            if u > .7:
                k = back((u - .7) / .3)
                draw_over(img, lambda d: line(d, [(540 - 160 * k, 1290 + 100 * k), (540 + 160 * k, 1290 - 100 * k)], RED, 22))
    return img

def text(img, i, u):
    d = ImageDraw.Draw(img)
    a, b = CAPS[i]
    k = back(u / .22) if i else 1.0
    y = 330 + int((1 - min(k, 1.0)) * 40)
    for n, s in enumerate((a, b)):
        size = 92
        while d.textlength(s, font=font(size)) > 940: size -= 2
        d.text((540, y + n * 108), s, font=font(size), fill=GOLD if n else WHITE, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))

def render(f):
    t = f / FPS
    i = max(n for n, b in enumerate(BEATS) if t >= b)
    u = t - BEATS[i]
    img = scene(i, t, u)
    if i and u < .12: img = Image.blend(img, Image.new("RGBA", img.size, (255, 255, 255, 255)), .22 * (1 - u / .12))
    text(img, i, u)
    return img.convert("RGB").tobytes()

def main():
    out = os.path.abspath(sys.argv[1]); os.makedirs(out, exist_ok=True)
    voices, filters = [], []
    for i, ln in enumerate(VOICE):
        p = os.path.join(out, f"voice{i+1}.mp3")
        d = speak(ln, p)
        slot = (BEATS[i+1] if i < 5 else DUR) - BEATS[i]
        tempo = max(1.05, d / (slot + .12))
        if tempo > 1.35: sys.exit(f"line {i+1} too long: {ln} ({tempo:.2f})")
        ms = int(BEATS[i] * 1000)
        voices += ["-i", p]; filters.append(f"[{i+1}]atempo={tempo:.3f},adelay={ms}|{ms}[a{i+1}]")

    from multiprocessing import Pool
    silent = os.path.join(out, "picture.mp4")
    p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-preset", "slow", silent], stdin=subprocess.PIPE)
    with Pool(12) as pool:
        for buf in pool.imap(render, range(N), chunksize=3): p.stdin.write(buf)
    p.stdin.close(); p.wait()
    assert p.returncode == 0

    synth = [
        "0.16*(sin(2*PI*65*t)+0.6*sin(2*PI*130*t))*(0.4+0.6*exp(-7*mod(t,0.575)))",                                   # beat
        "0.13*(sin(2*PI*118*t)+0.7*sin(2*PI*236*t)+1.2*(random(0)-0.5))*between(t,3.0,4.15)",                           # drilling
        "0.35*sin(2*PI*1318*t)*(between(t,8.95,9.9)*exp(-5*(t-8.95)))+0.3*sin(2*PI*1760*t)*(between(t,9.35,10.3)*exp(-5*(t-9.35)))"
        "+0.8*sin(2*PI*55*t)*(between(t,1.25,1.7)*exp(-10*(t-1.25))+between(t,6.9,7.4)*exp(-10*(t-6.9))+between(t,9.35,9.8)*exp(-10*(t-9.35))+between(t,11.9,12.4)*exp(-10*(t-11.9)))",
    ]
    lavfi = []
    for e in synth: lavfi += ["-f", "lavfi", "-t", str(DUR), "-i", f"aevalsrc='{e}':s=44100"]
    graph = ";".join(filters) + (";[a1][a2][a3][a4][a5][a6]amix=inputs=6:normalize=0,volume=1.8[vo];"
             "[vo][7:a][8:a][9:a]amix=inputs=4:normalize=0:duration=longest,afade=t=out:st=13.4:d=0.4,"
             f"loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,atrim=0:{DUR}[aout]")
    final = os.path.join(out, "sell-the-photo.mp4")
    run(FF, "-y", "-v", "error", "-i", silent, *voices, *lavfi, "-filter_complex", graph, "-map", "0:v", "-map", "[aout]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", final)
    run(FF, "-v", "error", "-i", final, "-f", "null", "-")
    run(FP, "-v", "error", "-show_entries", "stream=codec_type,width,height,duration", "-of", "csv=p=0", final)
    frames = "+".join(f"eq(n,{n})" for n in (0, 55, 105, 175, 240, 320, 400))
    run(FF, "-y", "-v", "error", "-i", final, "-vf", f"select='{frames}',scale=360:640,tile=7x1", "-frames:v", "1", os.path.join(out, "sheet.png"))
    os.remove(silent)
    print("OK", final)

if __name__ == "__main__":
    main()
