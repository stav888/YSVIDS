import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["You|s got|s the|s RAISE,|g", "you|s closed|s a|s BIG|g MONTH,|g", "and|s SUDDENLY|h you|s need", "a|s NEW|b CAR,|b a|s BIGGER|b APARTMENT,|b", "and|s NICER|b DINNERS|b", "every|s single|s week.|s"],
 ["That|s is|s LIFESTYLE|B CREEP,|B", "and|s it|s is|s the|s REASON", "so|s many|s people|s who|s EARN|g MORE", "still|s end|s up|s BROKE,|b", "because|s every|s time|s your|s INCOME|g", "goes|s UP,|g", "your|s SPENDING|b quietly|s FOLLOWS|b it.|s"],
 ["So|s here|s is|s the|s RULE,|h", "when|s you|s EARN|g MORE,|g", "keep|s LIVING|h like|s you|s did|s BEFORE,|h", "and|s SEND|g the|s DIFFERENCE|g", "straight|s into|s INVESTMENTS|g", "and|s your|s BUSINESS.|g"],
 ["Let|s your|s LIFESTYLE|h grow", "from|s what|s your|s MONEY|g EARNS,|g", "NOT|b from|s what|s YOU|B EARN.|B"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
def stack(d, x, n):
    for k in range(n): coin(d, x + (k % 2) * 8, G - 30 - k * 26, 40)
def bars(d, inc, spend, lab=True):
    base = 1440
    rr(d, 660, base - inc, 760, base, 10, GRN); rr(d, 820, base - spend, 920, base, 10, RED)
    if lab:
        txt(d, 710, base + 30, "INCOME", 26, GRN); txt(d, 870, base + 30, "SPENDING", 26, RED)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260
    if si == 0:
        P["mood"] = "happy"; P["aR"] = 120
        n = 0 if t < T(3) else min(9, int((t - T(3)) * 6) + 1)
        lost = sum(1 for i in (15, 18, 21) if t > T(i)) * 3
        stack(d, 820, max(0, n - lost))
        for k, (i, s) in enumerate(((15, "NEW CAR"), (18, "BIG APARTMENT"), (21, "DINNERS"))):
            if t > T(i): tag(d, 640, 1000 + k * 110, s, RED, sc=pop(t, T(i)), size=30)
        if t > T(21): P["mood"] = "neutral"; P["aR"] = 25
    elif si == 1:
        P["mood"] = "sad" if t > T(40) else "neutral"
        u = clamp((t - T(48)) / 2.0); v = clamp((t - T(51)) / 2.0)
        bars(d, 120 + 220 * u, 110 + 230 * v)
        if T(27) < t < T(40): tag(d, 700, 1150, "LIFESTYLE CREEP", RED, sc=pop(t, T(27)), size=30)
        if T(43) < t: tag(d, 520, 1120, "BROKE", RED, sc=pop(t, T(43)), size=40)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 110
        u = clamp((t - T(62)) / 2.5)
        bars(d, 340 + 60 * u, 340)
        if t > T(60): tag(d, 790, 985, "THE RULE", YEL, sc=pop(t, T(60)), size=36)
        if t > T(66): tag(d, 870, 1300, "SAME", GRYC, sc=pop(t, T(66)), size=28)
        if t > T(76): tag(d, 710, 1300, "INVEST", BLU, sc=pop(t, T(76)), size=30)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 140
        n = min(10, int(max(0, t - T(84)) * 5) + 1)
        stack(d, 820, n)
        if t > T(88): tag(d, 640, 1000, "MONEY EARNS", GRN, sc=pop(t, T(88)), size=34)
        if t > T(93): tag(d, 640, 1110, "NOT YOUR SALARY", RED, sc=pop(t, T(93)), size=28)
    elif si == 4: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    draw_char(d, X, G, P)
    confetti(d, t, T(88) + .15, 760, 1100, 7, 80)
    return False
E.setup(SC, world, [T(i) for i in (3, 15, 18, 21, 27, 43, 60, 66, 76, 88, 93)], [T(43), T(88)])
if __name__ == "__main__": E.main()
