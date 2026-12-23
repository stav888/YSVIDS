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
 ["You|s DON'T|b NEED|b", "MORE|B PRODUCTS.|B"],
 ["If|s you|s are|s LOOKING|s for|s", "BUSINESS|g SALES|g", "STRATEGIES|g and|s", "OPPORTUNITIES,|g"],
 ["start|s with|s the|s ONE|h", "THING|h you|s ALREADY|g", "SELL,|g"],
 ["because|s most|s OWNERS|h", "ADD|b new|s PRODUCTS|b", "when|s they|s should|s", "SELL|g the|s OLD|h", "one|s BETTER.|g"],
 ["PICK|g ONE|g clear|s", "OFFER|g for|s ONE|g", "kind|s of|s BUYER,|g"],
 ["and|s say|s it|s in|s", "ONE|h SENTENCE,|h"],
 ["WHO|g it|s HELPS|g", "and|s WHAT|g", "CHANGES|g for|s them.|s"],
 ["Then|s tell|s that|s", "SENTENCE|g to|s", "TEN|B PEOPLE|B", "this|s WEEK.|g"],
 ["A|s SHOP|h with|s", "FIFTY|b PRODUCTS|b", "CONFUSES|b everyone,|s"],
 ["but|s a|s SHOP|h with|s", "ONE|g CLEAR|g", "PROMISE|g gets|s", "REMEMBERED,|g"],
 ["and|s REMEMBERED|g is|s", "what|s gets|s PAID.|B"],
 ["So|s BEFORE|h you|s build|s", "anything|s NEW,|b", "SELL|g what|s you|s", "ALREADY|g HAVE.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def shelf(d, n, y=1250, col=BLU, cx=545, sc=1.0, wob=0):
    cols = 5 if n > 6 else max(1, min(n, 3))
    for k in range(n):
        r_ = k // cols; c_ = k % cols
        x = cx - (cols - 1) * 60 * sc + c_ * 120 * sc; yy = y - r_ * 95 * sc
        box(d, x, yy, 100 * sc, 80 * sc, "", [BLU, RED, GRN, YEL, GRYC][(k + 1) % 5], sc=1.0)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 190; bx = 890; showB = True
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    beat = 1 + .1 * abs(math.sin(t * 5))
    if si == 0:
        P["mood"] = "sad"; P["aR"] = 90; B["mood"] = "sad"
        shelf(d, 8, 1330, sc=.9)
        tag(d, 545, 1030, "NEW! NEW! NEW!", RED, sc=pop(t, -1), size=34)
        bubble(d, 330, 880, "More\nproducts!", 1, (220, 960), size=40)
        cross(d, 545, 1230, 170, (t - .8) / .6, w=24)
    elif si == 1:
        P["mood"] = "neutral"; showB = False
        if t > A(1, 5): tag(d, 545, 1060, "BUSINESS SALES STRATEGY", BLU, sc=pop(t, A(1, 5)), size=28)
        if t > A(1, 9): tag(d, 545, 1190, "OPPORTUNITIES", GRN, sc=pop(t, A(1, 9)), size=34)
        txt(d, 545, 1330, "?", 150 * (1 + .05 * math.sin(t * 6)), GRYC)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 100; showB = False
        box(d, 545, 1200, 260, 190, "YOUR OFFER", GRN, sc=pop(t, A(2, 3)), size=30)
        if t > A(2, 6): tag(d, 545, 1050, "ALREADY YOURS", BLU, sc=pop(t, A(2, 6)), size=30)
    elif si == 3:
        B["mood"] = "happy"
        shelf(d, 3, 1330, sc=1.0)
        if t > A(3, 4): tag(d, 545, 1100, "+ NEW", RED, sc=pop(t, A(3, 4)), size=34); cross(d, 545, 1220, 100, (t - A(3, 5)) / .4, w=18)
        if t > A(3, 10): tag(d, 545, 1440, "SELL THE OLD ONE BETTER", GRN, sc=pop(t, A(3, 10)), size=26)
    elif si == 4:
        P["mood"] = "happy"; showB = True; B["mood"] = "happy"
        box(d, 545, 1230, 320, 230, "1 OFFER", GRN, sc=pop(t, A(4, 0)) , size=40)
        if t > A(4, 8): tag(d, 545, 1060, "1 BUYER", BLU, sc=pop(t, A(4, 8)), size=36)
    elif si == 5:
        P["mood"] = "happy"; P["aR"] = 110; showB = False
        bubble(d, 560, 900, "One\nsentence.", pop(t, A(5, 4)), (290, 1010), size=48)
        if t > A(5, 5): tick(d, 545, 1250, 60, clamp((t - A(5, 5)) / .5), GRN, 18)
    elif si == 6:
        P["mood"] = "happy"; showB = False
        if t > A(6, 2): tag(d, 600, 1020, "WHO IT HELPS", BLU, sc=pop(t, A(6, 2)), size=34)
        if t > A(6, 5): tag(d, 600, 1160, "WHAT CHANGES", GRN, sc=pop(t, A(6, 5)), size=34)
        if t > A(6, 7): ln(d, [(600, 1220), (600, 1290)], GRYC, 10); poly(d, [(575, 1280), (625, 1280), (600, 1315)], GRYC)
        if t > A(6, 7): coin(d, 600, 1400, 55, pop(t, A(6, 7)))
    elif si == 7:
        P["mood"] = "happy"; showB = False; P["aR"] = 120
        for k in range(10):
            if t > A(7, 5) + k * .08:
                x = 330 + (k % 5) * 110; y = 1180 + (k // 5) * 140
                ci(d, x, y - 35, 20, GRYC); rr(d, x - 18, y - 12, x + 18, y + 45, 10, GRYC)
        if t > A(7, 5): tag(d, 560, 1060, "10 PEOPLE", BLU, sc=pop(t, A(7, 5)), size=38)
    elif si == 8:
        P["mood"] = "sad"; B["mood"] = "sad"; showB = True
        shelf(d, 15, 1370, sc=.62)
        if t > A(8, 5): tag(d, 545, 1060, "50 PRODUCTS", RED, sc=pop(t, A(8, 5)), size=34)
        txt(d, 700, 1000 + 8 * math.sin(t * 8), "?", 120, RED)
    elif si == 9:
        P["mood"] = "happy"; B["mood"] = "happy"
        box(d, 545, 1250, 250, 190, "1 CLEAR\nPROMISE", GRN, sc=1.0, size=26)
        if t > A(9, 7): heart(d, 545, 1060, 60, sc=beat)
        if t > A(9, 8): tag(d, 545, 1420, "REMEMBERED", GRN, sc=pop(t, A(9, 8)), size=34)
    elif si == 10:
        P["mood"] = "happy"; B["mood"] = "happy"; B["aR"] = 110
        if t > A(10, 3): coin(d, 545, 1150, 85, pop(t, A(10, 3))); tag(d, 545, 1310, "PAID", GRN, sc=pop(t, A(10, 3)), size=44)
    elif si == 11:
        P["mood"] = "happy"; showB = False
        box(d, 545, 1230, 280, 200, "YOUR OFFER", GRN, sc=1.0, size=30)
        if t > A(11, 8): tag(d, 545, 1080, "SELL IT NOW", GRN, sc=pop(t, A(11, 8)), size=36)
    elif si == 12: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(10, 3) + .1, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [A(1, 5), A(1, 9), A(2, 3), A(2, 6), A(3, 4), A(4, 8), A(6, 2), A(6, 5), A(7, 5), A(8, 5), A(9, 8), A(10, 3), A(11, 8)], [A(2, 3), A(10, 3)], hook=True)
if __name__ == "__main__": E.main()
