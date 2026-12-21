import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["You|s sent|s the|s PROPOSAL|h by|s EMAIL,|b", "then|s a|s follow|s up|s TEXT,|b", "and|s now|s you|s are|s WAITING|h", "for|s an|s answer|s that|s NEVER|b COMES.|b"],
 ["EMAIL|b is|s where|s DEALS|h", "go|s to|s HIDE.|B"],
 ["A|s buyer|s can|s IGNORE|b a|s message", "in|s ONE|b SECOND,|b", "but|s it|s is|s much|s HARDER|h to|s ignore", "a|s REAL|g VOICE|g that|s asks|s you", "a|s DIRECT|h question.|i"],
 ["So|s PICK|g UP|g THE|g PHONE,|g", "or|s even|s better,|i get|s FACE|h to|s FACE,|h", "because|s people|s buy|s from|s people", "they|s can|s HEAR|g and|s SEE.|g"],
 ["Use|s email|s ONLY|b to|s CONFIRM|h", "what|s you|s already|s agreed", "on|s the|s CALL.|g"],
 ["STOP|b typing|h and|s hoping,|i", "and|s START|g calling|h and|s CLOSING.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
def env(d, x, y, sc=1, col=(255, 255, 255)):
    if sc <= .02: return
    w, h = 70 * sc, 46 * sc
    rr(d, x - w, y - h, x + w, y + h, 8 * sc, col, (170, 175, 185), 4 * sc)
    ln(d, [(x - w + 6 * sc, y - h + 6 * sc), (x, y + 6 * sc), (x + w - 6 * sc, y - h + 6 * sc)], (170, 175, 185), 4 * sc)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = False
    if si == 0:
        P["mood"] = "happy" if t < T(13) else "sad"
        u = clamp((t - T(5)) / .9)
        if 0 < u < 1: env(d, lerp(380, 800, u), 1150 - math.sin(u * math.pi) * 220)
        if t > T(5): tag(d, 800, 1250, "EMAIL", BLU, sc=pop(t, T(5) + .8), size=32)
        if t > T(10): tag(d, 800, 1350, "TEXT", DRK, sc=pop(t, T(10)), size=32)
        if t > T(15): clock(d, 800, 1050, 90, (t - T(15)) * 900, pop(t, T(15)))
    elif si == 1:
        P["mood"] = "sad"
        rr(d, 640, 1150, 960, G, 18, DRK)
        txt(d, 800, 1110, "INBOX", 40, DRK)
        for k in range(6): env(d, 800 + (k % 2) * 20 - 10, 1240 + k * 38 - 40, .8 * pop(t, t0 + k * .12))
        if t > T(28): tag(d, 800, 1020, "DEALS HIDE HERE", RED, sc=pop(t, T(28)), size=30)
    elif si == 2:
        showB = True; B["look"] = 6
        if t < T(42):
            env(d, 820, 960, pop(t, T(32)))
            if t > T(36): cross(d, 820, 960, 60, (t - T(36)) / .4, w=12); tag(d, 545, 1150, "IGNORED", RED, sc=pop(t, T(36)), size=34)
            P["mood"] = "sad"
        else:
            P["phone"] = True; P["aR"] = 165; P["mood"] = "happy"
            bubble(d, 330, 930, "Hi, quick question!", pop(t, T(46)), (300, 1020), size=34)
            if t > T(46): B["look"] = -6; B["mood"] = "happy"
    elif si == 3:
        showB = True; B["mood"] = "happy"
        P["mood"] = "happy"
        if t < T(62): P["phone"] = True; P["aR"] = 165
        if t > T(55): tag(d, 400, 960, "CALL", GRN, sc=pop(t, T(55)), size=40)
        X, sw = walk(t, T(62), T(65), 260, 560); P["swing"] = sw
        if t > T(65): tag(d, 760, 960, "FACE TO FACE", BLU, sc=pop(t, T(65)), size=32)
        if t > T(73): B["aR"] = 140
    elif si == 4:
        P["mood"] = "happy"
        tag(d, 700, 1000, "1. CALL", GRN, sc=pop(t, T(76)), size=40)
        if t > T(80): env(d, 560, 1170, pop(t, T(80))); tag(d, 760, 1170, "2. CONFIRM", BLU, sc=pop(t, T(80)), size=32)
    elif si == 5:
        if t < T(92):
            P["mood"] = "sad"; tag(d, 700, 1050, "TYPING & HOPING", GRYC, sc=pop(t, T(88)), size=32)
            cross(d, 700, 1050, 60, (t - T(90)) / .4, w=12)
        else:
            P["mood"] = "happy"; P["aR"] = 150; P["phone"] = True
            tag(d, 700, 1050, "CALLING & CLOSING", GRN, sc=pop(t, T(93)), size=32)
    elif si == 6: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(96) + .15, 700, 1050, 4, 90)
    return False
E.setup(SC, world, [T(i) for i in (5, 10, 15, 28, 32, 36, 46, 55, 65, 76, 80, 88, 93)], [T(28), T(96)])
if __name__ == "__main__": E.main()
