import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["Most|s salespeople|h", "talk|s their|s way|s right", "OUT|b of|s the|s DEAL.|b"],
 ["They|s pitch,|h they|s explain,|h", "they|s list|s every|s feature,|h", "and|s the|s buyer|s just|s TUNES|b OUT.|b"],
 ["Here|s is|s the|s truth:|i", "whoever|s ASKS|g the|s QUESTIONS", "CONTROLS|g the|s sale.|h"],
 ["So|s STOP|b pitching,|h", "and|- start|s ASKING.|g"],
 ["What|s made|s you|s look|s at|s this|s today?|h", "What|s happens|s if|s you|s do|s not|s fix|s it?|h", "And|s what|s would|s it|s mean|s for|s you|s if|s you|s did?|h"],
 ["A|s PITCH|b makes|s people", "DEFEND|b their|s money,|h", "but|s a|s good|s QUESTION|g", "makes|s them|s SELL|g themselves.|h"],
 ["Then|s be|s QUIET|g", "and|s LISTEN,|g", "because|s the|s buyer|s will|s tell|s you", "EXACTLY|h how|s to|s sell|s them.|i"],
 ["TALK|b less.|h", "ASK|g more.|h", "and|- CLOSE|B more.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
BUY = {"col": ORANGE, "hair": (95,60,30)}
def world(d, t, si, t0):
    P = {"aL":25,"aR":25,"look":6}; X = 260; bx = 820
    confetti(d, t, T(102)+.15, 545, 1000, 1, 90)
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    if si == 0:
        P["aR"] = 70 + 40*math.sin(t*9)
        bubble(d, 330, 890, "Blah blah blah...", pop(t, T(2)), (280, 1020), size=38)
        draw_char(d, bx, G, dict(B, mood="sad" if t > T(9) else "neutral"))
        if t > T(9): tag(d, 820, 960, "DEAL LOST", RED, sc=pop(t, T(9)), size=40)
    elif si == 1:
        P["aR"] = 80 + 50*math.sin(t*10); P["aL"] = 60 + 30*math.sin(t*8)
        feats = [(T(11), "Feature #1"), (T(13), "Feature #2"), (T(15), "Feature #47")]
        cur = [s for tt, s in feats if t > tt]
        if cur and t < T(20): bubble(d, 330, 890, cur[-1], pop(t, max(tt for tt, s in feats if t > tt)), (280, 1020), size=40)
        draw_char(d, bx, G, dict(B, mood="sad" if t > T(20) else "neutral", look=0))
        if t > T(20): bubble(d, 830, 880, "Zzz...", pop(t, T(20)), (830, 1010), size=46, thought=True)
    elif si == 2:
        draw_char(d, bx, G, dict(B, mood="neutral"))
        if t > T(29): bubble(d, 330, 900, "  ?  ", pop(t, T(29)), (280, 1020), size=64)
        if t > T(32): tag(d, 540, 800, "QUESTIONS = CONTROL", GRN, sc=pop(t, T(32)), size=38); P["mood"] = "happy"
    elif si == 3:
        draw_char(d, bx, G, dict(B, mood="neutral"))
        tag(d, 300, 900, "PITCH", RED, sc=pop(t, T(35)), size=46)
        cross(d, 300, 900, 80, (t - T(36))/.45, w=18)
        if t > T(40): tag(d, 560, 1300, "ASK", GRN, sc=pop(t, T(40)), size=52); P["mood"] = "happy"
    elif si == 4:
        qs = [(T(41), "Why today?"), (T(48), "Cost of waiting?"), (T(56), "What would it mean?")]
        k = max(i for i, (tt, s) in enumerate(qs) if t >= tt - .1)
        bubble(d, 340, 880, qs[k][1], pop(t, qs[k][0]), (280, 1020), size=38)
        draw_char(d, bx, G, dict(B, mood="neutral" if k < 2 else "happy"))
        if t > T(49): bubble(d, 830, 1000, "Hmm...", pop(t, T(49)), (830, 1050), size=38, thought=True)
    elif si == 5:
        if t < T(73):
            draw_char(d, bx, G, dict(B, aL=100, aR=100, mood="sad"))
            if t > T(70): tag(d, 820, 960, "DEFEND", RED, sc=pop(t, T(70)), size=40)
        else:
            draw_char(d, bx, G, dict(B, aL=25, aR=150, mood="happy"))
            if t > T(78): bubble(d, 800, 880, "I need this!", pop(t, T(78)), (820, 1010), size=40)
            P["mood"] = "happy"
    elif si == 6:
        P["mood"] = "happy"
        draw_char(d, bx, G, dict(B, mood="happy", aR=70 + 30*math.sin(t*7)))
        if t > T(83): tag(d, 300, 900, "LISTEN", GRN, sc=pop(t, T(83)), size=44)
        if t > T(86): bubble(d, 800, 880, "Here is what I need...", pop(t, T(86)), (820, 1010), size=34)
    elif si == 7:
        draw_char(d, bx, G, dict(B, mood="happy", aR=70 if t > T(102) else 25))
        for k, (w, lab, col) in enumerate(((97, "TALK LESS", DRK), (99, "ASK MORE", BLU), (102, "CLOSE MORE", GRN))):
            tag(d, 545, 860 + k*95, lab, col, sc=pop(t, T(w)), size=36)
        P["mood"] = "happy"; P["aR"] = 70 if t > T(102) else 25
        if t > T(102): coin(d, 820, 1290, 60, pop(t, T(102)+.2))
    elif si == 8: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8); P["look"] = 0
    draw_char(d, X, G, P)
    return False
E.setup(SC, world, [T(i) for i in (2, 9, 11, 13, 15, 20, 29, 32, 35, 40, 41, 48, 56, 70, 78, 83, 86, 97, 99, 102)], [T(32), T(102)])
if __name__ == "__main__": E.main()


