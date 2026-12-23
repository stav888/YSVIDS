import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E

SC = [
 ["Your|s lead|h just|s", "went|s cold.|b", "And|s you|s were|s still|s", "writing|s the|s perfect|i", "reply.|i"],
 ["A|s buyer|h asks|s", "a|s question.|i", "You|s wait|s an|s hour.|b"],
 ["Your|s competitor|h", "waits|s one|s minute.|g", "Guess|s who|s", "gets|s the|s sale?|b"],
 ["Speed|g beats|s", "polish.|i", "Every|s time.|b"],
 ["So|s here|s is|s", "THE|h RULE.|B"],
 ["New|s lead?|i", "Call|g in|s", "FIVE|B minutes.|s"],
 ["No|s answer?|i", "Text|g right|s now.|h"],
 ["Still|s nothing?|i", "Call|s again|g", "today.|h"],
 ["Because|s interest|i", "is|s like|s ice.|h", "It|s starts|s melting|h", "the|s second|s they|s ask.|i"],
 ["Be|s fast.|g", "Be|s first.|g", "Be|s impossible|b", "to|s ignore.|i"],
 ["The|s slow|b seller|s", "gets|s excuses.|i", "The|s fast|g seller|s", "gets|s PAID.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
def card(d, y, n, s, sc, col):
    if sc <= .02: return
    rr(d, 660-280*sc, y-58*sc, 660+280*sc, y+58*sc, 26, (255,255,255), col, 6)
    ci(d, 660-222*sc, y, 38*sc, col); txt(d, 660-222*sc, y, str(n), 44*sc, (255,255,255))
    txt(d, 660+40*sc, y, s, 48*sc, (40,40,45))
def world(d, t, si, t0):
    P = {"aL":25, "aR":25}; X = 240; Y = G; me = True
    if si in (0, 1):
        cold = ease((t-T(4))/.6) if si == 0 else 0
        sc = pop(t, 0.05) if si == 0 else 1
        phone(d, 730, G, sc, cold)
        if si == 0:
            if sc > .9:
                bubble(d, 730, 1090, "How much\nis it?", pop(t, T(1)), (640,1180), fill=(226,236,255), size=40)
                for k in range(3): ci(d, 690+k*40, 1330+math.sin(t*8-k)*8*(1-cold), 13, (150,160,175))
            P["aR"] = 75+math.sin(t*14)*12; P["mood"] = "happy" if t < T(4) else "sad"
            if t > T(9): P["mood"] = "neutral"; P["aL"] = 70+math.sin(t*16)*14
        else:
            bubble(d, 730, 1090, "Hello?\nAny update?", pop(t, T(15)), (640,1180), fill=(226,236,255), size=38)
            clock(d, 240, 880, 100, 360*ease((t-T(18))/(T(21)+.5-T(18))), pop(t, T(18)))
            P["mood"] = "neutral"; P["look"] = 6
            if t > T(21): tag(d, 730, 1330, "SEEN 1 HOUR AGO", GRYC, sc=pop(t, T(21)), size=26)
    elif si == 2:
        flag(d, 930, G, 560, "THE SALE", GRN, pop(t, t0), t, size=48)
        x, sw = walk(t, T(22), T(26)+.3, -120, 640)
        P["mood"] = "neutral" if t < T(26) else "sad"; X = 240
        if t > T(27): P["aL"]=P["aR"]=8
        draw_char(d, X, G, P); me = False
        P2 = {"aL":60 if sw else 25,"aR":60 if sw else 25,"swing":sw*1.5,"col":BLUE,"hair":(150,100,40)}
        if t > T(26)+.3: P2["aL"]=P2["aR"]=155; P2["jump"]=abs(math.sin((t-T(26))*7))*30
        draw_char(d, x, G, P2)
        if sw:
            for k in range(4): ln(d, [(x-110-k*14, 1180+k*70), (x-230-k*14, 1180+k*70)], (180,188,200), 8)
        else: clock(d, 540, 870, 80, 6, pop(t, T(25)) )
    elif si == 3:
        X = 300; P["swing"]=math.sin(t*18)*34; P["aL"]=P["aR"]=55+math.sin(t*18)*20; P["jump"]=abs(math.sin(t*18))*14
        for k in range(4): ln(d, [(170-k*12, 1130+k*80), (40-k*12+((t*400+k*60)%80), 1130+k*80)], (180,188,200), 9)
        s = pop(t, T(32))
        poly(d, [(700+a*s, 1100+b*s) for a,b in ((30,-200),(-110,40),(-10,40),(-50,210),(120,-40),(15,-40),(80,-200))], (245,190,40))
        tag(d, 700, 1400, "PERFECT REPLY", GRYC, sc=pop(t, T(34)), size=44)
        if t > T(34)+.3: ln(d, [(520,1400),(lerp(520,880,ease((t-T(34)-.3)/.2)),1400)], (200,40,40), 11)
    elif si == 4:
        P["aR"] = lerp(25,120,ease((t-t0)/.3)); clock(d, 700, 1180, 190, 30*(t-t0)*4, pop(t, t0+.1))
    elif si in (5,6,7):
        P["phone"] = True; P["aR"] = 160; X = 190
        if si == 6: P["aR"] = 45+math.sin(t*14)*6; P["look"]=8
        if si == 5 and t < T(44): P["phone"]=False; P["aR"]=25
        card(d, 1000, 1, "CALL", pop(t, T(44)) if si==5 else 1, GRN)
        card(d, 1150, 2, "TEXT", pop(t, T(50)) if si==6 else (si>6), BLU)
        card(d, 1300, 3, "CALL AGAIN", pop(t, T(55)) if si==7 else 0, YEL)
        if si == 5:
            bubble(d, 700, 820, "NEW LEAD!", pop(t, T(42)), (760,900), fill=RED, fg=(255,255,255), size=46)
    elif si == 8:
        m = ease((t-T(64))/(T(69)-T(64)))
        s = pop(t, T(62)-.1)
        if s > .02:
            w = 190*s*(1-.45*m); h = 330*s*(1-.72*m)
            if m > 0: d.ellipse(S2(690-250*m, G-16*m, 690+250*m, G+34*m), fill=(150,205,240))
            rr(d, 690-w, G-h, 690+w, G, 30, (170,215,245), (120,180,225), 6)
            poly(d, [(690-w+30, G-h+30),(690-w+80*(1-m)+30,G-h+30),(690-w+30,G-h+120*(1-m)+30)], (225,243,255))
            txt(d, 690, G-h/2, "INTEREST", 54*(1-.45*m)*s, (40,90,150))
            for k in range(5):
                if m > 0.05:
                    ph = (t*1.4+k*.37)%1; ci(d, 690-w+20+k*(2*w-40)/4, G-h+h*ph, 9, (110,180,230))
        u = pop(t, T(63))
        if u > 0:
            for k in range(8):
                a = k*math.pi/4+t; ln(d, [(690+math.cos(a)*95,960+math.sin(a)*95),(690+math.cos(a)*130,960+math.sin(a)*130)], (245,180,40), 11)
            ci(d, 690, 960, 72*u, (250,200,60))
        P["mood"] = "neutral" if t < T(65) else "sad"; P["look"]=6
        if t > T(65): P["aL"]=P["aR"]=8
    elif si == 9:
        h1 = 220*pop(t, t0)
        for x0,x1,h,n,c in ((190,410,.5,"2",(190,196,206)),(670,890,.35,"3",(205,150,100)),(410,670,1,"1",(240,190,50))):
            rr(d, x0, G-h1*h, x1, G, 10, c); txt(d, (x0+x1)/2, G-h1*h/2, n, 70*h+20, (255,255,255))
        u = ease((t-T(70))/.7); X = lerp(160, 540, u); Y = G - 220*u - math.sin(u*math.pi)*120
        if t > T(73): P["aL"]=P["aR"]=155; P["mood"]="happy"
        if t > T(75): P["jump"]=abs(math.sin((t-T(75))*7))*40
    elif si == 10:
        ps = {"col":GREY,"mood":"sad","aL":8,"aR":8}
        draw_char(d, 270, G, ps)
        tag(d, 270, 930, "EXCUSES", GRYC, sc=pop(t, T(82)), size=44)
        X = 740; P = {"aL":25,"aR":25}
        if t < T(83): X, P["swing"] = walk(t, T(83)-.6, T(83), 1250, 740)
        if t > T(85): 
            P["aL"]=P["aR"]=158; P["jump"]=abs(math.sin((t-T(85))*7))*35
        tag(d, 740, 880, "$ PAID $", GRN, sc=pop(t, T(87)), size=56)
        if t > T(86):
            for k in range(9):
                yy = 820+((t-T(86))*600-k*110); 
                if 820 < yy < G-30: coin(d, 560+(k*83)%400, yy, 30)
    if si == 11: X = 540; P["aR"]=140+25*math.sin((t-t0)*8)
    if me: draw_char(d, X, Y, P)
    confetti(d, t, T(87)+.05, 740, 1000, 2, 110); confetti(d, t, T(91), 540, 1000, 3, 110)
E.setup(SC, world, [T(i) for i in (1,15,18,25,34,42,44,50,55,62,63,82)], [T(31), T(87)])
if __name__ == "__main__": E.main()
