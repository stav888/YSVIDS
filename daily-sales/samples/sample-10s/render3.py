"""10 s sample v3: different animation per topic. Env CFG=json, ACCENT=RRGGBB, VARIANT=ask|price."""
import sys, os, json
CFG=json.load(open(os.environ["CFG"],encoding="utf8")); VAR=os.environ["VARIANT"]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stick"))
import stick
from stick import *
stick.setup(sys.argv[1], [], None, "FOLLOW FOR MORE SALES RULES", sys.argv[2] if len(sys.argv) > 2 else "ffmpeg")
A, B, C = 0.0, T(4), T(8)
stick.SCENES = [(A, "SALES RULE", CFG["a"], ""), (B, CFG["b0"], CFG["b"], CFG["bs"]), (C, CFG["c0"], CFG["c"], "")]
G = 1300
def acc(): return stick.ACC
def qmark(d, x, y, t, t0, size=90):
    k = pop((t - t0) / 0.35)
    if k > 0.02:
        y2 = y - min(1.0, (t - t0) / 1.2) * 40
        txt(d, x, y2, "?", int(size * k), acc())
def heart(d, x, y, s, col):
    r = 10 * s
    for cx in (x - r, x + r): circ(d, cx, y, r, 5, fill=col, col=col)
    d.polygon([((x - 2 * r + 1) * S, (y + r * 0.6) * S), ((x + 2 * r - 1) * S, (y + r * 0.6) * S), (x * S, (y + 2.6 * r) * S)], fill=col)
def bubble(d, x0, y0, x1, y1, tailx):
    rrect(d, x0, y0, x1, y1, 26, 4, WHITE, fill=(0, 0, 0))
    d.polygon([((tailx - 16) * S, (y1 - 1) * S), ((tailx + 16) * S, (y1 - 1) * S), (tailx * S, (y1 + 30) * S)], fill=(0, 0, 0), outline=WHITE)
    line(d, [(tailx - 15, y1), (tailx + 15, y1)], 6, (0, 0, 0))
