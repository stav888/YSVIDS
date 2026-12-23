import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["NEVER|b end|s a|s sales|s call", "without|s a|s NEXT|g STEP|g", "on|s the|s CALENDAR.|h"],
 ["Most|s deals|h do|s NOT|b die|s", "from|s a|s NO,|b", "they|s die|s from|s SILENCE.|b"],
 ["You|s have|s a|s GREAT|g meeting,|h", "you|s say|s I|s will|s send|s you|s some|s INFO,|h", "and|s then|s NOBODY|b calls|s anybody", "for|s THREE|b WEEKS.|b"],
 ["So|s before|s you|s HANG|h UP,|h", "BOOK|g the|s NEXT|g MOVE", "while|s they|s are|s still|s with|s you.|i"],
 ["Ask|s them,|s", "are|s you|s free|s THURSDAY|g at|s TEN", "or|s FRIDAY|g at|s TWO?|h"],
 ["Put|s it|s in|s BOTH|h calendars,|h", "SEND|g the|s INVITE|g right|s away,", "and|s CONFIRM|g it|s the|s day|s before.|i"],
 ["A|s deal|h with|s NO|b NEXT|b STEP", "is|s just|s a|s", "NICE|i CONVERSATION.|b"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
BUY = {"col": ORANGE, "hair": (95,60,30)}
def cal(d, x, y, sc, big, col=GRN):
    if sc <= 0.02: return
    w, h = 120*sc, 120*sc
    rr(d, x-w, y-h, x+w, y+h, 18*sc, (255,255,255), (205,208,214), 3)
    rr(d, x-w, y-h, x+w, y-h+56*sc, 18*sc, RED)
    d.rectangle(S2(x-w, y-h+36*sc, x+w, y-h+56*sc), fill=RED)
    for k in (-1, 1): rr(d, x+k*60*sc-8*sc, y-h-18*sc, x+k*60*sc+8*sc, y-h+20*sc, 6*sc, DRK)
    txt(d, x, y+28*sc, big, min(40, 330/max(1,len(big)))*sc, col)
def world(d, t, si, t0):
    P = {"aL":25,"aR":25,"look":6,"mood":"happy"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="happy")
    if si == 0:
        if t > T(7): tag(d, 545, 930, "NEXT STEP", GRN, sc=pop(t, T(7)), size=38)
        cal(d, 545, 1180, pop(t, T(11)), "BOOKED")
    elif si == 1:
        P["mood"] = B["mood"] = "neutral"
        if t > T(19): tag(d, 545, 980, "NO", GRYC, sc=pop(t, T(19)), size=48); cross(d, 545, 980, 70, (t - T(20))/.4, w=14)
        if t > T(23): tag(d, 545, 1160, "SILENCE", DRK, sc=pop(t, T(23)), size=44); P["mood"] = B["mood"] = "sad"
    elif si == 2:
        if T(28) < t < T(39): tag(d, 545, 1200, "GREAT MEETING", GRN, sc=pop(t, T(28)), size=32)
        if T(30) < t < T(38): bubble(d, 330, 900, "I'll send you some info!", pop(t, T(30)), (280, 1020), size=32)
        bx, sw = walk(t, T(37), T(40), 820, 990); B["swing"] = sw; B["look"] = 6
        if t > T(39): P["mood"] = "neutral"; B["mood"] = "neutral"; clock(d, 545, 1150, 100, (t - T(39))*700, pop(t, T(39)))
        if t > T(43): tag(d, 545, 1010, "3 WEEKS LATER", RED, sc=pop(t, T(43)), size=32); P["mood"] = "sad"
    elif si == 3:
        bx, sw = walk(t, t0, t0 + .6, 990, 820); B["swing"] = sw
        if t > T(50): cal(d, 545, 1150, pop(t, T(50)), "NEXT MOVE")
    elif si == 4:
        if t < T(70): bubble(d, 360, 900, "Thursday at 10\nor Friday at 2?", pop(t, T(62)), (280, 1020), size=34)
        if t > T(70): bubble(d, 790, 900, "Friday works!", pop(t, T(70)), (820, 1010), size=36); B["aR"] = 150
        cal(d, 545, 1200, pop(t, T(65)), "THU / FRI", BLU)
    elif si == 5:
        for k, (w, lab, col) in enumerate(((76, "BOTH CALENDARS", BLU), (79, "INVITE SENT", GRN), (83, "CONFIRM DAY BEFORE", YEL))):
            tag(d, 545, 930 + k*95, lab, col, sc=pop(t, T(w)), size=28)
        cal(d, 545, 1290, pop(t, T(84)), "FRI 2:00")
    elif si == 6:
        if t < T(96):
            if t > T(91): tag(d, 545, 980, "NO NEXT STEP", RED, sc=pop(t, T(91)), size=34)
        else:
            bubble(d, 545, 960, "Nice talk!", pop(t, T(96)), (720, 1060), size=40); P["mood"] = B["mood"] = "neutral"
            if t > T(98): tag(d, 545, 1150, "$0", RED, sc=pop(t, T(98)), size=56)
    elif si == 7: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8); P["look"] = 0
    if si < 7: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(70)+.15, 545, 1000, 4, 80)
    return False
E.setup(SC, world, [T(i) for i in (7, 11, 19, 23, 28, 30, 39, 43, 50, 62, 65, 70, 76, 79, 83, 84, 91, 96, 98)], [T(11), T(70)])
if __name__ == "__main__": E.main()
