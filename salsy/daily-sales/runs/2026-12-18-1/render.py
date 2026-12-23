import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["You|s explained|s EVERY|h FEATURE,|h", "you|s showed|s the|s PRICE,|h", "and|s the|s buyer|s still|s said", "they|s were|s FINE|b WITHOUT|b IT.|b"],
 ["That|s is|s because|s you|s sold", "the|s SOLUTION|h BEFORE|b they", "felt|s the|s PROBLEM.|b", "NOBODY|B buys|s a|s FIX|h", "for|s a|s problem|s they", "do|s NOT|b FEEL.|b"],
 ["So|s SLOW|h DOWN|h and|s ask", "about|s the|s PAIN|b FIRST.|b", "\"What|s is|s this|s COSTING|g you", "EVERY|g MONTH,|g", "and|s what|s happens|s if", "NOTHING|b CHANGES?\"|b"],
 ["Let|s THEM|h say|s the|s COST", "OUT|g LOUD,|g because|s when", "they|s hear|s their|s OWN|h WORDS,|h", "the|s problem|s becomes|s REAL.|B"],
 ["Then|s your|s OFFER|h is", "NOT|b a|s PITCH|b anymore,|s", "it|s is|s the|s RELIEF|g", "they|s were|s looking|s for.|s"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = True
    if si == 0:
        P["mood"] = "happy"; P["aR"] = 110
        if t < T(13): bubble(d, 400, 920, "Feature, feature,\nfeature...", pop(t, T(0) + .2), (290, 1030), size=34)
        if t > T(2): tag(d, 560, 1180, "FEATURES", GRYC, sc=pop(t, T(2)), size=30)
        if t > T(7): tag(d, 560, 1290, "PRICE", GRYC, sc=pop(t, T(7)), size=30)
        if t > T(13): B["aL"] = B["aR"] = 10; bubble(d, 790, 920, "I'm fine,\nthanks.", pop(t, T(13)), (830, 1030), size=38); P["aR"] = 25; P["mood"] = "neutral"
        if t > T(15): P["mood"] = "sad"; P["aL"] = P["aR"] = 5
    elif si == 1:
        showB = False; X = 260
        P["mood"] = "neutral"
        if t > T(24): tag(d, 770, 1220, "SOLUTION", BLU, sc=pop(t, T(24)), size=34)
        if t > T(29): tag(d, 770, 1340, "PROBLEM", RED, sc=pop(t, T(29)), size=34); P["mood"] = "sad"
        if t > T(30): tag(d, 770, 1450, "NO PAIN = NO SALE", DRK, sc=pop(t, T(30)), size=26)
    elif si == 2:
        P["aR"] = 70; P["mood"] = "happy"
        if T(48) < t < T(50): tag(d, 545, 1250, "PAIN FIRST", RED, sc=pop(t, T(48)), size=34)
        if T(50) <= t < T(57): bubble(d, 570, 1190, "What is this\ncosting you?", pop(t, T(50)), (390, 1110), size=32)
        if t >= T(57): bubble(d, 570, 1190, "And if nothing\nchanges?", pop(t, T(57)), (390, 1110), size=32)
        if t > T(61): B["mood"] = "sad"; B["aL"] = B["aR"] = 5
    elif si == 3:
        P["mood"] = "happy"; P["look"] = 8; B["mood"] = "sad"; B["aR"] = 70
        bubble(d, 720, 980, "It costs us\n$5K a month...", pop(t, T(63) + .2), (830, 1080), size=34)
        if t > T(80): tag(d, 545, 1300, "REAL", RED, sc=pop(t, T(80)), size=44)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 120
        if t < T(92):
            tag(d, 545, 1000, "PITCH", GRYC, sc=pop(t, T(85)), size=38) if t > T(85) else None
            cross(d, 545, 1000, 55, (t - T(87)) / .4, w=12)
        else:
            P["aR"] = 140; B["mood"] = "happy"; B["aR"] = 150
            tag(d, 545, 1000, "RELIEF", GRN, sc=pop(t, T(92)), size=40)
            bubble(d, 790, 920, "Finally,\na fix!", pop(t, T(92)), (830, 1030), size=38)
            coin(d, 545, 1330, 50, pop(t, T(92) + .2))
    elif si == 5: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB and bx < 1200: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(92) + .15, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (2, 7, 13, 15, 24, 29, 30, 48, 50, 57, 61, 63, 80, 85, 87, 92)], [T(13), T(92)])
if __name__ == "__main__": E.main()
