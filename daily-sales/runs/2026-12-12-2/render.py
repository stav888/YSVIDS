import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["Your|s next|s customer|h", "is|s HIDING|b", "inside|s your|s last|s one.|i"],
 ["Most|s sellers|s close|g the|s deal,|s", "say|s thanks,|i and|s", "DISAPPEAR.|b"],
 ["Big|b mistake.|b"],
 ["A|s happy|g buyer|h is|s the", "warmest|b lead|h", "you|s will|s ever|s get.|i"],
 ["So|s right|s after|s the|s sale,|s", "ask|g one|s question.|i"],
 ["Who|h else|h do|s you|s know", "who|s needs|s THIS?|B"],
 ["Then|s ask|s for|s", "THREE|g names.|h", "Not|b one.|s", "THREE.|g"],
 ["Call|g them|s today,|h", "while|s the|s trust|h", "is|s HOT.|b"],
 ["One|s customer|h", "becomes|s THREE.|g", "Three|s become|s NINE.|g"],
 ["Cold|b calls|s are|s hard.|i", "Warm|g names|s are|s easy.|i"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95,60,30)}
CC = [ORANGE, E.BLUE, ((150,80,180),(120,60,150)), GREY]
HH = [(95,60,30), (40,40,44), (150,100,40), (60,40,30)]
def card(d, x, y, s, name):
    if s <= .02: return
    rr(d, x-150*s, y-50*s, x+150*s, y+50*s, 14*s, (255,255,255), DRK, 5*s)
    ci(d, x-105*s, y, 28*s, YEL); txt(d, x+25*s, y, name, 38*s, DRK)
def flame(d, x, y, s, t):
    if s <= .02: return
    f = 1 + .08*math.sin(t*14)
    poly(d, [(x-70*s, y), (x-80*s, y-110*s*f), (x-30*s, y-80*s), (x, y-190*s*f), (x+30*s, y-80*s), (x+80*s, y-120*s*f), (x+70*s, y)], (232,110,40))
    poly(d, [(x-35*s, y), (x-30*s, y-60*s), (x, y-110*s*f), (x+30*s, y-60*s), (x+35*s, y)], YEL)
