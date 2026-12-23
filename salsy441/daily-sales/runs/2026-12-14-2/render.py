import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["The|s fastest|h way|s to|s LOSE|b money", "in|s sales|s is|s to|s decide", "who|s CAN'T|b AFFORD|b you.|h"],
 ["The|s guy|s in|s OLD|h BOOTS,|h", "the|s young|s COUPLE,|h", "the|s lady|s who|s says|s she|s is|s just|s LOOKING,|h"],
 ["you|s WRITE|b THEM|b OFF", "before|s they|s even|s talk.|i"],
 ["But|s you|s do|s NOT|b know", "their|s BANK|h ACCOUNT,|h", "and|s you|s do|s not|s know", "their|s REASONS.|h"],
 ["Some|s of|s the|s BIGGEST|g BUYERS", "look|s like|s they|s have|s NOTHING.|h"],
 ["and|- People|s buy|s from|s the|s one", "who|s RESPECTS|g them,|h", "and|s they|s REMEMBER", "the|s one|s who|s did|s NOT.|b"],
 ["So|s treat|s EVERY|g PERSON", "like|s your|s BEST|g customer,|h", "give|s everyone|s the|s SAME|h ENERGY", "and|s the|s FULL|h presentation,|i"],
 ["and|s let|s THEM|g decide", "what|s they|s can|s afford,|h", "NOT|b YOU.|b"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
OLD = {"col": GREY, "hair": (110,110,110)}
def cust(d, si, t, **kw):
    draw_char(d, 820, G, dict(OLD, look=-6, **kw))
def world(d, t, si, t0):
    P = {"aL":25,"aR":25,"look":6}; X = 260
    if si == 0:
        coin(d, 820, 1150, 70, pop(t, T(5)))
        cross(d, 820, 1150, 95, (t - T(12))/.45, w=18)
        P["mood"] = "neutral" if t < T(12) else "sad"
    elif si == 1:
        if t < T(20): cust(d, si, t, mood="neutral")
        elif t < T(23):
            draw_char(d, 740, G, {"col": BLUE, "look": -6, "mood": "happy"}, scale=1.2)
            draw_char(d, 900, G, {"col": ORANGE, "hair": (150,90,40), "look": -6, "mood": "happy"}, scale=1.2)
        else:
            draw_char(d, 820, G, {"col": ORANGE, "hair": (150,90,40), "look": -6, "mood": "neutral"})
            if t > T(28): bubble(d, 800, 900, "Just looking.", pop(t, T(28)), (820, 1010), size=40)
        P["mood"] = "neutral"
    elif si == 2:
        cust(d, si, t, mood="sad")
        P["look"] = -8; P["mood"] = "neutral"
        tag(d, 820, 960, "WRITTEN OFF", RED, sc=pop(t, T(32)), size=38)
    elif si == 3:
        cust(d, si, t, mood="neutral")
        if t > T(45): bubble(d, 830, 880, "$ ? ? ?", pop(t, T(45)), (830, 1010), size=48, thought=True)
        if t > T(53): tag(d, 300, 900, "YOU DON'T KNOW", DRK, sc=pop(t, T(53)), size=36)
    elif si == 4:
        cust(d, si, t, mood="happy", aL=25, aR=60)
        for k in range(4):
            coin(d, 640 + k*0, 1420 - k*70, 55, pop(t, T(57) + k*.25))
        if t > T(63): tag(d, 820, 960, "BIG BUYER", GRN, sc=pop(t, T(63)), size=40)
        P["mood"] = "happy" if t > T(63) else "neutral"
    elif si == 5:
        cust(d, si, t, mood="happy")
        P["mood"] = "happy"; P["aR"] = 70
        if t > T(71): tag(d, 540, 900, "RESPECT", GRN, sc=pop(t, T(71)), size=44)
        if t > T(75): tag(d, 540, 1010, "REMEMBERED", BLU, sc=pop(t, T(75)), size=38)
    elif si == 6:
        cust(d, si, t, mood="happy", aL=70)
        P["mood"] = "happy"; P["aR"] = 70
        if t > T(92): tag(d, 540, 900, "SAME ENERGY", BLU, sc=pop(t, T(92)), size=40)
        if t > T(96): tag(d, 540, 1010, "FULL SHOW", GRN, sc=pop(t, T(96)), size=40)
    elif si == 7:
        cust(d, si, t, mood="happy", aL=150 if t > T(101) else 25)
        if t > T(101): coin(d, 870, 990, 55, pop(t, T(101)))
        if t > T(98): tag(d, 300, 900, "THEY DECIDE", GRN, sc=pop(t, T(98)), size=38)
        P["mood"] = "happy"
    elif si == 8: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8); P["look"] = 0
    draw_char(d, X, G, P)
    confetti(d, t, T(101)+.15, 820, 1000, 2, 90)
    return False
E.setup(SC, world, [T(i) for i in (5, 12, 15, 20, 23, 28, 32, 45, 53, 57, 63, 71, 75, 92, 96, 98, 101)], [T(63), T(101)])
if __name__ == "__main__": E.main()

