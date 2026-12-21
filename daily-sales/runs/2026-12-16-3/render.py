import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["Most|s new|s business|s owners|s think", "the|s LOWEST|b PRICE|b will|s win|s them", "MORE|g customers,|h", "so|s they|s keep|s CUTTING|b it", "until|s there|s is|s NO|b PROFIT|b left.|i"],
 ["But|s CHEAP|b prices|h attract", "the|s HARDEST|b customers,|h", "the|s ones|s who|s COMPLAIN|b the|s most,", "pay|s the|s LATEST,|b and|s leave|h", "the|s moment|s someone|s is|s CHEAPER.|b"],
 ["When|s you|s RAISE|g your|s PRICE,|g", "you|s can|s deliver|s BETTER|g SERVICE,|h", "spend|s more|s to|s WIN|g customers,", "and|s still|s KEEP|g MONEY|g", "in|s the|s BANK.|g"],
 ["So|s STOP|b competing|s on|s PRICE|b", "and|s start|s competing|s on|s VALUE.|g"],
 ["You|s do|s NOT|b have", "a|s SALES|h problem,|i", "you|s have|s a|s PRICING|B PROBLEM.|B"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
def ptag(d, x, y, s, col, sc=1):
    if sc <= .02: return
    w, h = 130 * sc, 70 * sc
    poly(d, [(x - w - 50 * sc, y), (x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], col)
    ci(d, x - w - 10 * sc, y, 12 * sc, (255, 255, 255))
    txt(d, x + 10 * sc, y, s, 70 * sc, (255, 255, 255))
def stack(d, x, n):
    for k in range(n): coin(d, x + (k % 2) * 8, G - 30 - k * 26, 40)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = False
    if si == 0:
        prices = [(0, "$100"), (T(16), "$80"), (T(17) + .3, "$50"), (T(19), "$20")]
        k = max(i for i, (tt, s) in enumerate(prices) if t >= tt)
        ptag(d, 760, 1100, prices[k][1], RED if k == 3 else BLU, pop(t, T(6)) if k == 0 else 1)
        P["mood"] = "happy" if k < 2 else "sad"
        if t > T(21): tag(d, 760, 1290, "PROFIT: $0", RED, sc=pop(t, T(21)), size=36)
    elif si == 1:
        showB = True; P["mood"] = "sad"; B["mood"] = "sad"; P["aL"] = P["aR"] = 10
        qs = [(T(34), "This is too slow!"), (T(37), "I'll pay next month..."), (T(41), "Bye!")]
        if t > T(34):
            k = max(i for i, (tt, s) in enumerate(qs) if t >= tt - .1)
            bubble(d, 720, 940, qs[k][1], pop(t, qs[k][0]), (820, 1030), size=34)
        bx, sw = walk(t, T(42), T(46), 820, 1260); B["swing"] = sw
        if t > T(42): B["look"] = 6
        if t > T(46): tag(d, 600, 1200, "CHEAPER", GRYC, sc=pop(t, T(46)), size=40)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 120
        ptag(d, 760, 1000, "$150", GRN, pop(t, T(49)))
        if t > T(55): tag(d, 620, 1160, "BETTER SERVICE", BLU, sc=pop(t, T(55)), size=30)
        if t > T(60): tag(d, 620, 1250, "MORE CUSTOMERS", YEL, sc=pop(t, T(60)), size=30)
        if t > T(65): stack(d, 900, min(8, int((t - T(65)) * 10) + 1))
    elif si == 3:
        P["mood"] = "neutral" if t < T(78) else "happy"
        tag(d, 700, 1000, "CHEAPEST PRICE", RED, sc=pop(t, T(73)), size=32)
        cross(d, 700, 1000, 60, (t - T(73) - .3) / .4, w=12)
        if t > T(78): tag(d, 700, 1130, "BEST VALUE", GRN, sc=pop(t, T(78)), size=40); P["aR"] = 150
    elif si == 4:
        P["mood"] = "neutral" if t < T(89) else "happy"
        tag(d, 700, 1000, "SALES", GRYC, sc=pop(t, T(84)), size=36)
        cross(d, 700, 1000, 45, (t - T(85)) / .4, w=12)
        if t > T(89): tag(d, 700, 1130, "PRICING", RED, sc=pop(t, T(89)), size=48)
    elif si == 5: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB and bx < 1200: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(78) + .15, 700, 1130, 6, 80)
    return False
E.setup(SC, world, [T(i) for i in (6, 16, 19, 21, 34, 37, 41, 46, 49, 55, 60, 65, 73, 78, 84, 89)], [T(21), T(78)])
if __name__ == "__main__": E.main()
