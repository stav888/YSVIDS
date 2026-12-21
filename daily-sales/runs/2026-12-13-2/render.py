import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["Do|s you|s know|s your|s NUMBERS?|B", "Most|s salespeople|h don't.|b", "They|s just|s hope.|i"],
 ["Hope|h is|s NOT|b a|s plan.|i", "Write|g it|s down.|i"],
 ["One|h hundred|h calls.|s", "Twenty|h conversations.|s", "Five|h meetings.|s", "ONE|g DEAL.|g"],
 ["Now|s you|s know|s the", "PRICE|g of|s a|s sale.|i"],
 ["Want|s two|h deals|h this|s week?|i", "Make|s TWO|g HUNDRED|g calls.|h"],
 ["No|b guessing.|s", "No|b moods.|s", "No|b luck.|s", "Just|s MATH.|B"],
 ["Track|g every|s call,|h", "every|s meeting,|h", "every|s close.|h"],
 ["What|s you|s measure,|h", "you|s can|s GROW.|g", "What|s you|s ignore,|h", "you|s LOSE.|b"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
def bar(d, cx, y, w, s, col, lab, size=34):
    if s <= .02: return
    w *= s
    rr(d, cx - w/2, y - 50, cx + w/2, y + 50, 18, col)
    txt(d, cx, y, lab, size*min(1, s), (255,255,255))
def note(d, x, y, s):
    if s <= .02: return
    rr(d, x-130*s, y-170*s, x+130*s, y+170*s, 16*s, (255,255,255), DRK, 6*s)
    for k in range(5): ln(d, [(x-90*s, y-100*s + k*55*s), (x+90*s, y-100*s + k*55*s)], (190,200,215), 6*s)
    txt(d, x, y-140*s, "PLAN", 36*s, GRN)
def cloud(d, x, y, s, lab):
    if s <= .02: return
    for dx, dy, r in ((-70, 10, 60), (0, -25, 80), (75, 10, 60), (0, 30, 60)):
        ci(d, x+dx*s, y+dy*s, r*s, (220,226,236))
    txt(d, x, y+10*s, lab, 40*s, GRYC)
def tick(d, x, y, u, col=GRN):
    if u <= 0: return
    a = ease(u*2); b = ease(u*2-1)
    ln(d, [(x-30, y), (x-30+18*a, y+22*a)], col, 12)
    if b > 0: ln(d, [(x-12, y+22), (x-12+45*b, y+22-55*b)], col, 12)
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; X=260; light=False
    if si == 0:
        X = 540; P["look"] = 0
        if t > T(4) and t < T(8): bubble(d, 760, 880, "?", pop(t, T(4)), (620, 1030), size=80, thought=True); P["mood"] = "neutral"; P["aL"] = P["aR"] = 60
        if t > T(8): bubble(d, 760, 880, "Hope...", pop(t, T(10)), (620, 1030), size=46, thought=True); P["mood"] = "neutral"; P["aL"] = P["aR"] = 150
    elif si == 1:
        if t < T(16):
            cloud(d, 760, 1050, pop(t, T(11)), "HOPE")
            cross(d, 760, 1050, 120, (t - T(13))/.45, w=22)
        P["mood"] = "neutral"; P["look"] = 6
        if t > T(16):
            X = 260; P["mood"] = "happy"; P["aR"] = 70
            note(d, 760, 1200, pop(t, T(16)))
    elif si == 2:
        X = 180; P["aR"] = 80; P["look"] = 6; P["mood"] = "neutral" if t < T(26) else "happy"
        bar(d, 640, 960, 640, pop(t, T(19)), BLU, "100 CALLS")
        bar(d, 640, 1090, 500, pop(t, T(22)), (90,120,200), "20 TALKS")
        bar(d, 640, 1220, 360, pop(t, T(24)), YEL, "5 MEETINGS", 30)
        bar(d, 640, 1350, 240, pop(t, T(26)), GRN, "1 DEAL")
    elif si == 3:
        X = 260; P["look"] = 6; P["mood"] = "happy"; P["aR"] = 70
        coin(d, 720, 1150, 110, pop(t, T(32)))
        tag(d, 720, 960, "1 DEAL = 100 CALLS", GRN, sc=pop(t, T(33)), size=34)
    elif si == 4:
        X = 260; P["look"] = 6; P["mood"] = "happy"
        tag(d, 720, 960, "2 DEALS", GRN, sc=pop(t, T(37)), size=44)
        if t > T(41):
            P["phone"] = True; P["aR"] = 150
            tag(d, 720, 1100, "200 CALLS", BLU, sc=pop(t, T(42)), size=44)
            for k in range(3):
                r = 50 + ((t*1.4 + k/3) % 1)*90
                d.arc(S2(330-r, 1060-r, 330+r, 1060+r), 290, 350, fill=GRN, width=7*S)
    elif si == 5:
        X = 260; P["look"] = 6; P["mood"] = "neutral" if t < T(51) else "happy"
        for k, (w, lab) in enumerate(((45, "GUESSING"), (47, "MOODS"), (49, "LUCK"))):
            if t > T(w):
                tag(d, 720, 960 + k*110, lab, GRYC, sc=pop(t, T(w)), size=34)
                ln(d, [(600, 960 + k*110), (600 + 240*ease((t - T(w) - .15)/.3), 960 + k*110)], RED, 8)
        if t > T(51):
            tag(d, 720, 1310, "1 + 1 = 2", GRN, sc=pop(t, T(52)), size=50); P["aR"] = 150
    elif si == 6:
        X = 230; P["look"] = 6; P["mood"] = "happy"; P["aR"] = 70
        rr(d, 470, 920, 950, 1420, 24, (255,255,255), DRK, 6)
        rr(d, 630, 895, 790, 945, 12, GRYC)
        for k, (w, lab) in enumerate(((53, "CALLS"), (56, "MEETINGS"), (58, "CLOSES"))):
            y = 1030 + k*130
            rr(d, 510, y-30, 570, y+30, 10, (255,255,255), DRK, 5)
            txt(d, 750, y, lab, 40, DRK)
            tick(d, 545, y-14, (t - T(w))/.35)
    elif si == 7:
        X = 230; P["look"] = 6
        grow = t < T(66)
        P["mood"] = "happy" if grow else ("neutral" if t < T(69) else "sad")
        for k in range(4):
            if grow:
                h = [120, 200, 290, 400][k] * ease((t - T(63) - .1*k)/.4)
                col = GRN
            else:
                h = [400, 290, 200, 110][k] * (1 if t < T(69) else 1 - .5*ease((t - T(69))/.5)); col = RED
            rr(d, 520 + k*110, G - h, 600 + k*110, G, 10, col)
        if grow and t > T(63): tag(d, 700, 960, "GROW", GRN, sc=pop(t, T(65)), size=44)
        if not grow and t > T(69): tag(d, 700, 960, "LOSE", RED, sc=pop(t, T(70)), size=44)
    elif si == 8: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8)
    draw_char(d, X, G, P)
    confetti(d, t, T(26)+.15, 640, 1300, 1, 90)
    return light
E.setup(SC, world, [T(i) for i in (4, 10, 11, 13, 16, 19, 22, 24, 26, 32, 37, 42, 45, 47, 49, 52, 53, 56, 58, 65, 70)], [T(26), T(52)])
if __name__ == "__main__": E.main()
