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
 ["Buyers|b decide|b", "first,|b then|s they|s", "EXPLAIN.|g"],
 ["If|s you|s want|s to|s", "understand|s SALES|g", "PSYCHOLOGY,|g", "start|s HERE,|h"],
 ["because|s PEOPLE|h", "CHOOSE|g with|s a|s", "FEELING,|b", "and|s then|s look|s for", "REASONS|g to|s", "DEFEND|g it.|s"],
 ["So|s speak|s to|s the|s", "FEELING|b first,|h", "like|s the|s RELIEF|g", "of|s NEVER|b", "CHASING|g LATE|g", "INVOICES|g again.|s"],
 ["Then|s hand|s them|s the|s", "REASONS,|g", "a|s NUMBER,|h", "a|s RESULT,|h", "a|s STORY|h from|s", "a|s CUSTOMER|g", "like|s them,|s"],
 ["so|s they|s can|s", "EXPLAIN|g the|s", "CHOICE|g to|s", "their|s BOSS|h", "and|s to|s", "THEMSELVES.|g"],
 ["Lead|s with|s", "FACTS|b and|s", "they|s NOD,|g", "but|s they|s", "DO|b NOT|b MOVE.|b"],
 ["Lead|s with|s the|s", "FEELING,|g", "and|s the|s FACTS|h", "become|s", "PERMISSION.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def checklist(d, x, y, n, sc=1.0, title="REASONS"):
    w = 190 * sc; h = 215 * sc
    rr(d, x - w + 7, y - h + 9, x + w + 7, y + h + 9, 22, (205, 205, 208))
    rr(d, x - w, y - h, x + w, y + h, 22, (255, 255, 255), (205, 208, 214), 4)
    rr(d, x - w, y - h, x + w, y - h + 62 * sc, 22, BLU); txt(d, x, y - h + 31 * sc, title, 34 * sc, (255, 255, 255))
    for k in range(3):
        yy = y - h + 120 * sc + k * 62 * sc
        rr(d, x - w + 30, yy - 12, x + w - 30, yy + 12, 8, (226, 229, 236))
        if n > k: tick(d, x - w + 52, yy, 16, clamp(n - k), GRN, 8)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 220; bx = 850; showB = True
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    beat = 1 + .12 * abs(math.sin(t * 5))
    if si == 0:
        P["mood"] = "happy"; B["mood"] = "happy"; B["aR"] = 110
        heart(d, 560, 1040, 60, sc=beat)
        bubble(d, 760, 840, "I want it!", 1, (850, 930), size=44)
        if t > A(0, 5): checklist(d, 545, 1300, clamp((t - A(0, 5)) / .6) * 3, pop(t, A(0, 5)) * .5)
    elif si == 1:
        P["mood"] = "happy"; heart(d, 545, 1150, 70, sc=beat)
        if t > A(1, 5): tag(d, 545, 1010, "SALES PSYCHOLOGY", BLU, sc=pop(t, A(1, 5)), size=30)
        if t > A(1, 8): tag(d, 545, 1290, "START HERE", RED, sc=pop(t, A(1, 8)), size=30)
    elif si == 2:
        B["mood"] = "happy"
        heart(d, 450, 1150, 65, sc=beat * pop(t, A(2, 4)) if t > A(2, 3) else 0)
        if t > A(2, 4): tag(d, 450, 1290, "FEELING", RED, sc=pop(t, A(2, 4)), size=28)
        if t > A(2, 9): checklist(d, 650, 1180, 3 * clamp((t - A(2, 10)) / 1.0), pop(t, A(2, 9)) * .5)
        if t > A(2, 10): ln(d, [(515, 1150), (535, 1150)], GRYC, 8); poly(d, [(535, 1135), (535, 1165), (553, 1150)], GRYC)
        if t > A(2, 12): tag(d, 650, 1370, "DEFEND IT", BLU, sc=pop(t, A(2, 12)), size=26)
        bx = 880
    elif si == 3:
        P["mood"] = "happy"; B["mood"] = "happy"
        heart(d, 545, 1050, 55, sc=beat)
        for k in range(3):
            u = pop(t, A(3, 8) + .0) if k == 0 else 1
            x0 = 420 + k * 125; y0 = 1290
            if t > A(3, 8) - .3:
                rr(d, x0 - 55, y0 - 75, x0 + 55, y0 + 75, 12, (255, 255, 255), RED, 4); txt(d, x0, y0 - 25, "LATE", 24, RED); txt(d, x0, y0 + 15, "INVOICE", 18, DRK)
                cross(d, x0, y0, 45, (t - A(3, 10) - k * .12) / .4, w=12)
        if t > A(3, 12): tag(d, 545, 1440, "RELIEF", GRN, sc=pop(t, A(3, 12)), size=34)
    elif si == 4:
        B["mood"] = "happy"
        for k, (w_, tx, c) in enumerate(((5, "A NUMBER", BLU), (7, "A RESULT", GRN), (9, "A STORY", RED))):
            if t > A(4, w_) - .05:
                cx = 415 + k * 130; sc = pop(t, A(4, w_)) * .62
                rr(d, cx - 95 * sc, 1070 - 100 * sc, cx + 95 * sc, 1070 + 100 * sc, 20, (255, 255, 255), c, 6)
                txt(d, cx, 1040, ("3x", "DONE", "Sam") [k] if sc > .5 else "", 56 * sc, c); txt(d, cx, 1115, tx, 26 * sc, DRK)
    elif si == 5:
        B["mood"] = "happy"; B["aR"] = 100
        bubble(d, 600, 1000, "Here is why\nit makes sense.", pop(t, A(5, 3)), (840, 1090), size=30)
        if t > A(5, 7): tag(d, 545, 1330, "BOSS", DRK, sc=pop(t, A(5, 7)), size=32)
        if t > A(5, 9): tick(d, 545, 1200, 40, (t - A(5, 9)) / .5, GRN, 14)
    elif si == 6:
        B["mood"] = "neutral"; B["look"] = -6 + 14 * math.sin(t * 6) if t < A(6, 6) else -6
        for k in range(5):
            x0 = 450 + (k % 3) * 120; y0 = 1370 - (k // 3) * 105
            if t > A(6, 2) + k * .15: rr(d, x0 - 50, y0 - 40, x0 + 50, y0 + 40, 10, (255, 255, 255), BLU, 4); txt(d, x0, y0, "FACT", 24, BLU)
        if t > A(6, 5): tag(d, 560, 1040, "STILL STUCK", GRYC, sc=pop(t, A(6, 5)), size=38)
    elif si == 7:
        P["mood"] = "happy"; B["mood"] = "happy"
        heart(d, 545, 1060, 60, sc=beat)
        u = clamp((t - A(7, 6)) / 1.2); bx = lerp(850, 600, ease(u))
        if t > A(7, 5):
            for k in range(3): tick(d, 430 + k * 115, 1330, 30, clamp((t - A(7, 6) - k * .2) / .4), GRN, 14)
        if t > A(7, 8): tag(d, 545, 1200, "PERMISSION", GRN, sc=pop(t, A(7, 8)), size=30)
    elif si == 8: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(7, 8) + .1, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [A(2, 4), A(2, 9), A(3, 8), A(3, 12), A(4, 5), A(4, 7), A(4, 9), A(5, 3), A(5, 7), A(6, 5), A(7, 6), A(7, 8)], [A(2, 4), A(7, 8)], hook=True)
if __name__ == "__main__": E.main()
