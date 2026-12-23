import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["One|s paycheck|h is|s", "one|s point|s of|s", "FAILURE.|b"],
 ["If|s your|s boss|h says|s goodbye,|i", "your|s income|h goes|s to|s", "ZERO.|b"],
 ["That|s is|s not|s safe.|i", "That|s is|s FRAGILE.|b"],
 ["Wealthy|h people|s", "build|s more|s PIPES.|g"],
 ["First,|s master|g the|s", "job|h you|s have.|i"],
 ["Then|s add|s a|s", "second|h STREAM.|g"],
 ["A|s side|s business.|h", "A|s skill|s you|s sell|s", "on|s weekends.|i", "An|s investment|h that|s", "pays|g every|s month.|i"],
 ["Then|s add|s a|s THIRD.|g"],
 ["Now,|s if|s one|s pipe|h breaks,|b", "the|s money|g keeps|s", "FLOWING.|g"],
 ["Stop|b begging|s for|s a|s raise.|i", "Start|g building|s STREAMS.|g"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
G = E.GROUND
TOP = 930
def pipe(d, x, s, lab, col, t, flow=True, broken=0.0):
    """vertical pipe from TOP down to a spout; coins fall into bucket at ground"""
    if s <= .02: return
    end = lerp(TOP, 1230, s)
    rr(d, x-26, TOP-30, x+26, end, 10, col)
    rr(d, x-40, end-10, x+40, end+16, 8, col)
    if lab: tag(d, x, TOP-70, lab, col, sc=min(1, s), size=28)
    if broken > 0:
        rr(d, x-34, 1060, x+34, 1100, 4, (250, 248, 244))
        cross(d, x, 1080, 40, broken, w=10)
    if flow and s > .95 and broken <= 0:
        for k in range(3):
            q = ((t*1.3 + k/3) % 1)
            coin(d, x, end + 30 + q*170, 18, 1)
def bucket(d, x, fill):
    poly(d, [(x-110, G-170), (x+110, G-170), (x+85, G), (x-85, G)], DRK)
    h = 150*clamp(fill)
    if h > 4: poly(d, [(x-85-25*h/170, G-12-h), (x+85+25*h/170, G-12-h), (x+80, G-12), (x-80, G-12)], (240, 190, 50))
    txt(d, x, G-60, "$", 60, (255,255,255))
def world(d, t, si, t0):
    P = {"aL":25,"aR":25,"look":6}; X=230; light=False
    if si == 0:
        pipe(d, 640, pop(t, T(1), .5), "PAYCHECK", BLU, t); bucket(d, 640, .5)
        if t > T(4): tag(d, 880, 1150, "1 PIPE", RED, sc=pop(t, T(4)), size=34)
    elif si == 1:
        cut = t > T(11)
        boss = dict(col=GREY, hair=(40,40,44), mood="neutral", look=-6, aR=150 + 20*math.sin(t*10) if T(11) < t < T(12)+.6 else 25)
        draw_char(d, 900, G, boss)
        pipe(d, 640, 1, "PAYCHECK", BLU, t, flow=not cut, broken=(t - T(11))/.4 if cut else 0)
        bucket(d, 640, .5*(1 - ease((t - T(13))/1.2)) if t > T(13) else .5)
        if t > T(11): bubble(d, 880, 900, "Goodbye!", pop(t, T(11)), (900, 1000), size=42)
        P["mood"] = "neutral" if t < T(13) else "sad"
        if t > T(16): tag(d, 640, 1300, "$0", RED, sc=pop(t, T(16)), size=56)
    elif si == 2:
        wob = math.sin(t*9)*(.08 if t > T(23) else .03)
        cx, cy = 640, 1240
        dx, dy = 220*math.cos(wob), 220*math.sin(wob)
        ln(d, [(cx-dx, cy-dy), (cx+dx, cy+dy)], (160, 110, 60), 22)
        ln(d, [(cx, cy), (cx, G)], (160, 110, 60), 18)
        coin(d, cx-dx*.6, cy-dy*.6-40, 34); coin(d, cx+dx*.5, cy+dy*.5-40, 34)
        if t > T(23): tag(d, 640, 1060, "1 LEG = FRAGILE", RED, sc=pop(t, T(23)), size=34)
        P["mood"] = "sad"
    elif si == 3:
        for k, c in enumerate((BLU, GRN, YEL)):
            pipe(d, 480 + k*200, pop(t, T(28)+.15*k, .45), None, c, t)
        bucket(d, 680, .4 + .4*ease((t - T(28))/1.5))
        P["mood"] = "happy"; P["aR"] = 70
    elif si == 4:
        pipe(d, 640, 1, "JOB", BLU, t); bucket(d, 640, .45)
        if t > T(30): tag(d, 230, 900, "MASTER IT", GRN, sc=pop(t, T(30)), size=38); P["aR"] = 150
    elif si == 5:
        pipe(d, 560, 1, "JOB", BLU, t); pipe(d, 780, pop(t, T(39), .5), "STREAM 2", GRN, t); bucket(d, 670, .55)
        P["aR"] = 70; P["mood"] = "happy"
    elif si == 6:
        X = 160
        pipe(d, 400, 1, "JOB", BLU, t)
        labs = [("BUSINESS", T(42), GRN), ("SKILL", T(44), (150,80,180)), ("INVEST", T(50), YEL)]
        for k, (lab, w, c) in enumerate(labs):
            pipe(d, 580 + k*170, pop(t, w, .45), lab, c, t)
        bucket(d, 670, .6 + .1*(t > T(44)) + .1*(t > T(50)))
        P["mood"] = "happy"; P["aR"] = 70
    elif si == 7:
        pipe(d, 480, 1, "JOB", BLU, t); pipe(d, 680, 1, "BUSINESS", GRN, t); pipe(d, 880, pop(t, T(58), .45), "STREAM 3", YEL, t)
        bucket(d, 680, .8); P["mood"] = "happy"; P["aR"] = 150
        X = 200
    elif si == 8:
        br = (t - T(63))/.4 if t > T(63) else 0
        pipe(d, 480, 1, "JOB", BLU, t, flow=br <= 0, broken=br)
        pipe(d, 680, 1, "BUSINESS", GRN, t); pipe(d, 880, 1, "INVEST", YEL, t)
        bucket(d, 680, .85); X = 200
        P["mood"] = "neutral" if T(63) < t < T(65) else "happy"
        if t > T(67): P["aL"] = P["aR"] = 150
    elif si == 9:
        if t < T(73) - .1:
            P["aR"] = 120; P["mood"] = "sad"
            draw_char(d, 860, G, dict(col=GREY, hair=(40,40,44), mood="neutral", look=-6, aL=25, aR=25))
            bubble(d, 520, 940, "Please... a raise?", pop(t, T(68)), (300, 1030), size=40)
            cross(d, 520, 940, 150, (t - T(70))/.4, w=16) if t > T(70) else None
        else:
            for k, c in enumerate((BLU, GRN, YEL, (150,80,180))):
                pipe(d, 470 + k*160, pop(t, T(73)+.12*k, .4), None, c, t)
            bucket(d, 710, .9); P["mood"] = "happy"; P["aR"] = 150; X = 200
    elif si == 10: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8)
    draw_char(d, X, G, P)
    confetti(d, t, T(67)+.1, 680, 1000, 1, 90); confetti(d, t, T(75), 700, 1000, 2, 100)
    return light
E.setup(SC, world, [T(i) for i in (1, 4, 11, 16, 23, 28, 30, 39, 42, 44, 50, 58, 63, 70, 73)], [T(11), T(67)])
if __name__ == "__main__": E.main()
