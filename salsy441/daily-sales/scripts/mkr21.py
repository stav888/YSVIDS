D='2026-12-21'
HEAD='''import sys, os, math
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
'''
END='''if __name__ == "__main__": E.main()
'''
R={}
R[1]=HEAD+'''SC = [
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
        bubble(d, 600, 1000, "Here is why\\nit makes sense.", pop(t, A(5, 3)), (840, 1090), size=30)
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
'''+END
R[2]=HEAD+'''SC = [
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
        bubble(d, 340, 880, "What is\\nbehind it?", pop(t, A(2, 2)), (190, 980), size=40)
        if t > A(2, 5): hi = True; tag(d, 560, 1340, "?", RED, sc=pop(t, A(2, 5)), size=72)
    elif si == 3:
        if t > A(3, 2): tag(d, 560, 1010, "FIRST THING", GRYC, sc=pop(t, A(3, 2)), size=34)
        if t > A(3, 9): hi = True; tag(d, 560, 1350, "REAL THING", GRN, sc=pop(t, A(3, 9)), size=38)
    elif si == 4:
        B["mood"] = "sad"; bubble(d, 770, 880, "Too expensive!", pop(t, A(4, 0)), (900, 970), size=44)
    elif si == 5:
        P["mood"] = "happy"; P["aR"] = 90
        if t < A(5, 6): bubble(d, 340, 880, "Compared\\nto what?", pop(t, A(5, 1)), (190, 980), size=40)
        else: bubble(d, 360, 880, "What would make\\nit worth it?", pop(t, A(5, 6)), (190, 980), size=38)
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
            bubble(d, 340, 880, "It's not\\nexpensive!", pop(t, A(9, 0)), (190, 980), size=40)
            bubble(d, 760, 880, "Yes\\nit is!", pop(t, A(9, 3)), (900, 970), size=40)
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
'''+END
R[3]=HEAD+'''SC = [
 ["Don't|h start|h", "with|s a|s", "LOGO.|b"],
 ["If|s you|s want|s to|s know", "HOW|g TO|g MAKE|g", "MONEY|g as|s a|s", "BEGINNER,|g"],
 ["SELL|g ONE|h", "USEFUL|g SKILL|g", "to|s ONE|h PERSON|h", "before|s you|s build|s a|s", "BRAND.|b"],
 ["Think|s of|s something|s", "you|s CAN|g DO|g", "that|s someone|s else|s", "would|s HAPPILY|h PAY|h", "to|s AVOID,|g"],
 ["like|s EDITING,|g", "CLEANING,|g", "or|s SETTING|g", "UP|g their|s", "ACCOUNTS.|g"],
 ["OFFER|g it|s to|s", "ONE|h PERSON|h", "you|s know,|s", "CHARGE|g a|s", "FAIR|h PRICE,|h", "even|s a|s SMALL|g one,|s"],
 ["and|s do|s the|s", "WORK|g WELL.|g"],
 ["Then|s ASK|g for|s", "FEEDBACK,|g", "and|s ASK|g", "WHO|h ELSE|h", "needs|s it.|s"],
 ["The|s LOGO|b and|s", "the|s WEBSITE|b", "can|s WAIT,|b", "because|s PROOF|g", "comes|s before|s", "POLISH.|g"],
 ["No|s PROMISES|h", "on|s INCOME,|h", "but|s a|s FIRST|g", "PAYING|g CUSTOMER|g", "teaches|s MORE|b", "than|s a|s MONTH|b", "of|s PLANNING.|b"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
def logo(d, x, y, r, sc=1.0, dim=False):
    if sc <= .02: return
    r *= sc; c = (170, 175, 190) if dim else (47, 98, 190)
    ci(d, x, y, r, c); ci(d, x, y, r * .72, (255, 255, 255)); ci(d, x, y, r * .42, (224, 165, 38) if not dim else (200, 200, 205))
    for k in range(4):
        a = k * math.pi / 2 + .6; ci(d, x + math.cos(a) * r * 1.25, y + math.sin(a) * r * 1.25, r * .1, (224, 165, 38))
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 220; bx = 880; showB = False
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    if si == 0:
        P["mood"] = "sad"; P["aR"] = 80
        logo(d, 650, 1010, 120, sc=1 + .05 * math.sin(t * 6))
        bubble(d, 330, 850, "I need a brand\\nfirst!", 1, (220, 960), size=38)
        cross(d, 650, 1010, 150, (t - .7) / .6, w=22)
    elif si == 1:
        P["mood"] = "happy"
        if t > A(1, 8): coin(d, 700, 1060, 70, pop(t, A(1, 8)))
        if t > A(1, 11): tag(d, 545, 1290, "BEGINNER", BLU, sc=pop(t, A(1, 11)), size=40)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 80
        if t > A(2, 3): tag(d, 545, 1060, "1 SKILL", GRN, sc=pop(t, A(2, 3)), size=34)
        if t > A(2, 6): showB = True; B["mood"] = "happy"; tag(d, 545, 1180, "1 PERSON", BLU, sc=pop(t, A(2, 6)), size=34)
        if t > A(2, 11): tag(d, 545, 1330, "BRAND", GRYC, sc=pop(t, A(2, 11)), size=34); cross(d, 545, 1330, 60, (t - A(2, 11) - .1) / .4, w=14)
    elif si == 3:
        P["mood"] = "happy"
        bubble(d, 520, 880, "What do people\\nhate doing?", pop(t, A(3, 0)), (300, 990), size=38, thought=True)
        if t > A(3, 11): coin(d, 700, 1190, 70, pop(t, A(3, 11)))
        if t > A(3, 12): tag(d, 545, 1360, "THEY PAY TO AVOID IT", GRN, sc=pop(t, A(3, 12)), size=32)
    elif si == 4:
        P["mood"] = "happy"
        for w_, s, c, y in ((1, "EDITING", BLU, 1040), (2, "CLEANING", GRN, 1180), (7, "ACCOUNTS", RED, 1320)):
            if t > A(4, w_): tag(d, 680, y, s, c, sc=pop(t, A(4, w_)), size=44)
    elif si == 5:
        P["mood"] = "happy"; showB = True; B["mood"] = "neutral"
        if t < A(5, 5): bubble(d, 380, 1000, "Want help\\nwith this?", pop(t, A(5, 0)), (230, 1090), size=34)
        else: bubble(d, 700, 1000, "Sure, how\\nmuch?", pop(t, A(5, 5)), (860, 1090), size=34)
        if t > A(5, 9): tag(d, 545, 1230, "FAIR PRICE", GRN, sc=pop(t, A(5, 9)), size=34)
        if t > A(5, 13): coin(d, 545, 1360, 55, pop(t, A(5, 13)))
    elif si == 6:
        P["mood"] = "happy"; P["aR"] = 100 + 30 * math.sin(t * 9)
        if t > A(6, 3): tag(d, 650, 1100, "WORK", BLU, sc=pop(t, A(6, 3)), size=40)
        if t > A(6, 4): tick(d, 650, 1250, 70, (t - A(6, 4)) / .5, GRN, 20)
    elif si == 7:
        P["mood"] = "happy"; showB = True; B["mood"] = "happy"; B["aR"] = 110
        if t < A(7, 4): bubble(d, 360, 880, "How did\\nI do?", pop(t, A(7, 0)), (230, 980), size=40)
        elif t < A(7, 8): bubble(d, 380, 880, "Who else\\nneeds this?", pop(t, A(7, 4)), (230, 980), size=40)
        else: bubble(d, 720, 880, "My friend\\ndoes!", pop(t, A(7, 8)), (860, 970), size=40)
    elif si == 8:
        P["mood"] = "happy"; X = 170
        logo(d, 430, 1090, 50, sc=pop(t, A(8, 1)), dim=t > A(8, 4)); 
        if t > A(8, 3): rr(d, 360, 1190, 500, 1270, 12, (225, 228, 235), GRYC, 4); txt(d, 430, 1230, "WEBSITE", 26, GRYC)
        if t > A(8, 5): tag(d, 430, 1340, "LATER", GRYC, sc=pop(t, A(8, 5)), size=34)
        u = ease((t - A(8, 8)) / .9)
        if t > A(8, 7): rr(d, 600, G - 330 * u, 720, G, 10, GRN); tag(d, 660, 1060, "PROOF", GRN, sc=pop(t, A(8, 7)), size=34)
        if t > A(8, 11): rr(d, 790, G - 90 * ease((t - A(8, 11)) / .5), 910, G, 10, GRYC); tag(d, 850, 1330, "POLISH", GRYC, sc=pop(t, A(8, 11)), size=30)
    elif si == 9:
        P["mood"] = "happy"; X = 160
        if t > A(9, 7): coin(d, 480, 1290, 70, pop(t, A(9, 7))); tag(d, 480, 1420, "1 FIRST CUSTOMER", GRN, sc=pop(t, A(9, 8)), size=28)
        if t > A(9, 13): clock(d, 820, 1290, 80, (t - A(9, 13)) * 200, pop(t, A(9, 13))); tag(d, 820, 1420, "1 MONTH PLANNING", GRYC, sc=pop(t, A(9, 15)), size=26)
    elif si == 10: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(9, 8) + .1, 480, 1100, 5, 90)
    return False
E.setup(SC, world, [A(1, 8), A(1, 11), A(2, 3), A(2, 6), A(2, 11), A(3, 11), A(4, 1), A(4, 2), A(4, 7), A(5, 5), A(5, 9), A(6, 3), A(7, 4), A(8, 7), A(9, 7), A(9, 13)], [A(2, 6), A(9, 8)], hook=True)
'''+END
for i,s in R.items(): open(f'{D}-{i}/render.py','w',encoding='utf-8').write(s)
