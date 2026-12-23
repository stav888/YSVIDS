import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
def tick(d, x, y, r, u, col=(38, 140, 80), w=12):
    if u <= 0: return
    a = ease(u * 2); b = ease(u * 2 - 1)
    ln(d, [(x - r, y), (x - r + r * .7 * a, y + r * .7 * a)], col, w)
    if b > 0: ln(d, [(x - r * .3, y + r * .7), (x - r * .3 + r * 1.3 * b, y + r * .7 - r * 1.5 * b)], col, w)
SC = [
 ["You|s don't|s need|s", "MOTIVATION.|b", "You|s need|s PROOF.|g"],
 ["Real|s SELF|g GROWTH|g", "MOTIVATION|g does|s not", "come|s from|s a|s VIDEO,|b", "it|s comes|s from|s watching", "YOURSELF|h KEEP|h", "a|s PROMISE.|h"],
 ["So|s make|s one|s PROMISE|h", "SO|b SMALL|b that|s you", "cannot|s miss|s it,|s like|s ONE|g", "SALES|g CALL|g before|s lunch,|s", "or|s TEN|h PAGES|h before|s bed.|s"],
 ["KEEP|g IT|g TODAY,|g", "MARK|h it|s down,|s", "and|s keep|s it|s AGAIN|g", "TOMORROW.|h"],
 ["After|s a|s WEEK|h you|s have", "SEVEN|g pieces|s of|s PROOF,|g", "and|s after|s a|s MONTH|h you|s stop", "HOPING|b you|s are|s disciplined,|s", "because|s you|s have|s SEEN|g IT.|g"],
 ["If|s you|s MISS|b A|b DAY,|b", "do|s not|s start|s over,|s", "just|s NEVER|g", "miss|s TWICE.|g"],
 ["CONFIDENCE|h is|s not", "a|s FEELING|b you|s wait|s for,|s", "it|s is|s a|s RECORD|g", "you|s BUILD.|g"],
 ["Follow|s for|s more", "success|g rules.|g"],
]
def board(d, n, x0=500, y0=1010, cols=5, rows=4, miss=None, c=92, sc=1.0):
    """calendar with n ticks; n may be fractional"""
    W = cols * c + 30; H = rows * c + 90
    rr(d, x0 + 7, y0 + 9, x0 + W + 7, y0 + H + 9, 22, (205, 205, 208))
    rr(d, x0, y0, x0 + W, y0 + H, 22, (255, 255, 255), (205, 208, 214), 4); rr(d, x0, y0, x0 + W, y0 + 62, 22, RED)
    txt(d, x0 + W / 2, y0 + 31, "PROOF", 36, (255, 255, 255))
    for k in range(cols * rows):
        x = x0 + 15 + (k % cols) * c; y = y0 + 76 + (k // cols) * c
        rr(d, x + 5, y + 5, x + c - 5, y + c - 5, 10, (238, 240, 244))
        if k == miss and n > k: cross(d, x + c / 2, y + c / 2, c * .22, (n - k) * 1.5, w=9)
        elif n > k: tick(d, x + c / 2, y + c / 2, c * .27, n - k, w=10)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 230
    if si == 0:
        P["aR"] = 85; P["mood"] = "neutral" if t < T(4) else "happy"
        bubble(d, 250, 900, "I'll start when\nI feel ready", 1, (240, 1010), size=36); cross(d, 250, 900, 80, (t - .5) / .5)
        board(d, 2 + t * 3.2)
    elif si == 1:
        if t < T(17):
            P["mood"] = "neutral"; phone(d, 720, G, .85)
            poly(d, [(680, 1210), (680, 1310), (765, 1260)], RED)
            cross(d, 720, 1260, 120, (t - T(16)) / .4, w=20)
        else: P["mood"] = "happy"; P["aR"] = 85; board(d, clamp((t - T(21)) / .5) if t > T(21) else 0, y0=1030)
    elif si == 2:
        P["mood"] = "happy"
        if t < T(37): tag(d, 700, 1250, "ONE PROMISE", BLU, sc=pop(t, T(28)) * lerp(1.4, .8, ease((t - T(30)) * 2)), size=52)
        else:
            P["phone"] = t < T(43); P["aR"] = 150 if t < T(43) else 60
            tag(d, 700, 1150, "1 CALL BEFORE LUNCH", GRN, sc=pop(t, T(37)), size=38)
            if t > T(43): tag(d, 700, 1290, "10 PAGES BEFORE BED", BLU, sc=pop(t, T(43)), size=38)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 85 + 10 * math.sin(t * 8)
        board(d, clamp((t - T(50)) / .4) + (clamp((t - T(56)) / .4) if t > T(56) else 0), y0=960)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 85
        u = 7 * clamp((t - T(60)) / (T(66) - T(60))) if t < T(68) else 7 + 23 * clamp((t - T(68)) / (T(76) - T(68)))
        board(d, max(0, u), x0=480, y0=1010, cols=7, rows=5, c=72)
        if t > T(80): P["aR"] = 150
    elif si == 5:
        P["mood"] = "sad" if t < T(91) else "happy"; P["aR"] = 85
        n = 10 + clamp((t - T(84)) / .4) if t < T(92) else 11 + 4 * clamp((t - T(92)) / 1.0)
        board(d, n, y0=960, miss=10)
    elif si == 6:
        P["mood"] = "neutral" if t < T(103) else "happy"
        if t < T(103): clock(d, 720, 1220, 150, (t - t0) * 260, 1); tag(d, 720, 1430, "STILL WAITING", GRYC, sc=pop(t, T(101)), size=34)
        else:
            P["aR"] = 85; h = ease((t - T(103)) / 1.0)
            for k in range(5):
                u = clamp(h * 5 - k); H = (70 + k * 75) * u; rr(d, 500 + k * 96, G - H, 580 + k * 96, G, 8, GRN)
                if u >= 1: tick(d, 540 + k * 96, G - H + 34, 18, 1, (255, 255, 255), 8)
    elif si == 7: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    draw_char(d, X, G, P)
    confetti(d, t, T(108) + .1, 720, 1100, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (16, 28, 37, 43, 50, 56, 66, 80, 84, 92, 103)], [T(80), T(108)], hook=True)
if __name__ == "__main__": E.main()