def ice(d, x, y, s):
    if s <= .02: return
    rr(d, x-110*s, y-200*s, x+110*s, y, 20*s, (186,220,244), (140,190,225), 6*s)
    ln(d, [(x-60*s, y-160*s), (x-20*s, y-120*s)], (255,255,255), 8*s)
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; X=260; light=False
    B = dict(BUY, aL=25, aR=25, look=-6, mood="happy")
    if si == 0:
        draw_char(d, 800, G, dict(B, aR=25))
        if t > T(4):
            u = ease((t - T(4))/.5); s = .75
            draw_char(d, lerp(800, 930, u), G, dict(col=CC[1], hair=HH[1], look=-6, mood="happy"), 1.4*s)
            draw_char(d, 800, G, dict(B, aR=25))
            tag(d, 820, 960, "NEXT CUSTOMER", GRN, sc=pop(t, T(5)), size=30)
        P["look"] = 6; P["mood"] = "neutral" if t < T(4) else "happy"
    elif si == 1:
        if t < T(16):
            draw_char(d, 700, G, dict(B, aL=25, aR=25))
            P["aR"] = 70 if t > T(11) else 25; X = 470
            if t > T(11): tag(d, 590, 1000, "DEAL", GRN, sc=pop(t, T(11)), size=40)
            if t > T(14): bubble(d, 470, 860, "Thanks!", pop(t, T(14)), (470, 960), size=44)
        else:
            draw_char(d, 700, G, dict(B, mood="neutral", look=-6))
            X, sw = walk(t, T(16), T(17)+.6, 470, -150); P["swing"] = sw; P["look"] = -6
    elif si == 2:
        draw_char(d, 700, G, dict(B, mood="sad", look=-6)); X = -300
        cross(d, 540, 1150, 170, (t - t0)/.5, w=26)
    elif si == 3:
        draw_char(d, 700, G, dict(B, aL=150, aR=150, jump=abs(math.sin((t - t0)*6))*14))
        flame(d, 920, G, pop(t, T(25)), t)
        if t > T(26): tag(d, 920, 1080, "WARM LEAD", RED, sc=pop(t, T(26)), size=36)
        P["look"] = 6; P["mood"] = "happy"
    elif si == 4:
        draw_char(d, 760, G, dict(B, look=-6)); P["look"] = 6
        if t > T(36): tag(d, 500, 1000, "1 QUESTION", BLU, sc=pop(t, T(36)), size=40)
    elif si == 5:
        draw_char(d, 760, G, dict(B, look=-6, mood="neutral" if t < T(46) else "happy")); P["look"] = 6; P["aR"] = 70
        bubble(d, 420, 950, "Who else needs this?", pop(t, T(39)), (290, 1030), size=42)
        if t > T(46): bubble(d, 790, 790, "Oh! My friend...", pop(t, T(46)), (790, 1000), size=40, thought=True)
    elif si == 6:
        draw_char(d, 880, G, dict(B, aR=70, look=-6)); P["look"] = 6
        for k, n in enumerate(("Mike", "Sara", "Dan")):
            if k == 0 or t > T(54): card(d, 540, 1010 + k*130, pop(t, T(50) if k == 0 else T(54)+.15*(k-1)), n)
        if T(52) < t < T(54): tag(d, 760, 1010, "ONLY 1?", RED, sc=pop(t, T(52)), size=30)
    elif si == 7:
        P["phone"] = True; P["aR"] = 150; P["look"] = 6
        phone(d, 700, G - 30, .62)
        for k in range(3):
            r = 60 + ((t*1.4 + k/3) % 1)*110
            d.arc(S2(700-r, 1050-r, 700+r, 1050+r), 300, 360, fill=GRN, width=8*S)
        txt(d, 700, 1250, "CALLING", 28, GRN)
        if t > T(62): flame(d, 920, G, .8*pop(t, T(62)), t); tag(d, 920, 1110, "TRUST", RED, sc=pop(t, T(62)), size=32)
    elif si == 8:
        X = 540
        n = 1 if t < T(66) else (3 if t < T(69) else 9)
        if n == 1: P["aR"] = 25
        else:
            X = -400
            for k in range(3):
                s = pop(t, T(66)+.12*k)
                if n == 3 and s > .05: draw_char(d, 300 + k*240, G, dict(col=CC[k], hair=HH[k], mood="happy"), 1.4*min(1.05, s))
            if n == 9:
                for k in range(5, 9):
                    s = pop(t, T(69)+.06*k)
                    if s > .05: draw_char(d, 250 + (k-5)*195, G - 70, dict(col=CC[k % 4], hair=HH[k % 4], mood="happy", aL=140, aR=140), .7*min(1.05, s))
                for k in range(5):
                    s = pop(t, T(69)+.06*k)
                    if s > .05: draw_char(d, 150 + k*195, G, dict(col=CC[k % 4], hair=HH[k % 4], mood="happy", aL=140, aR=140), .85*min(1.05, s))
        if n > 1: tag(d, 540, 900 if n == 3 else 860, f"x{n}", GRN, sc=pop(t, T(66) if n == 3 else T(69)), size=60)
    elif si == 9:
        X = 540
        ice(d, 230, G, pop(t, T(70))); flame(d, 850, G, pop(t, T(74)), t)
        P["mood"] = "sad" if t < T(74) else "happy"; P["look"] = -6 if t < T(74) else 6
        if t > T(74): P["aR"] = 70
    elif si == 10: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8)
    if X > -200: draw_char(d, X, G, P)
    confetti(d, t, T(69)+.1, 540, 1000, 1, 100)
    return light
E.setup(SC, world, [T(i) for i in (4, 11, 14, 25, 36, 39, 46, 50, 54, 62, 66, 70, 74)], [T(18), T(69)])
if __name__ == "__main__": E.main()
