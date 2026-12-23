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
 ["Show|h your|h", "HIGHEST|b PRICE|b", "FIRST.|b"],
 ["One|s of|s the|s simplest", "PRICING|g TRICKS|g", "for|s MORE|g SALES|g is", "the|s ORDER|h you|s show|s your|s options,|s", "because|s the|s FIRST|h NUMBER|h", "becomes|s the|s YARDSTICK.|b"],
 ["Open|s with|s a", "$50|b dollar|- PLAN,|b", "and|s your|s $100|h dollar|- plan", "feels|s EXPENSIVE.|b"],
 ["Open|s with|s a", "$300|g hundred|- dollar|- PLAN,|g", "and|s that|s same|s $100|h", "feels|s EASY.|g"],
 ["Nothing|s about|s the", "PRODUCT|h CHANGED,|h", "only|s what|s the|s buyer", "COMPARES|b it|s to.|s"],
 ["But|s KEEP|h IT|h HONEST,|g", "because|s the|s TOP|h OPTION|h", "has|s to|s BE|g REAL,|g", "and|s it|s has|s to|s be", "WORTH|g the|s MONEY.|g"],
 ["Then|s explain|s WHO|h", "each|s option|s is|s FOR,|h", "and|s let|s the|s BUYER|g", "CHOOSE.|g"],
 ["Start|s LOW|b and", "every|s step|s feels|s like|s a|s CLIMB,|b", "start|s HIGH|g and", "the|s MIDDLE|g looks|s SMART.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def card(d, x, y, p, name, col, sc=1.0, hi=False):
    if sc <= .02: return
    w, h = 105 * sc, 130 * sc
    rr(d, x - w + 6, y - h + 8, x + w + 6, y + h + 8, 22 * sc, (205, 205, 208))
    rr(d, x - w, y - h, x + w, y + h, 22 * sc, (255, 255, 255), col, 10 if hi else 5)
    rr(d, x - w, y - h, x + w, y - h + 62 * sc, 22 * sc, col)
    txt(d, x, y - h + 31 * sc, name, 30 * sc, (255, 255, 255)); txt(d, x, y + 32 * sc, p, 62 * sc, (40, 40, 45))
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "happy"}; X = 230; showP = True
    if si == 0:
        P["aR"] = 95 + 8 * math.sin(t * 8)
        k = 1.12 + .05 * math.sin(t * 6)
        card(d, 590, 1090, "$300", "TOP", GRN, k, True)
        card(d, 790, 1330, "$50", "BASIC", GRYC, .8); cross(d, 790, 1330, 70, (t - .35) / .5)
    elif si == 1:
        P["aR"] = 90
        for k, (p, n, c) in enumerate((("$300", "TOP", GRN), ("$100", "MIDDLE", BLU), ("$50", "BASIC", GRYC))):
            card(d, 530 + k * 205, 1260, p, n, c, pop(t, t0 + .3 + k * .3) * .88, k == 0 and t > T(22))
        if t > T(22): tag(d, 530, 1440, "FIRST", RED, sc=pop(t, T(22)), size=34)
    elif si == 2:
        P = dict(BUY, aL=25, aR=25, look=6, mood="neutral")
        card(d, 570, 1230, "$50", "FIRST", GRYC, pop(t, T(31)), True)
        if t > T(36): card(d, 830, 1230, "$100", "NEXT", RED, pop(t, T(36)) * (1 + .18 * ease((t - T(39)) * 3)))
        if t > T(39): P["mood"] = "sad"; bubble(d, 290, 900, "Double?!", pop(t, T(39)), (250, 1010), size=46)
    elif si == 3:
        P = dict(BUY, aL=25, aR=25, look=6, mood="neutral")
        card(d, 570, 1230, "$300", "FIRST", GRN, pop(t, T(44)), True)
        if t > T(51): card(d, 830, 1230, "$100", "NEXT", BLU, pop(t, T(51)) * (1 - .1 * ease((t - T(52)) * 3)))
        if t > T(52): P["mood"] = "happy"; P["aR"] = 120; bubble(d, 330, 900, "That's fair!", pop(t, T(52)), (250, 1010), size=46)
    elif si == 4:
        P = dict(BUY, aL=25, aR=25, look=10 * math.sin(t * 4), mood="neutral"); X = 540
        card(d, 230, 1230, "$100", "SAME", BLU, 1); card(d, 850, 1230, "$100", "SAME", BLU, 1)
        if t > T(63): tag(d, 230, 1040, "vs $50", RED, sc=pop(t, T(63)), size=44); tag(d, 850, 1040, "vs $300", GRN, sc=pop(t, T(63) + .2), size=44)
    elif si == 5:
        P["aR"] = 90; card(d, 640, 1210, "$300", "TOP", GRN, 1.15, True)
        if t > T(77): tag(d, 900, 1120, "REAL", BLU, sc=pop(t, T(77)), size=38)
        if t > T(83): tag(d, 900, 1270, "WORTH IT", GRN, sc=pop(t, T(83)), size=34)
    elif si == 6:
        P = dict(BUY, aL=25, aR=25, look=6, mood="happy"); X = 200
        for k, (p, n, c, w) in enumerate((("$300", "TOP", GRN, "TEAMS"), ("$100", "MIDDLE", BLU, "GROWING"), ("$50", "BASIC", GRYC, "STARTING"))):
            card(d, 500 + k * 215, 1200, p, n, c, .92, k == 1 and t > T(96))
            if t > T(88) + k * .25: tag(d, 500 + k * 215, 1380, w, c, sc=pop(t, T(88) + k * .25), size=26)
        if t > T(96): P["aR"] = 100; tick(d, 715, 1010, 46, (t - T(96)) / .4, GRN, 18)
    elif si == 7:
        showP = False
        hi = t >= T(107)
        if not hi:
            for k, p in enumerate(("$50", "$100", "$300")):
                h = 60 + k * 130; rr(d, 330 + k * 220, G - h, 550 + k * 220, G, 6, (GRYC, BLU, RED)[k]); txt(d, 440 + k * 220, G - 32, p, 40, (255, 255, 255))
            P = dict(BUY, aL=60, aR=60, look=6, mood="sad", swing=20 * math.sin(t * 9)); draw_char(d, 190, G, P, 1.1)
        else:
            P = dict(BUY, aL=25, aR=100, look=6, mood="happy"); draw_char(d, 190, G, P)
            for k, (p, n, c) in enumerate((("$300", "TOP", GRYC), ("$100", "MIDDLE", GRN), ("$50", "BASIC", GRYC))):
                m = k == 1 and t > T(111)
                card(d, 495 + k * 215, 1230, p, n, c, .88 + (.16 * ease((t - T(111)) * 4) if m else 0), m)
            if t > T(113): tag(d, 710, 1440, "SMART PICK", GRN, sc=pop(t, T(113)), size=34)
    elif si == 8: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0
    if showP: draw_char(d, X, G, P)
    confetti(d, t, T(113) + .1, 710, 1150, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (22, 31, 36, 39, 44, 51, 63, 77, 83, 88, 96, 107, 111)], [T(52), T(113)], hook=True)
if __name__ == "__main__": E.main()
