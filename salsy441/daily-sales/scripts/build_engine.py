# one-off: derives engine.py from ../sales10x/render.py
s = open('../sales10x/render.py', encoding='utf-8').read()
head = s[:s.index('SCENES = [')]
lay = s[s.index('def build_layouts'):s.index('LAYOUTS = build_layouts()')]
tok = s[s.index('_tc = {}'):s.index('# ---------- background')]
tok = tok[:tok.index('GROUND = 1640')] + 'GROUND = 1490\ndef S2(*v): return [c * S for c in v]\n\n'
bg = s[s.index('# ---------- background'):s.index('# ---------- drawing primitives')]
ch = s[s.index('def limb'):s.index('def tag(')]
rest = s[s.index('def tag('):s.index('def block(')]
conf = s[s.index('def confetti'):s.index('# ---------- character timeline')]
lay = lay.replace('for si, (start, lines) in enumerate(SCENES):\n        assert idx == start, (si, idx, start)', 'for si, lines in enumerate(SCENES):\n        STARTS.append(idx)')
ch = ch.replace('S2(', 'C2(').replace('* S,', '* S * CS,')
ch = ch.replace('width=int(wd * S)', 'width=int(wd * S * CS)').replace('width=4 * S', 'width=int(4 * S * CS)')
ch = ch.replace('def draw_char(d, x, y, P):', 'def draw_char(d, x, y, P, scale=1.4):\n    global CS, CX, CY\n    CS, CX, CY = scale, x, y\n    GREEN, GREEN_D = P.get("col", (GREEN0, GREEN0_D)); HAIR = P.get("hair", HAIR0)')
ch = ch.replace('GREEN = (40, 122, 72); GREEN_D = (30, 98, 58);', 'GREEN0 = (40, 122, 72); GREEN0_D = (30, 98, 58);').replace('HAIR = (60, 40, 30)\n', 'HAIR0 = (60, 40, 30)\n')
ch = ch.replace('return hx, hy', 'return CX + (hx - CX) * CS, CY + (hy - CY) * CS')
ch = '''CS = 1.4; CX = CY = 0
def C2(*v): return [((CX if i % 2 == 0 else CY) + (c - (CX if i % 2 == 0 else CY)) * CS) * S for i, c in enumerate(v)]
BLUE = ((47, 98, 190), (36, 78, 156)); ORANGE = ((214, 120, 40), (178, 96, 28)); GREY = ((140, 144, 152), (116, 120, 128))
''' + ch
extra = '''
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
'''
run = '''
# ---------- generic runner ----------
SCENES = []; STARTS = []; LAYOUTS = []; SCENE_T = []; WORLD = None; EXTRA_POPS = []; BIG = []
def setup(scenes, world, pops=(), big=()):
    global SCENES, LAYOUTS, SCENE_T, WORLD, EXTRA_POPS, BIG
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
        if t < t0: continue
        u = clamp((t - t0) / 0.14)
        ti = tok_img(s, st, size)
        if light:
            a = ti.getchannel("A"); col = STYLE[st][2]
            col = (255, 255, 255) if max(col) < 60 else tuple(min(255, c + 70) for c in col)
            ti = Image.new("RGBA", ti.size, col + (0,)); ti.putalpha(a)
        if u < 1:
            ti = ti.copy(); ti.putalpha(ti.getchannel("A").point(lambda v: int(v * u)))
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
    with Pool(max(2, os.cpu_count() - 4), initializer=init) as pool:
        for k, b in enumerate(pool.imap(frame_bytes, range(N), chunksize=4)): p.stdin.write(b)
    p.stdin.close(); p.wait(); print("done", N)
'''
open('engine.py', 'w', encoding='utf-8').write(head + lay + tok + bg + ch + rest + conf + extra + run)
