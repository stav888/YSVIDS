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
 ["Your|s SIDE|b", "HUSTLE|b has|s", "NO|B REPEAT|B", "BUYERS.|B"],
 ["If|s you|s want|s to|s go|s", "from|s SIDE|g HUSTLE|g", "to|s STEADY|g INCOME,|g"],
 ["STOP|b selling|s", "ONE|h TIME|h JOBS,|b"],
 ["and|s TURN|g them|s into|s", "a|s MONTHLY|g", "SERVICE.|g"],
 ["A|s ONE|h TIME|h JOB|h", "pays|s you|s ONCE,|b"],
 ["and|s then|s you|s must|s", "FIND|h a|s NEW|h", "CUSTOMER,|h"],
 ["so|s you|s start|s from|s", "ZERO|b every|s", "MONTH.|b"],
 ["Instead,|s offer|s to|s", "HANDLE|g it|s EVERY|g", "MONTH|g for|s a|s", "FIXED|h PRICE,|h"],
 ["like|s CLEANING,|g", "EDITING,|g", "or|s taking|s care|s of|s", "their|s SOCIAL|g POSTS.|g"],
 ["FIVE|B customers|s", "PAYING|g a|s", "HUNDRED|g dollars|s", "a|s MONTH|g"],
 ["is|s FIVE|g HUNDRED|g", "DOLLARS|g you|s", "ALREADY|h KNOW|h", "about|s before|s", "the|s MONTH|h BEGINS.|h"],
 ["That|s is|s how|s a|s", "HUSTLE|g becomes|s", "INCOME.|g"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
def person(d, x, y, col=GRYC, sc=1.0):
    ci(d, x, y - 36 * sc, 20 * sc, col); rr(d, x - 18 * sc, y - 12 * sc, x + 18 * sc, y + 45 * sc, 10, col)
def cal(d, x, y, n, sc=1.0, col=BLU):
    rr(d, x - 90 * sc, y - 70 * sc, x + 90 * sc, y + 70 * sc, 12, (255, 255, 255), col, 5)
    rr(d, x - 90 * sc, y - 70 * sc, x + 90 * sc, y - 38 * sc, 12, col)
    txt(d, x, y + 12 * sc, str(n), 56 * sc, DRK)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 190; bx = 890; showB = True
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    beat = 1 + .1 * abs(math.sin(t * 5))
    if si == 0:
        P["mood"] = "sad"; showB = True; B["mood"] = "neutral"
        tag(d, 545, 1060, "ONE-TIME JOB", RED, sc=pop(t, -1), size=34)
        coin(d, 545, 1230, 70, 1)
        bx = 900 + 400 * ease((t - .5) / 1.2); B["col"] = GREY
        bubble(d, 760, 900, "Thanks,\nbye!", pop(t, .3), (880, 990), size=40)
    elif si == 1:
        P["mood"] = "happy"; showB = False
        if t > A(1, 6): tag(d, 545, 1050, "SIDE HUSTLE", GRYC, sc=pop(t, A(1, 6)), size=34)
        if t > A(1, 9): ln(d, [(545, 1110), (545, 1200)], GRYC, 10); poly(d, [(515, 1190), (575, 1190), (545, 1230)], GRYC)
        if t > A(1, 9): tag(d, 545, 1310, "STEADY INCOME", GRN, sc=pop(t, A(1, 9)), size=36)
    elif si == 2:
        P["mood"] = "neutral"; showB = False
        tag(d, 545, 1150, "ONE TIME JOBS", RED, sc=1, size=38)
        if t > A(2, 3): cross(d, 545, 1150, 190, (t - A(2, 3)) / .4, w=22)
    elif si == 3:
        P["mood"] = "happy"; showB = False
        for k in range(3):
            if t > A(3, 4) + k * .25: cal(d, 330 + k * 215, 1180, k + 1, sc=pop(t, A(3, 4) + k * .25) * .8, col=GRN)
        if t > A(3, 6): tag(d, 545, 1420, "MONTHLY SERVICE", GRN, sc=pop(t, A(3, 6)), size=34)
    elif si == 4:
        showB = True; B["mood"] = "neutral"; bx = 900
        coin(d, 545, 1230, 70, pop(t, A(4, 5))) 
        tag(d, 545, 1060, "PAID ONCE", RED, sc=pop(t, A(4, 5)), size=36)
    elif si == 5:
        P["mood"] = "sad"; showB = False
        for k in range(4):
            if t > A(5, 4) + k * .12: person(d, 330 + k * 125, 1150, [GRYC, GRYC, GRYC, YEL][k])
        txt(d, 545, 1300, "?", 130 + 6 * math.sin(t * 7), RED)
        if t > A(5, 7): tag(d, 545, 1420, "NEW CUSTOMER", RED, sc=pop(t, A(5, 7)), size=32)
    elif si == 6:
        P["mood"] = "sad"; showB = False
        tag(d, 545, 1100, "$0", RED, sc=pop(t, A(6, 4)), size=90)
        if t > A(6, 5): clock(d, 545, 1330, 80, (t - A(6, 5)) * 220, pop(t, A(6, 5)))
    elif si == 7:
        P["mood"] = "happy"; showB = True; B["mood"] = "happy"; B["aR"] = 110
        bubble(d, 750, 900, "Every month,\nfixed price?", pop(t, A(7, 0)), (880, 990), size=32)
        if t > A(7, 3): cal(d, 545, 1160, "1", sc=pop(t, A(7, 3)), col=GRN)
        if t > A(7, 8): tag(d, 545, 1320, "FIXED PRICE", GRN, sc=pop(t, A(7, 8)), size=36)
    elif si == 8:
        P["mood"] = "happy"; showB = False
        for w_, s, c, y in ((1, "CLEANING", BLU, 1040), (2, "EDITING", GRN, 1180), (9, "SOCIAL POSTS", RED, 1320)):
            if t > A(8, w_): tag(d, 600, y, s, c, sc=pop(t, A(8, w_)), size=40)
    elif si == 9:
        P["mood"] = "happy"; showB = False
        for k in range(5):
            if t > A(9, 0) + k * .15: person(d, 360 + k * 110, 1120, GRN); tag(d, 360 + k * 110, 1230, "$100", GRN, sc=pop(t, A(9, 0) + k * .15), size=22)
        if t > A(9, 7): tag(d, 545, 1380, "PER MONTH", BLU, sc=pop(t, A(9, 7)), size=34)
    elif si == 10:
        P["mood"] = "happy"; showB = False
        if t > A(10, 1): tag(d, 545, 1100, "$500", GRN, sc=pop(t, A(10, 1)) * 1.0, size=100)
        if t > A(10, 6): tag(d, 545, 1300, "KNOWN IN ADVANCE", BLU, sc=pop(t, A(10, 6)), size=30)
        if t > A(10, 8): cal(d, 545, 1440, "1", sc=pop(t, A(10, 8)) * .6, col=GRN)
    elif si == 11:
        P["mood"] = "happy"; showB = False; P["aR"] = 130
        u = ease((t - A(11, 4)) / 1.0)
        for k in range(3): rr(d, 330 + k * 110, G - (60 + 110 * k) * (.2 + .8 * u), 410 + k * 110, G, 8, GRN)
        if t > A(11, 6): tag(d, 545, 1100, "INCOME", GRN, sc=pop(t, A(11, 6)), size=44)
        coin(d, 800, 1300, 60, pop(t, A(11, 6)))
    elif si == 12: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(10, 1) + .1, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [A(1, 6), A(1, 9), A(2, 3), A(3, 4), A(4, 5), A(5, 7), A(6, 4), A(7, 3), A(7, 8), A(8, 1), A(8, 9), A(9, 7), A(10, 1), A(10, 6), A(11, 6)], [A(10, 1), A(11, 6)], hook=True)
if __name__ == "__main__": E.main()
