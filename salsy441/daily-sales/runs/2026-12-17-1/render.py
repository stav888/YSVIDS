import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["You|s made|s the|s CALL,|h", "you|s gave|s it|s EVERYTHING,|g", "and|s they|s said|s NO,|B", "so|s now|s it|s feels|s like", "the|s WHOLE|h DAY|h is|s RUINED.|b"],
 ["But|s a|s NO|b is|s NOT|b", "about|s YOU,|h", "it|s is|s about|s the|s OFFER,|g", "the|s TIMING,|g or|s something", "they|s still|s do|s not|s UNDERSTAND.|h"],
 ["So|s STOP|b taking|s it|s PERSONALLY,|b", "because|s a|s NO|h is|s just|s INFORMATION,|g", "and|s start|s getting|s CURIOUS.|g"],
 ["Ask|s them,|s", "\"What|s would|s have|s to|s CHANGE|h", "for|s this|s to|s be|s a|s YES?\"|g"],
 ["Their|s ANSWER|h tells|s you", "EXACTLY|g what|s to|s FIX,|g", "and|s then|s you|s go|s back", "and|s ASK|B AGAIN.|B"],
 ["The|s BEST|g CLOSERS|h", "hear|s NO|b all|s day|s long,", "and|s they|s NEVER|b let|s it", "SLOW|h them|s DOWN.|h"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = True
    if si == 0:
        P["mood"] = "happy"; P["aR"] = 110
        if t < T(11): bubble(d, 330, 930, "Got a minute?", pop(t, T(0) + .2), (280, 1020), size=36)
        if t > T(11): B["aL"] = B["aR"] = 10; bubble(d, 830, 930, "No.", pop(t, T(11)), (830, 1020), size=48); P["aR"] = 25; P["mood"] = "neutral"
        if t > T(18): P["mood"] = "sad"; P["aL"] = P["aR"] = 5; tag(d, 560, 1020, "DAY RUINED", RED, sc=pop(t, T(18)), size=32)
    elif si == 1:
        showB = False; P["mood"] = "neutral"; X = 300
        if t > T(26): tag(d, 300, 960, "NOT ABOUT YOU", BLU, sc=pop(t, T(26)), size=32); P["mood"] = "happy"
        for k, (i, s) in enumerate(((33, "OFFER"), (35, "TIMING"), (42, "UNCLEAR"))):
            if t > T(i): tag(d, 770, 1050 + k * 120, s, GRYC, sc=pop(t, T(i)), size=36)
    elif si == 2:
        showB = False; X = 300; P["mood"] = "neutral"
        tag(d, 760, 1060, "PERSONAL", RED, sc=pop(t, T(44)), size=40)
        cross(d, 760, 1060, 60, (t - T(47)) / .4, w=12)
        if t > T(53): tag(d, 760, 1210, "INFORMATION", GRN, sc=pop(t, T(53)), size=36); P["mood"] = "happy"; P["aR"] = 120
        if t > T(57): bubble(d, 330, 930, "Hmm...", pop(t, T(57)), (290, 1020), size=40, thought=True)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 70
        if t > T(60): bubble(d, 420, 900, "What would make\nthis a yes?", pop(t, T(60)), (290, 1030), size=34)
    elif si == 4:
        P["mood"] = "neutral"
        if t < T(85): bubble(d, 760, 900, "If it started\nnext month...", pop(t, T(71)), (830, 1030), size=34)
        if T(78) < t < T(85): tag(d, 560, 1180, "FIX IT", BLU, sc=pop(t, T(78)), size=40); P["mood"] = "happy"
        if t > T(85):
            P["mood"] = "happy"; P["aR"] = 140; B["mood"] = "happy"; B["aR"] = 150
            bubble(d, 830, 930, "Yes!", pop(t, T(85)), (830, 1020), size=48); coin(d, 545, 1250, 50, pop(t, T(85) + .2))
    elif si == 5:
        showB = False; X = 300; P["mood"] = "happy"; P["aR"] = 120
        pos = [(720, 1000), (880, 1130), (680, 1240), (860, 1340), (740, 1110)]
        for k, (x, y) in enumerate(pos):
            if t > T(91) + k * .25 and t < T(97) + k * .1: tag(d, x, y, "NO", RED, sc=pop(t, T(91) + k * .25), size=40)
        if t > T(97): tag(d, 760, 1150, "KEEP GOING", GRN, sc=pop(t, T(97)), size=40); P["aL"] = 150
    elif si == 6: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB and bx < 1200: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(85) + .15, 545, 1100, 3, 90)
    return False
E.setup(SC, world, [T(i) for i in (11, 18, 26, 33, 35, 42, 44, 53, 60, 71, 78, 85, 91, 97)], [T(11), T(85)])
if __name__ == "__main__": E.main()
