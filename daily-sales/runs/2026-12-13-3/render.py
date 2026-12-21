import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["The|s best|g investment|h you|s will|s ever|s make", "is|s NOT|b a|s stock.|h", "It|s is|s YOU.|B"],
 ["A|s stock|h can|s CRASH.|b", "A|s skill|g stays|s with|s you", "FOREVER.|g"],
 ["Most|s people|s spend|s money", "on|s things|s that|s LOSE|b value.|i", "A|s new|s phone.|h New|s shoes.|h", "A|s new|s car.|h"],
 ["Winners|g buy|s books,|h", "courses|h and|s coaching.|h"],
 ["Learn|s to|s SELL.|g", "Learn|s to|s SPEAK.|g", "Learn|s to|s NEGOTIATE.|g"],
 ["One|s new|s skill|h can", "DOUBLE|g your|s income,|h", "and|s no|s market|h can|s take|s it", "AWAY.|b"],
 ["Stop|b upgrading|s your|s stuff.|i", "Start|g upgrading|s YOURSELF.|B"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
G = E.GROUND
def chart(d, x, y, s, u, crash=False):
    if s <= .02: return
    rr(d, x-170*s, y-130*s, x+170*s, y+130*s, 16*s, (255,255,255), DRK, 6*s)
    pts = [(-130, 70), (-80, 30), (-40, 50), (0, -10), (40, 10), (80, -60)]
    if crash: pts = pts[:4] + [(40, 40), (80, 60), (120, 100)]
    else: pts = pts + [(120, -90)]
    n = max(2, int(len(pts)*clamp(u) + .999))
    ln(d, [(x+a*s, y+b*s) for a, b in pts[:n]], RED if crash else GRN, 10*s)
def bulb(d, x, y, s, t):
    if s <= .02: return
    for k in range(8):
        a = k*math.pi/4 + t*.6
        ln(d, [(x+math.cos(a)*105*s, y-20*s+math.sin(a)*105*s), (x+math.cos(a)*135*s, y-20*s+math.sin(a)*135*s)], YEL, 9*s)
    ci(d, x, y-20*s, 80*s, (250, 210, 70), (215, 160, 30), 6*s)
    rr(d, x-38*s, y+50*s, x+38*s, y+100*s, 10*s, GRYC)
def car(d, x, y, s):
    if s <= .02: return
    rr(d, x-130*s, y-70*s, x+130*s, y-10*s, 22*s, (200, 60, 60))
    rr(d, x-70*s, y-120*s, x+60*s, y-60*s, 20*s, (200, 60, 60))
    rr(d, x-55*s, y-110*s, x+45*s, y-70*s, 10*s, (190, 225, 245))
    ci(d, x-75*s, y-10*s, 30*s, DRK); ci(d, x+75*s, y-10*s, 30*s, DRK)
def shoe(d, x, y, s):
    if s <= .02: return
    rr(d, x-80*s, y-40*s, x+80*s, y, 18*s, BLU); rr(d, x-80*s, y-90*s, x-10*s, y-20*s, 18*s, BLU)
    ln(d, [(x-80*s, y-4*s), (x+80*s, y-4*s)], (255,255,255), 8*s)
def mphone(d, x, y, s):
    if s <= .02: return
    rr(d, x-45*s, y-170*s, x+45*s, y, 14*s, DRK); rr(d, x-36*s, y-155*s, x+36*s, y-15*s, 8*s, (190, 225, 245))
def books(d, x, y, s):
    if s <= .02: return
    for k, c in enumerate(((47,111,223), (184,51,46), (38,140,80), (224,165,38))):
        rr(d, x-110*s + k*6*s, y-(k+1)*45*s, x+110*s + k*6*s, y-k*45*s - 4*s, 8*s, c)
def laptop(d, x, y, s):
    if s <= .02: return
    rr(d, x-120*s, y-170*s, x+120*s, y-20*s, 12*s, DRK); rr(d, x-105*s, y-157*s, x+105*s, y-33*s, 6*s, (190, 225, 245))
    poly(d, [(x+-20*s, y-125*s), (x-20*s, y-65*s), (x+30*s, y-95*s)], RED)
    rr(d, x-150*s, y-20*s, x+150*s, y, 8*s, GRYC)
def lock(d, x, y, s):
    if s <= .02: return
    d.arc(S2(x-60*s, y-150*s, x+60*s, y-30*s), 180, 360, fill=GRYC, width=int(22*s*S))
    ln(d, [(x-60*s, y-90*s), (x-60*s, y-60*s)], GRYC, 22*s); ln(d, [(x+60*s, y-90*s), (x+60*s, y-60*s)], GRYC, 22*s)
    rr(d, x-95*s, y-70*s, x+95*s, y+80*s, 18*s, YEL); ci(d, x, y, 18*s, DRK)
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; X=260; light=False
    if si == 0:
        X = 260 if t < T(11) else 540
        if t < T(11):
            chart(d, 760, 1150, pop(t, T(9)), (t - T(9))/.8); P["look"] = 6; P["mood"] = "neutral"
        else:
            P["aL"] = P["aR"] = 150; P["mood"] = "happy"
            tag(d, 540, 960, "YOU", GRN, sc=pop(t, T(13)), size=56)
    elif si == 1:
        P["look"] = 6
        if t < T(18):
            chart(d, 760, 1150, 1, (t - T(15))/.6, crash=True); P["mood"] = "sad" if t > T(17) else "neutral"
            if t > T(17): tag(d, 760, 960, "CRASH", RED, sc=pop(t, T(17)), size=40)
        else:
            bulb(d, 760, 1150, pop(t, T(19)), t); P["mood"] = "happy"; P["aR"] = 70
            if t > T(23): tag(d, 760, 960, "FOREVER", GRN, sc=pop(t, T(23)), size=40)
    elif si == 2:
        X = 200; P["look"] = 6; P["mood"] = "neutral"
        mphone(d, 470, G, pop(t, T(35))); shoe(d, 680, G, pop(t, T(37))); car(d, 880, G, pop(t, T(40))*.85)
        if t > T(31): tag(d, 680, 1080, "VALUE DOWN", RED, sc=pop(t, T(31)), size=36)
    elif si == 3:
        X = 220; P["look"] = 6; P["mood"] = "happy"; P["aR"] = 70
        books(d, 520, G, pop(t, T(43))); laptop(d, 830, G, pop(t, T(44))*.9)
        if t > T(46): tag(d, 680, 1050, "COACHING", BLU, sc=pop(t, T(46)), size=36)
    elif si == 4:
        X = 260; P["look"] = 6; P["mood"] = "happy"
        for k, (w, lab, col) in enumerate(((49, "SELL", GRN), (52, "SPEAK", BLU), (55, "NEGOTIATE", (150,80,180)))):
            if t > T(w) - .1:
                tag(d, 720, 1290 - k*140, lab, col, sc=pop(t, T(w)), size=42)
        last = max([T(w) for w in (49, 52, 55) if t > T(w)] or [-9])
        P["jump"] = max(0, math.sin(clamp((t - last)/.35)*math.pi))*40
        P["aR"] = 150 if t > T(55) else 70
    elif si == 5:
        X = 230; P["look"] = 6; P["mood"] = "happy"
        if t < T(63):
            h1 = 200; h2 = 200 + 200*ease((t - T(60))/.5)
            rr(d, 560, G - h1, 680, G, 12, GRYC); rr(d, 760, G - h2, 880, G, 12, GRN)
            txt(d, 620, G - h1 - 40, "NOW", 34, GRYC)
            if t > T(60): tag(d, 820, G - h2 - 60, "x2", GRN, sc=pop(t, T(60)), size=50)
        else:
            lock(d, 720, 1240, pop(t, T(63)))
            if t > T(66): tag(d, 720, 980, "YOURS", GRN, sc=pop(t, T(66)), size=44)
    elif si == 6:
        X = 260; P["look"] = 6
        if t < T(74):
            car(d, 760, G, .8); cross(d, 760, G - 80, 140, (t - T(70))/.5, w=22); P["mood"] = "neutral"
        else:
            X = 540; P["mood"] = "happy"; P["aL"] = P["aR"] = 150
            u = ease((t - T(74))/.4)
            ln(d, [(800, 1350), (800, lerp(1350, 1050, u))], GRN, 18)
            poly(d, [(760, lerp(1350, 1050, u)), (840, lerp(1350, 1050, u)), (800, lerp(1350, 1050, u) - 50)], GRN)
            tag(d, 540, 880, "UPGRADE: YOU", GRN, sc=pop(t, T(76)), size=40)
    elif si == 7: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8)
    draw_char(d, X, G, P)
    confetti(d, t, T(76)+.1, 540, 1000, 1, 90)
    return light
E.setup(SC, world, [T(i) for i in (9, 13, 17, 19, 23, 31, 35, 37, 40, 43, 44, 46, 49, 52, 55, 60, 63, 66, 70, 74)], [T(13), T(76)])
if __name__ == "__main__": E.main()
