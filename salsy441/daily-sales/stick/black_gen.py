"""Generic stick-v3 black renderer driven by a config (scenes + props). Usage: python black_gen.py <daydir> <name> [ffmpeg]
Config in black_cfg.py: CFG[name] = dict(figs='two'|'one', names=(left,right), scenes=[(wordidx, top, [lines], bottom, [props])])
prop = (kind, label, dt, slot): kinds tag bub x ok q clk coin star bar cal num"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stick
from stick import *
from props import *
import black_cfg
out, name = sys.argv[1], sys.argv[2]
ff = sys.argv[3] if len(sys.argv) > 3 else "ffmpeg"
cfg = black_cfg.CFG[name]
stick.setup(out, [], None, "", ff)
RED = (255, 90, 90)
SL = {"L": (290, 1130), "R": (790, 1130), "C": (540, 1130), "T": (540, 960), "B": (540, 1290), "L2": (290, 1290), "R2": (790, 1290)}
sc = []
for i, (wi, top, lines, bot, props) in enumerate(cfg["scenes"]):
    sc.append((0.0 if i == 0 else T(wi), top, lines, bot))
stick.SCENES = sc
G = 1560
def draw_prop(d, t, t0, kind, label, slot):
    x, y = SL[slot]
    k = pop((t - t0) / 0.32)
    if k < 0.02: return
    if kind == "tag": tag(d, x, y, label, 32, t0=t0)
    elif kind == "bub":
        w = max(150, 17 * len(label) + 56) * k; h = 64 * k
        bubble(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, x)
        if k > 0.6: txt(d, x, y, label, int(30 * k), WHITE)
    elif kind == "x":
        r = 70 * k; line(d, [(x - r, y - r), (x + r, y + r)], 14, RED); line(d, [(x + r, y - r), (x - r, y + r)], 14, RED)
        if label: txt(d, x, y + 105, label, 30, RED)
    elif kind == "ok":
        r = 70 * k; line(d, [(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], 16, acc())
        if label: txt(d, x, y + 105, label, 30, acc())
    elif kind == "q": txt(d, x, y - min(1.0, (t - t0) / 1.2) * 30, "?", int(170 * k), acc())
    elif kind == "clk":
        circ(d, x, y, 70 * k, 6); a = (t - t0) * 3
        line(d, [(x, y), (x + math.sin(a) * 52 * k, y - math.cos(a) * 52 * k)], 6, acc()); line(d, [(x, y), (x, y - 36 * k)], 6)
        if label: txt(d, x, y + 108, label, 30, GREY)
    elif kind == "coin":
        circ(d, x, y, 62 * k, 6, fill=(0, 0, 0), col=acc()); txt(d, x, y, "$", int(70 * k), acc())
        if label: txt(d, x, y + 100, label, 30, WHITE)
    elif kind == "star": star(d, x, y, 90 * k, acc())
    elif kind == "bar":
        f = ease((t - t0 - 0.2) / 1.4); rrect(d, x - 200, y - 22, x + 200, y + 22, 12, 5, WHITE)
        if f > 0.02: d.rounded_rectangle([(x - 194) * S, (y - 16) * S, (x - 194 + 388 * f) * S, (y + 16) * S], radius=8 * S, fill=acc())
        if label: txt(d, x, y - 52, label, 30, GREY)
    elif kind == "cal":
        a, b = label.split("|")
        for cx, s in ((x - 130, a), (x + 130, b)):
            rrect(d, cx - 105 * k, y - 60 * k, cx + 105 * k, y + 60 * k, 12, 5, acc() if cx > x else WHITE, fill=(0, 0, 0))
            txt(d, cx, y, s, int(34 * k), acc() if cx > x else WHITE)
    elif kind == "num": txt(d, x, y, label, int(120 * k), acc())
def world(d, t):
    ground(d, G, t0=-1.0)
    i = max(k for k, s in enumerate(stick.SCENES) if t >= s[0] - 1e-6)
    last = i == len(stick.SCENES) - 1
    if cfg["figs"] == "two":
        figure(d, 290, G, hair=True, k=1.4, cheer=1.0 if last else 0.0); txt(d, 290, G + 62, cfg["names"][0], 26)
        figure(d, 790, G, k=1.4); txt(d, 790, G + 62, cfg["names"][1], 26, GREY)
    else:
        figure(d, 540, G, hair=True, k=1.4, cheer=1.0 if last else 0.0); txt(d, 540, G + 62, cfg["names"][0], 26)
    st = cfg["scenes"][i]; s0 = stick.SCENES[i][0]
    for kind, label, dt, slot in st[4]:
        draw_prop(d, t, (-1.0 if i == 0 and dt <= 0 else s0 + dt), kind, label, slot)
    if last:
        confetti(d, t, s0 + 0.3)
stick.ACC = (46, 229, 157); stick.WOB = 1.4; stick.ANIM = True; stick.PUSH = 0.04; stick.WORLD = world
stick.SHAKES = []
SFX = [[0.15, "pop"]]
for i, s in enumerate(cfg["scenes"]):
    s0 = stick.SCENES[i][0]
    if i: SFX.append([s0 - 0.02, "swipe"])
    for kind, label, dt, slot in s[4]:
        if i == 0 and dt <= 0: continue
        SFX.append([s0 + dt + 0.05, "chime" if kind in ("star", "ok") else ("thud" if kind == "x" else "pop")])
SFX.append([stick.SCENES[-1][0] + 0.3, "chime"])
json.dump(SFX, open(os.path.join(out, "sfx.json"), "w"))
if __name__ == "__main__": stick.main()
