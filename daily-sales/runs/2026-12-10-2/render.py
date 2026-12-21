import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E

SC = [
 ["The|s most|s expensive|b", "words|s in|s sales?|i", "Let|s me|s think|h", "about|s it.|h"],
 ["Most|s sellers|h say,|s", "sure,|i no|i problem.|i", "And|s the|s buyer|s", "disappears.|b"],
 ["They|s are|s not|b thinking.|s", "They|s are|s hiding|b", "a|s question.|i", "So|s find|g it.|g"],
 ["Step|s one.|s", "AGREE.|g", "Say,|s that|i makes|i", "sense.|i"],
 ["Step|s two.|s ASK.|g", "What|s is|s holding|h", "you|s back?|i", "The|s price?|b The|s timing?|b", "Or|s me?|b"],
 ["Step|s three.|s", "STAY|g QUIET.|g", "Let|s them|s talk.|i"],
 ["Now|s you|s can|s solve|g", "the|s real|b", "problem.|i"],
 ["And|s then,|s", "ask|g for|s the|s sale|h", "again.|i"],
 ["A|s maybe|i pays|s", "nothing.|b", "A|s clear|i answer|i", "pays|s the|s bills.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND; MX, BX = 230, 740
BUY = {"col": ORANGE, "hair": (95,60,30)}
def steps(d, n, t, t0):
    for k in range(1,4):
        x = 690+(k-1)*130; on = k <= n
        if k < 3: ln(d, [(x,300),(x+130,300)], GRN if k < n else (205,208,214), 10)
    for k in range(1,4):
        x = 690+(k-1)*130; on = k <= n
        r = 40*(1+.25*(1-ease((t-t0)/.3)) if k == n else 1)
        ci(d, x, 300, r, GRN if on else (205,208,214)); txt(d, x, 300, str(k), 52, (255,255,255))
def box(d, x, sc, opened=0):
    if sc <= .02: return
    w=125*sc; h=220*sc
    rr(d, x-w, G-h, x+w, G, 14, (120,72,150) if not opened else GRN)
    if opened: 
        poly(d, [(x-w,G-h),(x+w,G-h),(x+w+60*opened,G-h-70*opened),(x-w+60*opened,G-h-70*opened)], (24,104,58))
    else: rr(d, x-w-12, G-h-30*sc, x+w+12, G-h+26*sc, 10, (96,54,124))
    txt(d, x, G-h/2+10, "SOLVED" if opened else "?", (50 if opened else 120)*sc, (255,255,255))
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; B = dict(BUY, aL=25, aR=25); bx = BX; buyer = True; light=False; mx = MX; J=0
    if si == 0:
        bubble(d, 620, 880, "Let me think\nabout it...", pop(t, T(6)), (735,1000), size=50, thought=True)
        B["mood"]="neutral"; B["look"]=-6
        if t > T(9): P["mood"]="sad"; P["aL"]=P["aR"]=8
        if t < T(6): tag(d, 240, 920, "$ $ $", RED, sc=pop(t,T(2)), size=50)
    elif si == 1:
        if t < T(18): bubble(d, 350, 900, "Sure,\nno problem!", pop(t, T(14)), (250,1000), size=48)
        B["mood"]="neutral"; bx, B["swing"] = walk(t, T(18), T(20)+.5, BX, 1250)
        P["aR"] = 25+90*ease((t-T(14))/.3)*(1-ease((t-T(17))/.3))
        if t > T(20): P["mood"]="sad"; P["aR"]=P["aL"]=8; tag(d, 720, 1200, "GONE", GRYC, sc=pop(t,T(20)+.4), size=60)
    elif si == 2:
        bx, B["swing"] = walk(t, t0, t0+.7, 1250, 850); B["mood"]="neutral"; B["aL"]=10; B["look"]=-7
        box(d, 560, pop(t, T(27)))
        mx, P["swing"] = walk(t, T(30), T(32), 170, 290); 
        a = ease((t-T(27))/.4)*.55*(1-ease((t-T(30))/.3)); dimmer(d, a); light = a > .25
        if a > .05: box(d, 560, pop(t, T(27)))
        if t > T(31):
            s = pop(t, T(31)); hx, hy = 560, G-110
            ln(d, [(hx-100*s,hy+100*s),(hx-190*s,hy+190*s)], (110,70,40), 26); ci(d, hx, hy, 145*s, (200,230,255,70), DRK, 14)
            P["aR"]=70
    elif si == 3:
        steps(d, 1, t, t0); bubble(d, 360, 930, "That makes sense.", pop(t, T(36)), (250,1010), size=42)
        B["mood"]="neutral" if t < T(39) else "happy"; P["jump"]=abs(math.sin((t-T(35))*9))*14 if T(35)<t<T(36) else 0
    elif si == 4:
        steps(d, 2, t, t0); B["mood"]="neutral"; P["aR"]=80
        for i,(s,c,x,y) in enumerate((("PRICE?",RED,690,965),("TIMING?",YEL,480,1120),("ME?",BLU,480,1240))):
            tag(d, x if i else 740, y, s, c, sc=pop(t, T((49,51,53)[i])), size=48)
    elif si == 5:
        steps(d, 3, t, t0); P["mood"]="neutral"; P["look"]=6
        if T(56) <= t < T(58):
            tag(d, 230, 960, "SHHH", DRK, sc=pop(t, T(56)), size=44)
        B["aL"]=60+math.sin(t*10)*15 if t > T(58) else 25
        bubble(d, 650, 930, "Honestly? It's the price.", pop(t, T(58)), (745,1010), size=38)
    elif si == 6:
        o = ease((t-T(64))/.4); box(d, 490, 1, o); P["aR"] = lerp(25, 75, ease((t-T(63))/.3))
        B["mood"]="neutral" if t < T(67) else "happy"; bx = 800
        tag(d, 490, 1080, "PRICE", RED, sc=pop(t,T(66))*(1-ease((t-T(67)-.2)/.3)), size=48)
    elif si == 7:
        s = pop(t, T(70)); rr(d, 485-100*s, 1180-140*s, 485+100*s, 1180+140*s, 12, (255,255,255), (200,203,210), 4)
        if s > .9:
            for k in range(4): ln(d, [(415,1080+k*36),(415+140-(k%2)*40,1080+k*36)], (200,203,210), 8)
            u = ease((t-T(73))/.5)
            pts=[(415+i*6, 1270+math.sin(i*1.1)*16) for i in range(int(24*u)+1)]
            if u > 0: ln(d, pts, BLU, 6)
        bubble(d, 360, 930, "Ready to start?", pop(t, T(70)), (270,1010), size=44)
        P["aR"]=80; B["aL"]=80 if t > T(73) else 25
    elif si == 8:
        if t < T(79):
            buyer=False; P["mood"]="sad" if t > T(78) else "neutral"; mx=300
            rr(d, 560,1040,900,1340,40,(255,255,255),(205,208,214),4); txt(d,730,1120,"MAYBE",64,GRYC)
            txt(d,730,1240,"$0",110*pop(t,T(78)),RED)
        else:
            rr(d, 350,860,730,1000,40,GRN); txt(d,540,930,"YES = $$$",64*min(1,pop(t,T(79))),(255,255,255))
            mx=320; bx=750; 
            if t > T(82)-.1:
                for Q in (P,B): Q["aL"]=Q["aR"]=155
                P["jump"]=abs(math.sin((t-T(82))*7))*35; B["jump"]=abs(math.sin((t-T(82))*7+.8))*35
    elif si == 9:
        buyer=False; mx=540; P["aR"]=140+25*math.sin((t-t0)*8)
    if buyer: draw_char(d, bx, G, B)
    draw_char(d, mx, G, P)
    confetti(d, t, T(84), 540, 1000, 2, 120); confetti(d, t, T(88), 540, 1000, 3, 110)
    return light
E.setup(SC, world, [T(i) for i in (2,6,14,27,31,33,36,40,49,51,53,54,56,58,66,70,78)], [T(64), T(84)])
if __name__ == "__main__": E.main()
