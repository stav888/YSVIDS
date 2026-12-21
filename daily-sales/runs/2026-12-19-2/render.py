import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["You|s are|s PRACTICING|b", "on|s your|s CUSTOMERS,|b", "and|s it|s is|s costing|s you", "a|s FORTUNE.|B"],
 ["A|s BOXER|h does|s not", "learn|s to|s PUNCH|h", "on|s FIGHT|b NIGHT,|b"],
 ["and|s you|s should|s not|s learn", "to|s handle|s OBJECTIONS|h", "in|s front|s of|s a", "REAL|b BUYER.|b"],
 ["So|s BEFORE|g your", "FIRST|g CALL,|g", "take|s TEN|h MINUTES,|h", "grab|s a|s PARTNER,|h and|s run", "the|s HARDEST|b OBJECTIONS|b you|s know.|s"],
 ["Say|s your|s answers", "OUT|h LOUD,|h", "AGAIN|b and|s AGAIN,|b", "until|s they|s sound", "CALM|g and|s NATURAL.|g"],
 ["When|s the|s buyer", "PUSHES|b BACK,|b", "you|s will|s NOT|g FREEZE,|g", "because|s you|s have|s heard|s it", "a|s HUNDRED|h TIMES|h already.|s"],
 ["AMATEURS|b practice", "ON|b the|s customer,|s", "and|s PROS|g practice", "BEFORE|g the|s customer.|s"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
PAR = {"col": ((120, 80, 180), (94, 60, 146)), "hair": (30, 30, 34)}
def glove(d, x, y, s=1): ci(d, x, y, 46 * s, RED, (130, 30, 28), 5); rr(d, x - 26 * s, y + 34 * s, x + 26 * s, y + 66 * s, 8, (250, 250, 250), (200, 200, 205), 3)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = True
    if si == 0:
        P["mood"] = "sad" if t > T(5) else "neutral"; P["aR"] = 80
        bubble(d, 330, 940, "Uh... um... well...", pop(t, T(2)), (290, 1030), size=34)
        if t > T(9): P["aR"] = 25; tag(d, 560, 1180, "-$10,000", RED, sc=pop(t, T(9)), size=40)
        if t > T(9): bubble(d, 830, 940, "Bye.", pop(t, T(9)), (840, 1030), size=40)
    elif si == 1:
        X = 330; showB = False; P["mood"] = "neutral"; P["aL"] = 100; P["aR"] = 95
        ln(d, [(790, 900), (790, 985)], GRYC, 8); rr(d, 705, 985, 875, 1390, 60, RED)
        txt(d, 790, 1190, "BAG", 46, (255, 255, 255))
        if t > T(21): tag(d, 560, 830, "FIGHT NIGHT", DRK, sc=pop(t, T(21)), size=36)
    elif si == 2:
        P["mood"] = "sad"; P["aL"] = P["aR"] = 5
        bubble(d, 760, 940, "Too expensive.", pop(t, T(30)), (830, 1030), size=38)
        if t > T(35): tag(d, 545, 1200, "REAL MONEY", RED, sc=pop(t, T(35)), size=32)
    elif si == 3:
        P["mood"] = "happy"
        if t < T(47): clock(d, 780, 1200, 130, (t - t0) * 300, pop(t, T(43))) ; showB = False
        else:
            B = dict(PAR, aL=25, aR=110, look=-6, mood="happy")
            bubble(d, 760, 985, "Convince me!", pop(t, T(49)), (830, 1060), size=36)
            tag(d, 545, 1290, "PARTNER", BLU, sc=pop(t, T(47)), size=32)
    elif si == 4:
        B = dict(PAR, aL=25, aR=25, look=-6, mood="happy"); P["mood"] = "happy"; P["aR"] = 110
        n = 1 + (t > T(60)) + (t > T(62))
        bubble(d, 380, 960, "I hear you, and...", pop(t, T(58)), (300, 1040), size=34)
        if t > T(60): tag(d, 560, 1180, "REP %d" % (n * 10 if t < T(66) else 100), BLU, sc=pop(t, T(60)), size=38)
        if t > T(66): tag(d, 560, 1300, "CALM", GRN, sc=pop(t, T(66)), size=38)
    elif si == 5:
        if t < T(76): bubble(d, 770, 940, "Too expensive.", pop(t, T(72)), (830, 1030), size=38)
        else:
            P["mood"] = "happy"; P["aR"] = 120
            bubble(d, 400, 940, "Heard that before!", pop(t, T(76)), (300, 1030), size=36)
        if t > T(84): tag(d, 560, 1250, "100 REPS", GRN, sc=pop(t, T(84)), size=38)
    elif si == 6:
        B = dict(col=GREY, hair=(95, 60, 30), aL=5, aR=5, look=0, mood="sad")
        tag(d, 820, 935, "AMATEUR", RED, sc=pop(t, T(87)), size=38)
        if t > T(93): tag(d, 260, 935, "PRO", GRN, sc=pop(t, T(93)), size=46); P["mood"] = "happy"; P["aR"] = 150; coin(d, 540, 1300, 55, pop(t, T(95)))
    elif si == 7: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    if si == 1:
        X = 330 + 110 * abs(math.sin((t - t0) * 5)); draw_char(d, X, G, P); ci(d, X + 196, 1174, 44, RED, (130, 30, 28), 5); ci(d, X - 194, 1162, 44, RED, (130, 30, 28), 5)
    else: draw_char(d, X, G, P)
    confetti(d, t, T(95) + .1, 300, 1000, 6, 80)
    return False
E.setup(SC, world, [T(i) for i in (2, 9, 21, 30, 35, 43, 47, 60, 66, 72, 76, 84, 87, 93)], [T(9), T(95)])
if __name__ == "__main__": E.main()
