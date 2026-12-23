import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["The|s buyer|s LOVES|g the|s OFFER,|g", "NODS|g at|s EVERYTHING,|g", "and|s then|s says,|s", "\"Let's|s talk|s NEXT|b QUARTER.\"|b"],
 ["Next|s quarter|s NEVER|b COMES,|b", "because|s you|s never|s gave|s them", "a|s REASON|h to|s ACT|h TODAY.|B"],
 ["Without|s URGENCY,|B", "even|s a|s HAPPY|g BUYER|g", "will|s WAIT,|h and|s WAITING|h", "is|s how|s DEALS|b DIE.|b"],
 ["So|s find|s the|s REAL|h COST|h", "of|s WAITING,|h like|s the", "MONEY|b they|s LOSE|b EVERY|b WEEK,|b", "a|s PRICE|h that|s is|s GOING|b UP,|b", "or|s a|s SPOT|h that|s will|s be|s GONE.|b"],
 ["Keep|s it|s HONEST,|g", "NEVER|b FAKE|b IT,|b", "and|s put|s it|s RIGHT", "in|s FRONT|h of|s THEM.|h"],
 ["When|s WAITING|b COSTS|b", "MORE|b than|s BUYING,|g", "the|s DECISION|h", "MAKES|B ITSELF.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = True
    if si == 0:
        P["mood"] = "happy"; P["aR"] = 120
        if t < T(11): bubble(d, 400, 930, "Sound good?", pop(t, T(0) + .2), (290, 1030), size=38)
        if t > T(2): B["mood"] = "happy"; B["jump"] = abs(math.sin((t - T(5)) * 6)) * 14 if T(5) < t < T(8) else 0
        if t > T(11): B["mood"] = "neutral"; bubble(d, 790, 930, "Let's talk\nnext quarter.", pop(t, T(11)), (830, 1030), size=34); P["mood"] = "neutral"; P["aR"] = 25
    elif si == 1:
        showB = False; X = 260; P["mood"] = "neutral"
        clock(d, 760, 1150, 120, (t - t0) * 400, pop(t, t0 + .1))
        if t > T(17): tag(d, 760, 1340, "NEVER COMES", RED, sc=pop(t, T(17)), size=34); P["mood"] = "sad"
        if t > T(26): tag(d, 560, 880, "NO REASON TO ACT", BLU, sc=pop(t, T(26)), size=30)
    elif si == 2:
        B["mood"] = "happy"
        if t > T(35): bubble(d, 790, 930, "Maybe later...", pop(t, T(35)), (830, 1030), size=34); B["mood"] = "neutral"
        if t > T(38): tag(d, 545, 1180, "WAITING", GRYC, sc=pop(t, T(38)), size=34)
        if t > T(41): tag(d, 545, 1300, "DEAL DIES", RED, sc=pop(t, T(41)), size=36); P["mood"] = "sad"; P["aL"] = P["aR"] = 5
    elif si == 3:
        showB = False; X = 260; P["mood"] = "happy"; P["aR"] = 110
        for k, (i, s, c) in enumerate(((52, "-$2,000 / WEEK", RED), (58, "PRICE GOING UP", YEL), (65, "LAST SPOT", BLU))):
            if t > T(i): tag(d, 740, 1060 + k * 125, s, c, sc=pop(t, T(i)), size=32)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 70
        if t > T(72): tag(d, 600, 1040, "HONEST", GRN, sc=pop(t, T(72)), size=36)
        if t > T(73): tag(d, 600, 1170, "FAKE", RED, sc=pop(t, T(73)), size=36); cross(d, 600, 1170, 50, (t - T(75)) / .4, w=12)
    elif si == 5:
        P["mood"] = "happy"
        if T(85) < t < T(92):
            tag(d, 545, 1100, "WAIT = COSTS MORE", RED, sc=pop(t, T(85)), size=28)
            if t > T(89): tag(d, 545, 1220, "BUY = SAVES", GRN, sc=pop(t, T(89)), size=30)
        if t >= T(92):
            P["aR"] = 140; B["mood"] = "happy"; B["aR"] = 150
            bubble(d, 790, 930, "Let's start\ntoday!", pop(t, T(92)), (830, 1030), size=38)
            coin(d, 545, 1300, 50, pop(t, T(92) + .2))
    elif si == 6: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB and bx < 1200: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(92) + .15, 545, 1100, 6, 90)
    return False
E.setup(SC, world, [T(i) for i in (11, 17, 26, 35, 38, 41, 52, 58, 65, 72, 73, 85, 89, 92)], [T(11), T(92)])
if __name__ == "__main__": E.main()
