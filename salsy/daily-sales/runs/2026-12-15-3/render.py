import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["Most|s people|h PAY|b EVERYONE|b first,|i", "the|s LANDLORD,|h the|s CAR,|h", "the|s PHONE|h and|s the|s SHOPPING,|h"],
 ["and|s then|s they|s SAVE|g", "whatever|s is|s LEFT,|h", "which|s is|s usually|s NOTHING.|b"],
 ["FLIP|B it,|h", "and|s PAY|g YOURSELF|g FIRST.|g"],
 ["The|s day|s the|s MONEY|g comes|s in,", "move|s a|s FIXED|h PART|h into|s an|s account", "you|s NEVER|b TOUCH,|b", "before|s you|s spend|s a|s single|s DOLLAR.|i"],
 ["Start|s with|s TEN|g PERCENT|g", "if|s that|s is|s all|s you|s can|s do,", "and|s RAISE|g it|s every|s time", "your|s INCOME|h GROWS.|g"],
 ["Then|s put|s that|s MONEY|g to|s WORK,|h", "so|s it|s GROWS|g while|s you|s SLEEP.|i"],
 ["You|s are|s NOT|b broke|h because", "you|s earn|s too|s LITTLE,|i", "you|s are|s broke|h because|s you", "pay|s yourself|s LAST.|B"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
CASH = (70, 150, 90)
def pile(d, x, h):
    n = int(h / 22)
    for k in range(n):
        rr(d, x - 75 + (k % 2) * 6, G - 22 * (k + 1), x + 75 + (k % 2) * 6, G - 22 * k - 3, 5, CASH, (40, 110, 60), 2)
def vault(d, x, sc):
    if sc <= .02: return
    w = 130 * sc; h = 300 * sc
    rr(d, x - w, G - h, x + w, G, 20 * sc, DRK)
    ci(d, x, G - h / 2, 60 * sc, (90, 96, 110), (200, 200, 210), 6 * sc)
    txt(d, x, G - h - 30 * sc, "SAVINGS", 34 * sc, DRK)
def bars(d, t, t0, n=4, base=600):
    for k in range(n):
        u = ease((t - t0 - k * .25) / .5)
        rr(d, base + k * 95, G - (110 + k * 85) * u, base + 70 + k * 95, G, 8, GRN)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260
    if si == 0:
        bills = [(6, "RENT", RED), (8, "CAR", BLU), (10, "PHONE", DRK), (13, "SHOPPING", YEL)]
        c = sum(1 for w, *_ in bills if t > T(w))
        pile(d, 560, 330 - 75 * c)
        for k, (w, lab, col) in enumerate(bills):
            tag(d, 850, 960 + k * 90, lab, col, sc=pop(t, T(w)), size=32)
        P["mood"] = "neutral" if c < 3 else "sad"
    elif si == 1:
        P["mood"] = "sad"; P["aL"] = P["aR"] = 10
        pile(d, 560, 30)
        if t > T(17): tag(d, 560, 1100, "SAVE?", GRN, sc=pop(t, T(17)), size=40)
        if t > T(24): tag(d, 820, 1100, "$0", RED, sc=pop(t, T(24)), size=56)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 150
        pile(d, 560, 330 * ease((t - T(25)) / .5))
        if t > T(30): tag(d, 820, 1000, "YOU FIRST", GRN, sc=pop(t, T(30)), size=44)
    elif si == 3:
        P["mood"] = "happy"
        vault(d, 800, pop(t, T(34)))
        u = clamp((t - T(37)) / (T(43) - T(37)))
        if 0 < u < 1: coin(d, lerp(380, 800, u), G - 380 - math.sin(u * math.pi) * 300, 46)
        if t > T(46): tag(d, 800, 1060, "NEVER TOUCH", RED, sc=pop(t, T(46)), size=32)
        if t > T(52): tag(d, 470, 1000, "BEFORE SPENDING", BLU, sc=pop(t, T(52)), size=30)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 70
        if t > T(55): tag(d, 560, 1000, "10%", GRN, sc=pop(t, T(55)), size=64)
        if t > T(65): bars(d, t, T(65)); tag(d, 760, 1080, "RAISE IT", BLU, sc=pop(t, T(65)), size=32)
    elif si == 5:
        bars(d, t, t0 - 5); P["mood"] = "happy"
        for k in range(3): coin(d, 640 + k * 95, G - 200 - k * 85 - 60 - 10 * math.sin(t * 4 + k), 36, pop(t, T(76) + k * .15))
        if t > T(82): tag(d, 450, 960, "WHILE YOU SLEEP", BLU, sc=pop(t, T(82)), size=32)
    elif si == 6:
        P["mood"] = "sad"
        if t > T(87): tag(d, 700, 1000, "BROKE", GRYC, sc=pop(t, T(87)), size=44)
        if t > T(91): tag(d, 700, 1100, "EARN TOO LITTLE?", BLU, sc=pop(t, T(91)), size=30); cross(d, 700, 1100, 45, (t - T(93)) / .4, w=12)
        if t > T(100): tag(d, 700, 1230, "YOU GO LAST", RED, sc=pop(t, T(100)), size=40)
    elif si == 7: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    draw_char(d, X, G, P)
    confetti(d, t, T(30) + .15, 820, 1000, 5, 80)
    return False
E.setup(SC, world, [T(i) for i in (6, 8, 10, 13, 17, 24, 30, 34, 46, 52, 55, 65, 76, 82, 87, 91, 100)], [T(30), T(76)])
if __name__ == "__main__": E.main()