def star(d, x, y, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append(((x + math.cos(a) * rr) * S, (y + math.sin(a) * rr) * S))
    d.polygon(pts, fill=col)
def confetti(d, t, t0, n=26):
    if t < t0: return
    rnd = random.Random(3)
    for i in range(n):
        x = rnd.uniform(90, 990); sp = rnd.uniform(260, 520); ph = rnd.uniform(0, 1.2)
        y = 760 + ((t - t0 - ph * 0.3) * sp) % 560 if t - t0 > ph * 0.3 else None
        if y: d.rectangle([(x - 7) * S, y * S, (x + 7) * S, (y + 14) * S], fill=acc() if i % 2 else WHITE)

def world_ask(d, t):
    ground(d, G, t0=0.0)
    if t < C:
        SX, BX = 290, 790
        figure(d, SX, G, hair=True, k=1.4); txt(d, SX, G + 60, "YOU", 26)
        figure(d, BX, G, k=1.4); txt(d, BX, G + 60, "BUYER", 26, GREY)
        lean = 0
        for i, t0 in enumerate((0.15, 0.6, 1.05)): qmark(d, SX + 60 + i * 50, 880 - i * 8, t, t0)
        if t > 0.5 and t < B:  # buyer thinks "..."
            for i in range(3):
                if int(t * 3) % 4 > i - 0: circ(d, BX - 40 + i * 40, 1040, 9, 4, fill=WHITE)
        if t >= B:  # buyer opens up: bubble with heart, hearts float to seller
            k = pop((t - B - 0.1) / 0.35)
            if k > 0.02:
                bubble(d, BX - 130, 880, BX + 130, 1010, BX); heart(d, BX, 925, 3.0 * k, acc())
            for i, t0 in enumerate((B + 0.35, B + 0.75, B + 1.15)):
                u = (t - t0) / 0.8
                if 0 <= u < 1:
                    heart(d, lerp(BX - 60, SX + 40, ease(u)), 960 - math.sin(u * math.pi) * 170 - u * 60, 1.8, acc())
            tag(d, SX + 40, 800, CFG["t1"], 30, t0=B + 0.2)
    else:  # podium
        u = ease((t - C) / 0.5)
        for x, h, lab in ((290, 150, "1"), (790, 70, "2")):
            hh = h * u
            rrect(d, x - 120, G - hh, x + 120, G, 4, 5, WHITE, fill=(0, 0, 0))
            if hh > 40: txt(d, x, G - hh / 2, lab, 60, acc() if lab == "1" else GREY)
        cheer = 1.0 if t > C + 0.6 else 0.0
        figure(d, 290, G - 150 * u, hair=True, k=1.4, cheer=cheer); txt(d, 290, G + 60, "YOU", 26)
        figure(d, 790, G - 70 * u, k=1.4); txt(d, 790, G + 60, "RIVAL", 26, GREY)
        if t > C + 0.5: star(d, 290, 880 + math.sin(t * 5) * 6, 52 * pop((t - C - 0.5) / 0.4), acc())
        confetti(d, t, C + 0.7)
        tag(d, 790, 960, CFG["t2"], 30, t0=C + 1.0)

def world_price(d, t):
    ground(d, G, t0=0.0)
    if t < C:
        walk0, walk1 = B + 0.1, B + 1.2
        if t < walk0: sx, bx, w = 230, 850, 0.0
        elif t < walk1:
            u = ease((t - walk0) / (walk1 - walk0)); sx, bx, w = lerp(230, 430, u), lerp(850, 650, u), t * 10
        else: sx, bx, w = 430, 650, 0.0
        figure(d, sx, G, walk=w, hair=True, k=1.4); txt(d, sx, G + 60, "YOU", 26)
        figure(d, bx, G, walk=-w if w else 0.0, k=1.4); txt(d, bx, G + 60, "BUYER", 26, GREY)
        if t < B:   # price tag swings down from a string at the top
            k = ease((t - 0.3) / 0.6)
            sw = math.sin(t * 3.2) * 0.22 * (1 - clamp((t - 0.3) / 3.4) * 0.5)
            px, py = 540, 760; L = 120 + 100 * k; ex, ey = px + math.sin(sw) * L, py + math.cos(sw) * L
            line(d, [(px, py), (ex, ey)], 3, GREY); circ(d, ex, ey - 4, 8, 4)
            rrect(d, ex - 95, ey, ex + 95, ey + 120, 14, 5, acc(), fill=(0, 0, 0)); txt(d, ex, ey + 60, "$49", 66, acc())
            tag(d, 540, 1100, CFG["t1"], 30, t0=0.9)
        else:
            if t < B + 1.1:   # hidden fees bounce away, crossed out
                for i, x in enumerate((150, 540, 930)):
                    u = (t - B - 0.05 - i * 0.08)
                    if u > 0:
                        y = 900 - abs(math.sin(u * 4)) * 90 * max(0, 1 - u / 1.0)
                        rrect(d, x - 85, y - 30, x + 85, y + 30, 8, 4, GREY, fill=(0, 0, 0)); txt(d, x, y, "FEE", 32, GREY)
                        if u > 0.5:
                            line(d, [(x - 95, y - 40), (x + 95, y + 40)], 7, acc()); line(d, [(x + 95, y - 40), (x - 95, y + 40)], 7, acc())
                tag(d, 540, 1030, CFG["t2"], 30, t0=B + 0.2)
            if t > walk1:   # handshake + check
                lx, rx = sx + 42, bx - 42
                line(d, [(sx, G - 140), (540, G - 108)], 6); line(d, [(bx, G - 140), (540, G - 108)], 6)
                k = pop((t - walk1) / 0.4)
                circ(d, 540, 900, 55 * k, 7, col=acc()); line(d, [(540 - 24 * k, 902), (540 - 6 * k, 922 * 1 - 0.0), (540 + 30 * k, 876)], 8, acc()) if k > 0.5 else None
    else:   # balance scale
        u = pop((t - C) / 1.0); th = math.radians(16) * u + math.sin(t * 2) * 0.01
        px, py, Lb = 540, 960, 340
        line(d, [(px, py), (px, G)], 6); line(d, [(px - 120, G), (px + 120, G)], 7)
        lx, ly = px - math.cos(th) * Lb, py + math.sin(th) * Lb; rx, ry = px + math.cos(th) * Lb, py - math.sin(th) * Lb
        line(d, [(lx, ly), (rx, ry)], 7); circ(d, px, py, 14, 6, fill=WHITE)
        for (x, y, col, lab) in ((lx, ly, acc(), "$49"), (rx, ry, GREY, "FEES?")):
            line(d, [(x, y), (x - 70, y + 110)], 3, GREY); line(d, [(x, y), (x + 70, y + 110)], 3, GREY)
            line(d, [(x - 100, y + 110), (x + 100, y + 110)], 6)
            txt(d, x, y + 68, lab, 40, col)
        if t > C + 0.7: tag(d, lx, ly - 70, "HONEST", 30, t0=C + 0.7)
        if t > C + 1.0: star(d, lx, ly - 150, 40 * pop((t - C - 1.0) / 0.4), acc())

stick.ACC = tuple(int(os.environ.get("ACCENT", "FFD60A")[i:i + 2], 16) for i in (0, 2, 4)); stick.WOB = 1.4
stick.ANIM = True
if VAR == "ask":
    stick.PUSH = 0.06; stick.SHAKES = [C + 0.05]; stick.WORLD = world_ask
    SFX = [[0.15, "pop"], [0.6, "pop"], [1.05, "pop"], [B - 0.02, "swipe"], [B + 0.1, "pop"], [B + 0.35, "tick"], [B + 0.75, "tick"], [B + 1.15, "tick"],
           [C - 0.02, "swipe"], [C + 0.05, "thud"], [C + 0.55, "chime"], [C + 1.0, "pop"]]
else:
    stick.PUSH = 0.0; stick.SHAKES = [B + 1.2, C + 0.1]; stick.WORLD = world_price
    SFX = [[0.1, "whoosh"], [0.9, "pop"], [B - 0.02, "swipe"], [B + 0.05, "thud"], [B + 0.13, "thud"], [B + 0.21, "thud"], [B + 0.3, "pop"],
           [B + 1.2, "thud"], [B + 1.25, "chime"], [C - 0.02, "swipe"], [C + 0.1, "thud"], [C + 0.7, "pop"], [C + 1.0, "chime"]]
if __name__ == "__main__":
    json.dump(SFX, open(os.path.join(sys.argv[1], "sfx.json"), "w"))
    stick.main()
