import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["ONE|h SLOW|b MONTH,|b", "one|s CLIENT|h who|s PAYS|b LATE,|b", "and|s suddenly|s you|s are", "PANICKING|B about|s RENT.|b"],
 ["When|s you|s have|s NO|b CASH|b SAVED,|b", "EVERY|h DECISION|h is|s made", "from|s FEAR.|B"],
 ["So|s you|s take|s BAD|b DEALS,|b", "you|s DROP|b your|s PRICE,|b", "and|s you|s say|s YES|h", "to|s CLIENTS|h you|s should|s FIRE.|b"],
 ["BUILD|B a|s CASH|g RESERVE|g", "of|s at|s least|s SIX|g MONTHS|g", "of|s EXPENSES,|h", "and|s PROTECT|h it|s like|s it|s is", "your|s BUSINESS,|h", "because|s IT|B IS.|B"],
 ["CASH|g in|s the|s BANK|g", "lets|s you|s WALK|h AWAY,|h", "NEGOTIATE|h HARD,|h", "and|s WAIT|h for|s the|s RIGHT|g DEAL.|g"],
 ["BROKE|b PEOPLE|b CHASE|b MONEY,|b", "and|s people|s with|s RESERVES|g", "get|s to|s CHOOSE.|B"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
def stack(d, x, n):
    for k in range(n): coin(d, x + (k % 2) * 8, G - 30 - k * 26, 40)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260
    B = dict(BUY, aL=150, aR=150, look=-6, mood="sad"); showB = False
    if si == 0:
        for k, (i, s) in enumerate(((1, "SLOW MONTH"), (6, "LATE PAYMENT"), (12, "RENT DUE!"))):
            if t > T(i): tag(d, 760, 1060 + k * 120, s, GRYC if k == 0 else RED, sc=pop(t, T(i)), size=34)
        if t > T(12): P["mood"] = "sad"; P["aL"] = P["aR"] = 5
    elif si == 1:
        P["mood"] = "sad"
        if t > T(18): tag(d, 760, 1100, "CASH: $0", RED, sc=pop(t, T(18)), size=40)
        if t > T(26): tag(d, 760, 1260, "FEAR", DRK, sc=pop(t, T(26)), size=48)
    elif si == 2:
        P["mood"] = "sad"
        for k, (i, s) in enumerate(((30, "BAD DEAL"), (34, "PRICE CUT"), (41, "BAD CLIENT"))):
            if t > T(i): tag(d, 760, 1040 + k * 125, s, RED, sc=pop(t, T(i)), size=34)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 110
        n = 0 if t < T(47) else min(12, int((t - T(47)) * 4) + 1)
        stack(d, 840, n)
        if t > T(52): tag(d, 590, 1150, "6 MONTHS", GRN, sc=pop(t, T(52)), size=32)
        if t > T(57): tag(d, 590, 1260, "PROTECT IT", BLU, sc=pop(t, T(57)), size=30)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 120
        stack(d, 840, 12)
        for k, (i, s, c) in enumerate(((73, "WALK AWAY", BLU), (75, "NEGOTIATE", BLU), (81, "RIGHT DEAL", GRN))):
            if t > T(i): tag(d, 590, 1060 + k * 115, s, c, sc=pop(t, T(i)), size=30)
    elif si == 5:
        showB = True; P["mood"] = "happy"
        stack(d, 470, 8)
        if t > T(85): tag(d, 820, 960, "CHASING $", RED, sc=pop(t, T(85)), size=32)
        if t > T(93): tag(d, 260, 960, "CHOOSE", GRN, sc=pop(t, T(93)), size=40); P["aR"] = 150
    elif si == 6: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB:
        bx, sw = walk(t, t0, t0 + 4, 900, 760)
        B["swing"] = sw; draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(93) + .15, 300, 1000, 9, 80)
    return False
E.setup(SC, world, [T(i) for i in (1, 6, 12, 18, 26, 30, 34, 41, 52, 57, 73, 75, 81, 85, 93)], [T(12), T(93)])
if __name__ == "__main__": E.main()
