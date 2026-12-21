import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["You|s are|s CHASING|b", "STRANGERS|b", "all|h day,|h"],
 ["while|s the|s EASIEST|g SALE|g", "you|s will|s ever|s make|s is", "sitting|s in|s YOUR|h PHONE.|h"],
 ["It|s is|s the|s CUSTOMER|h", "who|s ALREADY|g", "BOUGHT|g from|s you.|s"],
 ["They|s KNOW|h your|s name,|s", "they|s TRUST|g your|s work,|s", "and|s they|s have|s already", "PAID|g you|s once,|s so|s why", "did|s you|s STOP|b CALLING?|b"],
 ["Most|s sellers|s CLOSE|h", "the|s DEAL,|h say|s thank|s you,|s", "and|s DISAPPEAR.|b"],
 ["Instead,|s CALL|g every", "OLD|h CUSTOMER|h this|s month,|s", "ask|s HOW|h it|s is|s going,|s", "and|s then|s ask|s what", "they|s NEED|g NEXT.|g"],
 ["A|s STRANGER|b needs|s a|s reason", "to|s TRUST|b you,|s but|s a", "HAPPY|g CUSTOMER|g only", "needs|s a|s reason|s to", "BUY|B AGAIN.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    si = max(0, si - 1)
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="happy"); showB = True
    if si == 0:
        if t < T(15):
            B["col"] = GREY; B["mood"] = "neutral"; P["aR"] = 80
            bx = 800 + 40 * math.sin(t * 2); B["swing"] = 18 * math.sin(t * 9)
            bubble(d, 780, 940, "Who are you?", pop(t, -1), (830, 1030), size=36)
        else:
            showB = False; P["mood"] = "happy"; P["aR"] = 80
            u = pop(t, T(15)); phone(d, 780, G, max(.02, .9 * u))
            for k, s in enumerate(("DAN", "MIA", "ALEX")): tag(d, 780, 1100 + k * 105, s, GRN, sc=pop(t, T(16) + k * .15), size=36)
    elif si == 1:
        P["mood"] = "happy"; P["aR"] = 110
        bubble(d, 780, 930, "I bought\nfrom you!", pop(t, T(22)), (830, 1030), size=38)
        if t > T(25): coin(d, 545, 1280, 55, pop(t, T(25)))
    elif si == 2:
        for k, (i, s, c) in enumerate(((29, "KNOWS YOU", BLU), (33, "TRUSTS YOU", GRN), (40, "PAID YOU", GRN))):
            if t > T(i) and t < T(47): tag(d, 545, 1060 + k * 110, s, c, sc=pop(t, T(i)), size=30)
        if t > T(47):
            B["mood"] = "sad"; P["mood"] = "sad"; P["aL"] = P["aR"] = 5
            bubble(d, 770, 960, "Hello?", pop(t, T(47)), (830, 1040), size=44)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 130
        if t > T(53): tag(d, 545, 1060, "SOLD", GRN, sc=pop(t, T(53)), size=44)
        X, P["swing"] = walk(t, T(57), T(58) + .6, 260, -220)
        if t > T(57): B["mood"] = "sad"
    elif si == 4:
        P["phone"] = True; P["aR"] = 150; P["mood"] = "happy"
        if t < T(74): bubble(d, 430, 930, "How is it going?", pop(t, T(67)), (320, 1030), size=36)
        else: bubble(d, 430, 930, "What do you\nneed next?", pop(t, T(74)), (320, 1030), size=36)
        if t > T(76): tag(d, 560, 1290, "NEXT SALE", GRN, sc=pop(t, T(76)), size=32)
    elif si == 5:
        if t < T(88):
            B["col"] = GREY; B["mood"] = "neutral"
            if t > T(79): tag(d, 545, 1200, "NO TRUST YET", RED, sc=pop(t, T(79)), size=28)
        else:
            P["mood"] = "happy"
            tag(d, 545, 1150, "TRUST: DONE", GRN, sc=pop(t, T(88)), size=28)
            if t > T(95): bubble(d, 780, 940, "Same again!", pop(t, T(95)), (830, 1030), size=40); B["aR"] = 150; coin(d, 545, 1320, 55, pop(t, T(95) + .2))
    elif si == 6: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    if X > -200: draw_char(d, X, G, P)
    confetti(d, t, T(95) + .15, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (3, 15, 22, 25, 29, 33, 40, 47, 53, 67, 74, 76, 79, 88, 95)], [T(15), T(95)], hook=True)
if __name__ == "__main__": E.main()
