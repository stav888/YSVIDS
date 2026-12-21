import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
def tick(d, x, y, r, u, col=(38, 140, 80), w=12):
    if u <= 0: return
    a = ease(u * 2); b = ease(u * 2 - 1)
    ln(d, [(x - r, y), (x - r + r * .7 * a, y + r * .7 * a)], col, w)
    if b > 0: ln(d, [(x - r * .3, y + r * .7), (x - r * .3 + r * 1.3 * b, y + r * .7 - r * 1.5 * b)], col, w)
def heart(d, x, y, r, col=(214, 52, 70), sc=1.0):
    r *= sc
    if r < 3: return
    ci(d, x - r * .5, y - r * .35, r * .56, col); ci(d, x + r * .5, y - r * .35, r * .56, col)
    poly(d, [(x - r * 1.03, y - .1 * r), (x + r * 1.03, y - .1 * r), (x, y + r * 1.05)], col)
ST = []
def _starts():
    n = 0
    for L in SC:
        ST.append(n); n += sum(len(x.split()) for x in L)
def A(si, k):
    if not ST: _starts()
    return T(ST[si] + k)
SC = [
 ["Never|h answer|h", "the|s FIRST|b", "CONCERN.|b"],
 ["If|s you|s want|s to|s know", "HOW|g TO|g ANSWER|g", "CUSTOMER|g", "CONCERNS,|g"],
 ["start|s by|s ASKING|h", "what|s is|s", "BEHIND|g it,|s"],
 ["because|s the|s", "FIRST|h THING|h", "a|s BUYER|g says|s", "is|s RARELY|b", "the|s REAL|g", "THING.|g"],
 ["When|s they|s say|s", "it|s is|s", "TOO|b", "EXPENSIVE,|b"],
 ["ASK,|g", "COMPARED|h TO|h WHAT,|h", "or|s what|s would|s", "make|s it|s", "WORTH|g IT.|g"],
 ["Then|s LISTEN,|g", "because|s the|s", "REAL|h CONCERN|h", "comes|s", "SECOND,|b"],
 ["like|s TRUST,|g", "or|s TIMING,|g", "or|s FEAR|g of|s", "choosing|s WRONG.|b"],
 ["ANSWER|g that|s one,|s", "and|s the|s FIRST|h", "one|s usually|s", "DISAPPEARS.|b"],
 ["ARGUE|b with|s the|s", "first,|s and|s you|s", "WIN|g a|s DEBATE|g", "and|s LOSE|b", "the|s SALE.|b"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def berg(d, cx=560, tipH=1.0, hi=False, body=1.0):
    rr(d, cx - 250, 1250, cx + 250, 1480, 20, (214, 232, 248))
    if body > 0:
        poly(d, [(cx - 170, 1250), (cx + 190, 1250), (cx + 120, 1250 + 180 * body), (cx - 90, 1250 + 200 * body)], (140, 196, 244) if hi else (190, 218, 240))
    if tipH > .03:
        pts = [(cx - 90, 1250), (cx - 20, 1250 - 150 * tipH), (cx + 30, 1250 - 100 * tipH), (cx + 100, 1250)]
        poly(d, pts, (250, 252, 255)); ln(d, pts + [pts[0]], (170, 190, 215), 5)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 170; bx = 910; showB = True; showBerg = si < 9
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    tipH = 1.0; hi = False
    if si == 0:
        P["mood"] = "neutral"; B["mood"] = "sad"; B["lean"] = 6 * math.sin(t * 8)
        bubble(d, 770, 880, "Too expensive!", 1, (900, 970), size=44)
        if t > A(0, 3): tag(d, 560, 1060, "FIRST", RED, sc=pop(t, A(0, 3)), size=36)
    elif si == 1:
        P["mood"] = "happy"
        if t > A(1, 8): tag(d, 560, 1000, "CUSTOMER CONCERNS", BLU, sc=pop(t, A(1, 8)), size=36)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 90
        bubble(d, 340, 880, "What is\nbehind it?", pop(t, A(2, 2)), (190, 980), size=40)
        if t > A(2, 5): hi = True; tag(d, 560, 1340, "?", RED, sc=pop(t, A(2, 5)), size=72)
    elif si == 3:
        if t > A(3, 2): tag(d, 560, 1010, "FIRST THING", GRYC, sc=pop(t, A(3, 2)), size=34)
        if t > A(3, 9): hi = True; tag(d, 560, 1350, "REAL THING", GRN, sc=pop(t, A(3, 9)), size=38)
    elif si == 4:
        B["mood"] = "sad"; bubble(d, 770, 880, "Too expensive!", pop(t, A(4, 0)), (900, 970), size=44)
    elif si == 5:
        P["mood"] = "happy"; P["aR"] = 90
        if t < A(5, 6): bubble(d, 340, 880, "Compared\nto what?", pop(t, A(5, 1)), (190, 980), size=40)
        else: bubble(d, 360, 880, "What would make\nit worth it?", pop(t, A(5, 6)), (190, 980), size=38)
    elif si == 6:
        P["mood"] = "happy"; P["look"] = 10 + 4 * math.sin(t * 3)
        if t > A(6, 4): hi = True; tag(d, 560, 1350, "REAL CONCERN", GRN, sc=pop(t, A(6, 4)) * (1 + .05 * math.sin(t * 6)), size=38)
        if t > A(6, 7): tag(d, 560, 1010, "SECOND", BLU, sc=pop(t, A(6, 7)), size=34)
    elif si == 7:
        hi = True
        for i, (w_, s, c, x, y) in enumerate(((1, "TRUST", GRN, 450, 1310), (3, "TIMING", BLU, 640, 1350), (5, "FEAR", RED, 500, 1425))):
            if t > A(7, w_): tag(d, x, y, s, c, sc=pop(t, A(7, w_)), size=36)
    elif si == 8:
        hi = True; P["mood"] = "happy"; P["aR"] = 100
        tick(d, 330, 960, 50, (t - A(8, 2)) / .5, GRN, 16)
        tipH = 1 - ease((t - A(8, 8)) / .9)
        if t > A(8, 8): B["mood"] = "happy"
        tag(d, 560, 1350, "REAL CONCERN", GRN, sc=1, size=34)
    elif si == 9:
        P["mood"] = "sad"; B["mood"] = "sad"
        if t < A(9, 6):
            bubble(d, 340, 880, "It's not\nexpensive!", pop(t, A(9, 0)), (190, 980), size=40)
            bubble(d, 760, 880, "Yes\nit is!", pop(t, A(9, 3)), (900, 970), size=40)
        else:
            tag(d, 545, 1000, "DEBATE: WON", GRN, sc=pop(t, A(9, 6)), size=44)
            if t > A(9, 10): tag(d, 545, 1180, "SALE: LOST", RED, sc=pop(t, A(9, 10)), size=48); cross(d, 545, 1330, 70, (t - A(9, 10)) / .5, w=18)
    elif si == 10: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showBerg: berg(d, 560, tipH, hi)
    if si == 0 and t > A(0, 3): pass
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(8, 8) + .1, 560, 1100, 5, 90)
    return False
E.setup(SC, world, [A(0, 3), A(1, 8), A(2, 2), A(2, 5), A(3, 2), A(3, 9), A(5, 1), A(5, 6), A(6, 4), A(6, 7), A(7, 1), A(7, 3), A(7, 5), A(8, 8), A(9, 6), A(9, 10)], [A(3, 9), A(8, 8)], hook=True)
if __name__ == "__main__": E.main()
