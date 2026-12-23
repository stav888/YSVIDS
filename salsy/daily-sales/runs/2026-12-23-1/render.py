"""2026-12-23 video 1: cold calling script -> three step map. stick-v3, green accent, own animation (paper throw, trust meter, flags, hearts, phone tally)."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stick"))
import stick
from stick import *
from props import *
stick.setup(sys.argv[1], [], None, "FOLLOW FOR MORE SALES RULES", sys.argv[2] if len(sys.argv) > 2 else "ffmpeg")
A, R, B, S1, S2, S3, C, D, E = 0.0, T(15), T(24), T(31), T(42), T(58), T(71), T(90), T(103)
stick.SCENES = [
    (A, "COLD CALLING", ["THROW AWAY", "YOUR SCRIPT"], ""),
    (R, "TRUST DIES IN", ["5 SECONDS"], "WHEN THEY HEAR YOU READ"),
    (B, "USE A", ["3 STEP MAP"], "NOT LINES"),
    (S1, "STEP 1", ["WHY YOU", "CALL"], "ONE SENTENCE"),
    (S2, "STEP 2", ["ASK ONE", "REAL QUESTION"], "THEN LISTEN"),
    (S3, "STEP 3", ["OFFER A SMALL", "NEXT STEP"], ""),
    (C, "SCRIPT VS MAP", ["SOUND LIKE", "A HUMAN"], "WHO CARES"),
    (D, "TOMORROW", ["3 BULLETS", "10 CALLS"], ""),
    (E, "ONE RULE", ["MAP,", "NOT SCRIPT."], "")]
G = 1300
BINX, BX = 985, 780
FL = [(365, "1"), (485, "2"), (605, "3")]
SELLER = [(0, 200), (B + 0.9, 200), (S1 + 0.8, 320), (S2 - 0.1, 320), (S2 + 0.9, 440), (S3 - 0.1, 440), (S3 + 0.9, 560)]

def world(d, t):
    ground(d, G, t0=0.0)
    if t < C:
        sx, mv = track(t, SELLER)
        figure(d, sx, G, walk=(t * 10 if mv else 0.0), hair=True, k=1.4, hold=None)
        txt(d, sx, G + 60, "YOU", 26)
        figure(d, BX, G, k=1.4); txt(d, BX, G + 60, "BUYER", 26, GREY)
        trash(d, BINX, G, shake=(math.sin(t * 60) * 5 * clamp(1 - (t - B - 0.85) / 0.3) if B + 0.85 < t < B + 1.2 else 0.0))
        # phase 1: reading the script, buyer bored, trust meter drains
        if t < B:
            paper(d, sx + 78, G - 205, 130, 180)
            tag(d, sx + 20, 800, "READING...", 28, t0=-1)
            for i in range(3):
                ph = (t * 0.7 + i / 3) % 1.0
                txt(d, BX + 45 + ph * 40, 1075 - ph * 130, "Z", 30 + i * 8, tuple(int(v * (1 - ph)) for v in GREY))
            p = 1.0 - clamp((t - R) / (T(23) + 0.4 - R))
            rrect(d, BX - 110, 880, BX + 110, 920, 10, 4, WHITE)
            if p > 0.02: d.rounded_rectangle([(BX - 104) * S, 886 * S, (BX - 104 + 208 * p) * S, 914 * S], radius=6 * S, fill=acc() if p > 0.35 else GREY)
            txt(d, BX, 850, "TRUST", 26, GREY)
        # phase 2: paper is thrown away
        elif t < B + 0.9:
            u = (t - B) / 0.85
            x = lerp(sx + 78, BINX, ease(u)); y = lerp(G - 205, G - 120, u * u) - math.sin(u * math.pi) * 520
            r = 34 if u > 0.15 else 60
            if u < 1.0:
                if u < 0.15: paper(d, x, y, 130, 180)
                else:
                    circ(d, x, y, r, 5, fill=(0, 0, 0), col=GREY); line(d, [(x - 14, y - 6), (x + 10, y + 12)], 3, GREY); line(d, [(x + 12, y - 14), (x - 6, y + 14)], 3, GREY)
        # phase 3: the map, flag by flag
        if t >= B + 0.9:
            for (fx, lab), t0 in zip(FL, (S1, S2, S3)): flag(d, fx, G, lab, t, t0)
            if B + 0.9 < t < S1 + 1.0:
                ds = 0
        if S1 <= t < S2: tag(d, 540, 790, "WHY I CALL", 30, t0=S1 + 0.1)
        if S2 <= t < S3:
            tag(d, 540, 790, "ASK, THEN LISTEN", 30, t0=S2 + 0.1)
            qmark(d, sx + 40, 930, t, S2 + 0.3)
            if t > T(51):   # sound waves travel from buyer to seller while the buyer talks
                for i in range(3):
                    u = ((t - T(51)) * 0.9 + i / 3) % 1.0
                    r = 40 + u * 120
                    d.arc([(BX - 80 - r) * S, (1080 - r) * S, (BX - 80 + r) * S, (1080 + r) * S], 150, 210, fill=tuple(int(v * (1 - u)) for v in acc()), width=6 * S)
        if S3 <= t < C:
            tag(d, 540, 790, "10 MIN CALL", 30, t0=S3 + 0.1)
            k = pop((t - S3 - 0.4) / 0.4)
            if k > 0.02:
                cx, cy = BX, 900
                rrect(d, cx - 62 * k, cy - 56 * k, cx + 62 * k, cy + 56 * k, 10, 5, WHITE, fill=(0, 0, 0))
                d.rectangle([(cx - 62 * k) * S, (cy - 56 * k) * S, (cx + 62 * k) * S, (cy - 24 * k) * S], fill=acc())
                txt(d, cx, cy + 14 * k, "10", int(54 * k), WHITE)
            if t > T(70): star(d, BX, 1030, 36 * pop((t - T(70)) / 0.4), acc())
    elif t < D:
        # script vs map
        figure(d, 300, G, k=1.4); txt(d, 300, G + 60, "EVERYONE ELSE", 24, GREY)
        paper(d, 300 + 78, G - 205, 130, 180, GREY)
        tag(d, 300, 800, "SCRIPT", 30, t0=C + 0.1)
        figure(d, 780, G, hair=True, k=1.4, cheer=0.0); txt(d, 780, G + 60, "YOU", 26)
        if t > T(79): flag(d, 880, G, "MAP", t, T(79))
        tag(d, 780, 800, "HUMAN", 30, t0=T(84))
        for i, t0 in enumerate((T(88), T(88) + 0.3, T(88) + 0.6)):
            u = (t - t0) / 1.1
            if 0 <= u < 1: heart(d, 780 + (i - 1) * 55, 1000 - u * 190, 1.8, tuple(int(v * (1 - u * 0.6)) for v in acc()))
    elif t < E:
        # tomorrow: three bullets, ten calls
        rrect(d, 120, 880, 470, 1230, 14, 5, WHITE, fill=(0, 0, 0))
        for i, t0 in enumerate((T(93), T(94), T(95))):
            k = pop((t - t0 - 0.1) / 0.3)
            if k > 0.02:
                y = 960 + i * 100
                circ(d, 170, y, 11 * k, 4, fill=acc(), col=acc()); line(d, [(205, y), (205 + 215 * k, y)], 6, GREY)
        figure(d, 790, G, hair=True, k=1.4, hold="phone"); txt(d, 790, G + 60, "YOU", 26)
        for i in range(10):
            k = pop((t - (T(100) + i * 0.07)) / 0.3)
            if k > 0.02: phone(d, 135 + i * 90, 720, acc() if i % 2 == 0 else WHITE, 40 * k, 66 * k)
    else:
        u = pop((t - E) / 0.5)
        figure(d, 540, G, hair=True, k=1.4, cheer=1.0 if t > E + 0.3 else 0.0); txt(d, 540, G + 60, "YOU", 26)
        flag(d, 760, G, "MAP", t, E + 0.2)
        if t > E + 0.4: star(d, 540, 900 + math.sin(t * 5) * 6, 56 * pop((t - E - 0.4) / 0.4), acc())
        tag(d, 300, 1000, "NOT SCRIPT", 30, t0=E + 0.8)
        confetti(d, t, E + 0.6)

stick.ACC = (46, 229, 157); stick.WOB = 1.4; stick.ANIM = True
stick.PUSH = 0.05; stick.SHAKES = [B + 0.85, E + 0.05]; stick.WORLD = world
SFX = [[0.15, "pop"], [R, "tick"], [B - 0.02, "swipe"], [B + 0.05, "whoosh"], [B + 0.85, "thud"], [S1 - 0.02, "swipe"], [S1 + 0.1, "pop"],
       [S2 - 0.02, "swipe"], [S2 + 0.1, "pop"], [S2 + 0.3, "pop"], [T(51), "tick"], [T(51) + 0.4, "tick"], [T(51) + 0.8, "tick"],
       [S3 - 0.02, "swipe"], [S3 + 0.1, "pop"], [S3 + 0.4, "pop"], [T(70), "chime"], [C - 0.02, "swipe"], [C + 0.1, "pop"], [T(79), "pop"], [T(84), "pop"],
       [T(88), "tick"], [T(88) + 0.3, "tick"], [T(88) + 0.6, "tick"], [D - 0.02, "swipe"], [T(93) + 0.1, "pop"], [T(94) + 0.1, "pop"], [T(95) + 0.1, "pop"]] \
      + [[T(100) + i * 0.07, "tick"] for i in range(10)] + [[E - 0.02, "swipe"], [E + 0.05, "thud"], [E + 0.4, "chime"], [E + 0.8, "pop"]]
if __name__ == "__main__":
    json.dump(SFX, open(os.path.join(sys.argv[1], "sfx.json"), "w"))
    stick.main()
