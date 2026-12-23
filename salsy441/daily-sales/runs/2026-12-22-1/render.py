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

def box(d, x, y, w, h, label, col=BLU, sc=1.0, size=22):
    if sc <= .02: return
    w *= sc; h *= sc
    rr(d, x - w / 2 + 5, y - h / 2 + 6, x + w / 2 + 5, y + h / 2 + 6, 12, (205, 205, 208))
    rr(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 12, (255, 255, 255), col, 6)
    if label: txt(d, x, y, label, size * sc, col)
def shield(d, x, y, r, col=GRN, sc=1.0):
    if sc <= .02: return
    r *= sc
    poly(d, [(x - r, y - r), (x + r, y - r), (x + r, y + r * .2), (x, y + r * 1.25), (x - r, y + r * .2)], col)
def magnifier(d, x, y, r, sc=1.0):
    if sc <= .02: return
    r *= sc; ci(d, x, y, r, (235, 245, 255), (60, 60, 70), 9); ln(d, [(x + r * .7, y + r * .7), (x + r * 1.7, y + r * 1.7)], (60, 60, 70), 14)
def dollar(d, x, y, r, sc=1.0):
    coin(d, x, y, r, sc)
SC = [
 ["Tell|h your|s BUYER|b", "what's|b WRONG|b", "with|s IT.|b"],
 ["If|s you|s want|s SALES|g", "PSYCHOLOGY|g that|s", "BOOSTS|h TRUST,|h"],
 ["ADMIT|g one|s SMALL|h", "FLAW|b before|s", "they|s FIND|h it,|s"],
 ["because|s a|s SELLER|h", "who|s ADMITS|g a|s", "WEAKNESS|g is|s", "BELIEVED|g on|s", "everything|s ELSE.|g"],
 ["Say|s something|s like,|s", "this|s is|s NOT|b", "the|s CHEAPEST,|b", "and|s it|s takes|s a|s", "WEEK|h to|s set|s up,|s", "but|s here|s is|s WHY|g", "people|s STAY.|g"],
 ["Now|s your|s", "STRENGTHS|g", "sound|s HONEST|g", "instead|s of|s SOLD.|b"],
 ["HIDE|b every|s FLAW,|b"],
 ["and|s the|s BUYER|h", "starts|s HUNTING|b", "for|s them,|s"],
 ["and|s that|s is|s when|s", "TRUST|b DIES.|b"],
 ["Be|s HONEST|g about|s", "the|s SMALL|h THING,|h"],
 ["and|s they|s BELIEVE|g", "you|s about|s the|s", "BIG|B THING.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 200; bx = 880; showB = True
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    beat = 1 + .1 * abs(math.sin(t * 5))
    if si == 0:
        B["mood"] = "sad"; B["lean"] = 5 * math.sin(t * 7)
        box(d, 545, 1200, 230, 170, "PRODUCT", BLU)
        magnifier(d, 640, 1150, 45 + 4 * math.sin(t * 6))
        tag(d, 545, 1060, "FLAW", RED, sc=pop(t, -1), size=38)
        bubble(d, 760, 900, "Hmm...", 1, (880, 990), size=44)
    elif si == 1:
        P["mood"] = "happy"; shield(d, 545, 1150, 85, BLU, sc=beat)
        if t > A(1, 5): tag(d, 545, 1330, "TRUST", GRN, sc=pop(t, A(1, 5)), size=40)
    elif si == 2:
        box(d, 545, 1230, 230, 170, "PRODUCT", BLU)
        bubble(d, 420, 900, "It is not\nperfect.", pop(t, A(2, 0)), (230, 1000), size=36)
        if t > A(2, 3): tag(d, 545, 1090, "1 SMALL FLAW", RED, sc=pop(t, A(2, 3)), size=32)
    elif si == 3:
        B["mood"] = "happy"; P["mood"] = "happy"
        shield(d, 545, 1130, 70, GRN, sc=beat * pop(t, A(3, 4)))
        if t > A(3, 4): tag(d, 545, 1290, "BELIEVED", GRN, sc=pop(t, A(3, 4)), size=34)
        for k in range(3):
            if t > A(3, 8) + k * .15: tick(d, 400 + k * 145, 1400, 30, clamp((t - A(3, 8) - k * .15) / .4), GRN, 14)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 100
        if t < A(4, 8): bubble(d, 420, 900, "Not the\ncheapest.", pop(t, A(4, 3)), (240, 1000), size=40)
        elif t < A(4, 12): bubble(d, 420, 900, "Takes a week\nto set up.", pop(t, A(4, 8)), (240, 1000), size=36)
        if t > A(4, 12): tag(d, 545, 1190, "WHY THEY STAY", GRN, sc=pop(t, A(4, 12)), size=34)
        if t > A(4, 4): tag(d, 545, 1330, "NOT CHEAPEST", RED, sc=pop(t, A(4, 4)), size=26)
        B["mood"] = "happy"
    elif si == 5:
        P["mood"] = "happy"; B["mood"] = "happy"
        for k in range(3):
            if t > A(5, 1) + k * .2: tag(d, 545, 1060 + k * 120, ("STRONG", "HONEST", "TRUSTED")[k], GRN, sc=pop(t, A(5, 1) + k * .2), size=36)
        if t > A(5, 6): coin(d, 545, 1470, 55, pop(t, A(5, 6)))
    elif si == 6:
        B["mood"] = "neutral"; box(d, 545, 1200, 230, 170, "", BLU)
        txt(d, 545, 1200, "?", 100, GRYC)
        if t > A(6, 2): tag(d, 545, 1060, "HIDDEN FLAW", RED, sc=pop(t, A(6, 2)), size=34)
    elif si == 7:
        box(d, 545, 1230, 230, 170, "", BLU); B["mood"] = "sad"
        magnifier(d, 500 + 120 * math.sin(t * 3), 1190, 50, pop(t, A(7, 1)))
        B["look"] = -6 + 12 * math.sin(t * 4)
        if t > A(7, 3): tag(d, 545, 1060, "SEARCHING", RED, sc=pop(t, A(7, 3)), size=32)
    elif si == 8:
        B["mood"] = "sad"; P["mood"] = "sad"
        shield(d, 545, 1150, 85, GRYC, sc=1)
        if t > A(8, 4): cross(d, 545, 1190, 120, (t - A(8, 4)) / .5, w=26)
        if t > A(8, 4): tag(d, 545, 1370, "TRUST DIES", RED, sc=pop(t, A(8, 4)), size=38)
    elif si == 9:
        P["mood"] = "happy"; P["aR"] = 100
        box(d, 545, 1230, 230, 170, "PRODUCT", BLU)
        if t > A(9, 4): tag(d, 545, 1090, "SMALL FLAW", BLU, sc=pop(t, A(9, 4)), size=32)
        if t > A(9, 1): tick(d, 545, 1380, 45, clamp((t - A(9, 1)) / .5), GRN, 16)
    elif si == 10:
        P["mood"] = "happy"; B["mood"] = "happy"; B["aR"] = 110
        u = clamp((t - A(10, 6)) / 1.2)
        shield(d, 545, 1400 - 280 * ease(u), 60 + 90 * ease(u), GRN, sc=1)
        if t > A(10, 6): tag(d, 545, 1470, "BIG TRUST", GRN, sc=pop(t, A(10, 6)), size=38)
        bubble(d, 760, 900, "I believe\nyou.", pop(t, A(10, 2)), (880, 990), size=38)
    elif si == 11: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(10, 6) + .1, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [A(1, 5), A(2, 3), A(3, 4), A(4, 3), A(4, 8), A(4, 12), A(5, 1), A(6, 2), A(7, 3), A(8, 4), A(9, 4), A(10, 2)], [A(3, 4), A(10, 6)], hook=True)
if __name__ == "__main__": E.main()
