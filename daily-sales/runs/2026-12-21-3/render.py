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
        bubble(d, 330, 850, "I need a brand\nfirst!", 1, (220, 960), size=38)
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
        bubble(d, 520, 880, "What do people\nhate doing?", pop(t, A(3, 0)), (300, 990), size=38, thought=True)
        if t > A(3, 11): coin(d, 700, 1190, 70, pop(t, A(3, 11)))
        if t > A(3, 12): tag(d, 545, 1360, "THEY PAY TO AVOID IT", GRN, sc=pop(t, A(3, 12)), size=32)
    elif si == 4:
        P["mood"] = "happy"
        for w_, s, c, y in ((1, "EDITING", BLU, 1040), (2, "CLEANING", GRN, 1180), (7, "ACCOUNTS", RED, 1320)):
            if t > A(4, w_): tag(d, 680, y, s, c, sc=pop(t, A(4, w_)), size=44)
    elif si == 5:
        P["mood"] = "happy"; showB = True; B["mood"] = "neutral"
        if t < A(5, 5): bubble(d, 380, 1000, "Want help\nwith this?", pop(t, A(5, 0)), (230, 1090), size=34)
        else: bubble(d, 700, 1000, "Sure, how\nmuch?", pop(t, A(5, 5)), (860, 1090), size=34)
        if t > A(5, 9): tag(d, 545, 1230, "FAIR PRICE", GRN, sc=pop(t, A(5, 9)), size=34)
        if t > A(5, 13): coin(d, 545, 1360, 55, pop(t, A(5, 13)))
    elif si == 6:
        P["mood"] = "happy"; P["aR"] = 100 + 30 * math.sin(t * 9)
        if t > A(6, 3): tag(d, 650, 1100, "WORK", BLU, sc=pop(t, A(6, 3)), size=40)
        if t > A(6, 4): tick(d, 650, 1250, 70, (t - A(6, 4)) / .5, GRN, 20)
    elif si == 7:
        P["mood"] = "happy"; showB = True; B["mood"] = "happy"; B["aR"] = 110
        if t < A(7, 4): bubble(d, 360, 880, "How did\nI do?", pop(t, A(7, 0)), (230, 980), size=40)
        elif t < A(7, 8): bubble(d, 380, 880, "Who else\nneeds this?", pop(t, A(7, 4)), (230, 980), size=40)
        else: bubble(d, 720, 880, "My friend\ndoes!", pop(t, A(7, 8)), (860, 970), size=40)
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
if __name__ == "__main__": E.main()
