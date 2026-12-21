import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["Waiting|s for|s the|s PERFECT|h TIME", "is|s the|s most|s EXPENSIVE|b", "habit|h you|s have.|i"],
 ["You|s tell|s yourself|s you|s will", "start|s the|s business|h NEXT|b YEAR,|b"],
 ["invest|h when|s the|s market|s calms|s down,", "and|s ask|s for|s the|s RAISE", "when|s things|s get|s BETTER.|i"],
 ["But|s every|s YEAR|b you|s wait", "is|s a|s year|s of|s GROWTH|g", "you|s NEVER|b get|s back.|i"],
 ["MONEY|g grows|s with|s TIME,|h", "and|s so|s do|s SKILLS,|g", "CLIENTS|g and|s REPUTATION.|g"],
 ["Nobody|h who|s made|s it", "started|s at|s the|s PERFECT|b MOMENT.|b"],
 ["They|s started|s BEFORE|g they", "were|s READY,|h", "and|s FIXED|g it|s on|s the|s way.|i"],
 ["So|s pick|s ONE|g MOVE", "TODAY|B and|s make|s it,|h", "because|s LATER|b usually", "means|s NEVER.|b"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
def bars(d, t, t0, n=4, up=True):
    for k in range(n):
        u = ease((t - t0 - k*.25)/.5)
        h = (120 + k*90) * (u if up else 1)
        rr(d, 600 + k*100, G - h, 680 + k*100, G, 8, GRN)
def world(d, t, si, t0):
    P = {"aL":25,"aR":25,"look":6, "mood": "neutral"}; X = 260
    if si == 0:
        clock(d, 760, 1150, 110, (t - t0)*200, pop(t, T(1)))
        if t > T(8): tag(d, 760, 960, "EXPENSIVE", RED, sc=pop(t, T(8)), size=40)
        P["mood"] = "neutral"
    elif si == 1:
        P["aL"] = 60; P["aR"] = 60
        flag(d, 880, G, 420, "NEXT YEAR", BLU, sc=pop(t, T(20)), t=t, size=40)
        bubble(d, 330, 890, "Later...", pop(t, T(13)), (280, 1020), size=42, thought=True)
    elif si == 2:
        P["aL"] = 60; P["aR"] = 60
        if t < T(28): bubble(d, 360, 880, "When the market calms...", pop(t, T(22)), (280, 1020), size=34, thought=True)
        else: bubble(d, 360, 880, "When things get better...", pop(t, T(28)), (280, 1020), size=34, thought=True)
        clock(d, 800, 1200, 95, (t - t0)*400, 1)
    elif si == 3:
        clock(d, 780, 1180, 110, (t - t0)*900, 1)
        if t > T(48): tag(d, 780, 980, "LOST YEAR", RED, sc=pop(t, T(48)), size=42)
        P["mood"] = "sad"
    elif si == 4:
        bars(d, t, T(51))
        coin(d, 930, 1490 - 390 - 70, 50, pop(t, T(54)))
        for k, (w, lab, col) in enumerate(((58, "SKILLS", BLU), (59, "CLIENTS", GRN), (61, "REPUTATION", DRK))):
            tag(d, 470, 860 + k*95, lab, col, sc=pop(t, T(w)), size=34)
        P["mood"] = "happy"; P["aR"] = 70; X = 200
    elif si == 5:
        tag(d, 760, 960, "PERFECT MOMENT", BLU, sc=pop(t, T(68)), size=36)
        cross(d, 760, 960, 90, (t - T(70))/.45, w=16)
        P["mood"] = "neutral"
    elif si == 6:
        X, sw = walk(t, T(71), T(76), 260, 560); P["swing"] = sw; P["mood"] = "happy"
        if t > T(78): tag(d, 860, 1000, "FIX IT ON THE WAY", GRN, sc=pop(t, T(78)), size=30)
        if t < T(76): tag(d, 820, 1000, "NOT READY", GRYC, sc=pop(t, T(73)), size=34)
    elif si == 7:
        P["mood"] = "happy"; P["aR"] = 150
        if t > T(87): tag(d, 700, 960, "TODAY", GRN, sc=pop(t, T(87)), size=56)
        if t > T(92): tag(d, 700, 1110, "LATER = NEVER", RED, sc=pop(t, T(92)), size=40)
    elif si == 8: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8); P["look"] = 0; P["mood"] = "happy"
    draw_char(d, X, G, P)
    confetti(d, t, T(87)+.15, 700, 1000, 3, 90)
    return False
E.setup(SC, world, [T(i) for i in (1, 8, 13, 20, 22, 28, 48, 51, 54, 58, 59, 61, 68, 70, 73, 78, 87, 92)], [T(54), T(87)])
if __name__ == "__main__": E.main()


