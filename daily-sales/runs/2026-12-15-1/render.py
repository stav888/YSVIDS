import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["Buyers|h do|s NOT|b buy|s", "your|s product|s first,|i", "they|s buy|s your|s CERTAINTY.|g"],
 ["If|s you|s sound|s UNSURE,|b", "they|s FEEL|h it|s in|s TWO|b SECONDS,|b", "and|s they|s start|s looking|s for|s", "a|s REASON|b to|s say|s NO.|b"],
 ["You|s say|s MAYBE,|b", "I|s THINK,|b it|s COULD|b work,|s", "and|s the|s deal|h is|s already", "SLIPPING|b AWAY.|b"],
 ["So|s KNOW|g your|s product|s COLD,|h", "BELIEVE|g in|s it|s completely,|i", "and|s speak|s like|s you|s already", "KNOW|g it|s will|s HELP|g them.|h"],
 ["Look|s them|s in|s the|s EYE,|h", "SLOW|g DOWN,|g and|s recommend|s", "it|s with|s CONFIDENCE,|g", "because|s people|s FOLLOW|h the|s", "one|s who|s is|s SURE.|g"],
 ["Your|s DOUBT|b is|s CONTAGIOUS,|b", "but|s so|s is|s your|s", "CERTAINTY.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
BUY = {"col": ORANGE, "hair": (95,60,30)}
def world(d, t, si, t0):
    P = {"aL":25,"aR":25,"look":6,"mood":"neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    if si == 0:
        if t > T(4): tag(d, 820, 960, "PRODUCT", GRYC, sc=pop(t, T(4)), size=38)
        if t > T(10): tag(d, 300, 960, "CERTAINTY", GRN, sc=pop(t, T(10)), size=38); P["mood"] = "happy"; P["aR"] = 140
    elif si == 1:
        P["mood"] = "sad"; P["aL"] = P["aR"] = 10
        bubble(d, 330, 900, "Umm... I guess?", pop(t, T(13)), (280, 1020), size=36)
        if t > T(19) and t < T(30): bubble(d, 830, 900, "Hmm...", pop(t, T(19)), (830, 1010), size=40, thought=True)
        if t > T(30): tag(d, 820, 940, "NO", RED, sc=pop(t, T(30)), size=56); B["mood"] = "sad"
    elif si == 2:
        P["mood"] = "sad"; P["aL"] = 50; P["aR"] = 50
        qs = [(T(33), "Maybe..."), (T(35), "I think..."), (T(37), "It could work...")]
        k = max([i for i, (tt, s) in enumerate(qs) if t >= tt - .1] or [0])
        bubble(d, 330, 900, qs[k][1], pop(t, qs[k][0]), (280, 1020), size=40)
        bx, sw = walk(t, T(42), T(45), 820, 975); B["swing"] = sw; B["look"] = 6
        if t > T(44): tag(d, 700, 1140, "DEAL SLIPPING", RED, sc=pop(t, T(44)), size=34)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 150 if t > T(63) else 25
        for k, (w, lab, col) in enumerate(((50, "KNOW IT COLD", BLU), (51, "BELIEVE IT", GRN), (63, "IT WILL HELP", YEL))):
            tag(d, 545, 950 + k*95, lab, col, sc=pop(t, T(w)), size=32)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 25
        if t > T(69): tag(d, 545, 950, "EYE CONTACT", BLU, sc=pop(t, T(69)), size=32)
        if t > T(71): tag(d, 545, 1045, "SLOW DOWN", DRK, sc=pop(t, T(71)), size=32)
        if t > T(76): tag(d, 545, 1140, "CONFIDENCE", GRN, sc=pop(t, T(76)), size=32)
        if t > T(84): B["mood"] = "happy"; B["aR"] = 150; bubble(d, 830, 900, "I'm in!", pop(t, T(84)), (830, 1010), size=42)
        if t > T(84): coin(d, 950, 1300, 50, pop(t, T(84) + .2))
    elif si == 5:
        if t < T(90):
            P["mood"] = "sad"; B["mood"] = "sad"
            tag(d, 545, 1000, "DOUBT = NO", RED, sc=pop(t, T(86)), size=40)
            cross(d, 545, 1000, 110, (t - T(89))/.4, w=16)
        else:
            P["mood"] = "happy"; B["mood"] = "happy"; P["aR"] = 150; B["aR"] = 150
            tag(d, 545, 1000, "CERTAINTY = YES", GRN, sc=pop(t, T(93)), size=40)
    elif si == 6: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8); P["look"] = 0; P["mood"] = "happy"
    if si < 6: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(93)+.15, 545, 1000, 2, 90)
    return False
E.setup(SC, world, [T(i) for i in (4, 10, 13, 19, 30, 33, 35, 37, 44, 50, 51, 63, 69, 71, 76, 84, 86, 89, 93)], [T(84), T(93)])
if __name__ == "__main__": E.main()
