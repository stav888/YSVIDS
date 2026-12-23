"""2026-12-23 video 2: shop clarity (sign, audience, next step). stick-v3, green accent, own animation (cluttered sign falls, typed sign, door, coin, fog)."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stick"))
import stick
from stick import *
from props import *
stick.setup(sys.argv[1], [], None, "FOLLOW FOR MORE SALES RULES", sys.argv[2] if len(sys.argv) > 2 else "ffmpeg")
A, B, T1, T2, T3, F, Gt, H = 0.0, T(11), T(25), T(42), T(58), T(74), T(89), T(103)
stick.SCENES = [
    (A, "SMALL BUSINESS TIPS", ["YOUR SHOP IS", "CONFUSING", "YOUR BUYERS"], ""),
    (B, "3 TIPS THAT", ["ATTRACT", "BUYERS"], "START WITH A CLEAR SIGN"),
    (T1, "TIP 1", ["SAY WHAT YOU", "SELL"], "IN ONE LINE"),
    (T2, "TIP 2", ["SAY WHO", "IT IS FOR"], "NOT EVERYONE"),
    (T3, "TIP 3", ["SHOW THE", "NEXT STEP"], "NO GUESSING"),
    (F, "MOST SHOPS FAIL", ["THE PATH", "IS FOGGY"], ""),
    (Gt, "TODAY", ["CUT WHAT", "DOESN'T HELP"], ""),
    (H, "ONE RULE", ["CLEAR SIGN,", "CLEAR PATH."], "")]
G = 1300
X0, X1 = 330, 1010
DX0, DX1 = 730, 860
JUNK = [("SALE??", 400, 0.20), ("NEW!", 560, -0.15), ("50% MAYBE", 730, 0.12), ("OPEN?", 900, -0.2)]

def shop(d, t, sign, awning=True):
    rrect(d, X0, 900, X1, G, 6, 5)
    rrect(d, X0 - 10, 780, X1 + 10, 880, 8, 6, WHITE, fill=(0, 0, 0))
    rrect(d, 380, 940, 660, 1130, 6, 4, GREY)           # window
    open_k = clamp((t - (T(62) + 0.3)) / 0.3) * (1 - clamp((t - (T(62) + 1.2)) / 0.3))
    rrect(d, DX0, 940, DX1, G, 4, 5, WHITE, fill=(0, 0, 0))
    if open_k > 0: d.rectangle([DX0 * S + 8, 946 * S, (DX0 + 130 * (1 - open_k * 0.85)) * S, (G - 4) * S], fill=(25, 25, 25))
    if sign: txt(d, (X0 + X1) / 2, 830, sign, 44, acc())

def world(d, t):
    ground(d, G, t0=0.0)
    figure(d, 170 if t < T(62) else 170, G, k=1.4) if t < T(60) else None
    # buyer
    if t < T(60):
        figure(d, 170, G, k=1.4); txt(d, 170, G + 60, "BUYER", 26, GREY)
    elif t < T(62) + 0.9:
        bx, mv = track(t, [(T(60), 170), (T(62) + 0.8, 790)])
        figure(d, bx, G, walk=t * 10 if mv else 0.0, k=1.4)
    # sign text per phase
    if t < B: sign = None
    elif t < T1: sign = ""
    elif t < T2: sign = "HANDMADE CANDLES"[:int(clamp((t - T1 - 0.3) / 1.6) * 16)]
    elif t < T3: sign = "HANDMADE CANDLES"
    else: sign = "HANDMADE CANDLES"
    if t < B: shop(d, t, None)
    elif t < F or t >= Gt: shop(d, t, sign)
    else: shop(d, t, sign)
    # hook: clutter on the sign, buyer confused
    if t < B + 1.2:
        for i, (s, x, a) in enumerate(JUNK):
            u = clamp((t - B) / 1.1); fall = u * u * 620 if t >= B else 0
            y = 830 + fall; xx = x + (i - 1.5) * 30 * u
            if y < 1330: tag(d, xx, y, s, 28 - 2 * i % 3)
        if t < B:
            for i in range(3):
                qmark(d, 150 + i * 36, 1000 - ((t * 60 + i * 40) % 100), t, 0.2 * i, 38 + i * 6)
    if T1 <= t < T2: tag(d, 540, 690, "WHAT", 30, t0=T1 + 0.1)
    if T2 <= t < F:
        k = pop((t - T2 - 0.3) / 0.4)
        if k > 0.02:
            txt(d, 670, 1210 - 0, "", 10)
            tag(d, 520, 700, "FOR GIFT BUYERS", 30, t0=T2 + 0.3)
    if T3 <= t < F:
        k = pop((t - T3 - 0.2) / 0.4)
        if k > 0.02:
            y = 1100 + math.sin(t * 6) * 8
            line(d, [(560, 1020 - 0), (600, 1060), (560, 1100)], 0, WHITE) if False else None
            tag(d, 795, 900 + 0, "ORDER HERE", int(26), t0=T3 + 0.3) if False else None
            tag(d, 795, 905, "ORDER HERE", 26, t0=T3 + 0.3)
            line(d, [(795, 945 + math.sin(t * 6) * 8 + 0), (795, 975 + math.sin(t * 6) * 8)], 6, acc())
    if T(70) - 0.2 <= t < F:
        k = pop((t - T(70)) / 0.4)
        if k > 0.02: circ(d, 795, 760 - (t - T(70)) * 20 * 0, 40 * k, 6, col=acc()); txt(d, 795, 760, "$", int(48 * k), acc())
    if F <= t < Gt:
        for i in range(4):
            cx = 250 + i * 190 + math.sin(t * 1.5 + i) * 25; cy = 1150 + (i % 2) * 70
            for dx, dy, r in ((0, 0, 70), (70, 15, 55), (-65, 20, 50)):
                d.ellipse([(cx + dx - r) * S, (cy + dy - r * 0.6) * S, (cx + dx + r) * S, (cy + dy + r * 0.6) * S], outline=GREY, width=3 * S)
        bx = 600 + math.sin(t * 1.3) * 160
        figure(d, bx, G, walk=t * 6, k=1.4); qmark(d, bx + 20, 1010, t, F + 0.3, 44)
    if Gt <= t < H:
        for i, s in enumerate(("POPUP", "OLD SALE", "5 FONTS")):
            u = clamp((t - Gt - 0.4 - i * 0.5) / 0.5)
            x = 250 + i * 250 + u * u * 900; y = 1000 + i * 70
            if x < 1100:
                tag(d, x, y, s, 30, t0=Gt + 0.1)
                if u == 0 and t > Gt + 0.6 + i * 0.5:
                    d_ = 40; line(d, [(x - d_, y - d_), (x + d_, y + d_)], 7, acc()); line(d, [(x + d_, y - d_), (x - d_, y + d_)], 7, acc())
    if t >= H:
        for i, bx in enumerate((180, 300)):
            x, mv = track(t, [(H, bx), (H + 1.2, 790 + i * 40)]) if False else (lerp(bx, 780 + i * 40, ease((t - H) / 1.5)), t < H + 1.5)
            figure(d, x, G, walk=t * 10 if mv else 0.0, cheer=0.0 if mv else 1.0, k=1.4)
        if t > H + 1.4: star(d, 540, 700 + math.sin(t * 5) * 6, 54 * pop((t - H - 1.4) / 0.4), acc())
        confetti(d, t, H + 1.4)

stick.ACC = (46, 229, 157); stick.WOB = 1.4; stick.ANIM = True
stick.PUSH = 0.05; stick.SHAKES = [B + 0.15, H + 1.4]; stick.WORLD = world
SFX = [[0.15, "pop"], [0.8, "tick"], [1.6, "tick"], [B - 0.02, "swipe"], [B + 0.1, "whoosh"], [B + 1.1, "thud"],
       [T1 - 0.02, "swipe"]] + [[T1 + 0.3 + i * 0.1, "tick"] for i in range(16)] + \
      [[T2 - 0.02, "swipe"], [T2 + 0.3, "pop"], [T3 - 0.02, "swipe"], [T3 + 0.3, "pop"], [T(62) + 0.3, "thud"], [T(70), "chime"],
       [F - 0.02, "swipe"], [F + 0.3, "pop"], [Gt - 0.02, "swipe"], [Gt + 0.1, "pop"], [Gt + 0.9, "swipe"], [Gt + 1.4, "swipe"], [Gt + 1.9, "swipe"],
       [H - 0.02, "swipe"], [H + 1.4, "chime"], [H + 1.45, "thud"]]
if __name__ == "__main__":
    json.dump(SFX, open(os.path.join(sys.argv[1], "sfx.json"), "w"))
    stick.main()
