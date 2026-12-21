import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["Your|s price|h is|s not|s", "too|b high.|b", "Your|s value|h is|s", "too|g quiet.|i"],
 ["When|s a|s buyer|s says,|s", "too|b expensive,|b", "weak|i sellers|i", "drop|b the|s price.|h"],
 ["They|s lose|b the|s", "profit.|i", "Then|s they|s lose|b", "the|s respect.|i"],
 ["Do|s this|s", "INSTEAD.|B"],
 ["First,|s", "AGREE.|g", "It|s is|s a|s lot|h", "of|s money.|i"],
 ["Then|s ASK.|g", "Compared|h to|s", "what?|B"],
 ["Now|s show|s the|s", "cost|b of|s doing|s", "NOTHING.|B"],
 ["Every|s month|i", "they|s wait,|s the|s", "problem|h gets|s", "BIGGER.|b"],
 ["Suddenly,|i", "your|s price|h", "looks|s small.|g"],
 ["Discounts|b win|s", "a|s customer|s for|s a|s day.|i", "Value|g keeps|s", "them|s for|s years.|i"],
 ["So|s stop|b cutting.|i", "Start|s PROVING.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95,60,30)}
def price(d, x, y, s, col=RED, label="$5,000"):
    if s <= .02: return
    ln(d, [(x-175*s,y),(x-260*s,y-90*s)], (120,120,128), 7*s)
    poly(d, [(x-215*s,y),(x-130*s,y-100*s),(x+200*s,y-100*s),(x+200*s,y+100*s),(x-130*s,y+100*s)], col)
    ci(d, x-165*s, y, 20*s, (245,246,248)); txt(d, x+38*s, y, label, (78 if len(label)<7 else 62)*s, (255,255,255))
def scale(d, x, y, a, l, r, rcol, s=1):
    ln(d, [(x,y),(x,G-10)], DRK, 16); ln(d, [(x-90,G-8),(x+90,G-8)], DRK, 20)
    dx, dy = 190*math.cos(a), 190*math.sin(a)
    ln(d, [(x-dx,y-dy),(x+dx,y+dy)], DRK, 14); ci(d, x, y, 20, YEL)
    for px,py,lab,c in ((x-dx,y-dy,l,BLU),(x+dx,y+dy,r,rcol)):
        ln(d, [(px,py),(px-70,py+130)], GRYC, 4); ln(d, [(px,py),(px+70,py+130)], GRYC, 4)
        d.chord(S2(px-95,py+85,px+95,py+180), 0, 180, fill=DRK)
        if lab: tag(d, px, py+100, lab, c, size=34)
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; X=230; Y=G; me=True; light=False
    if si == 0:
        s=pop(t,.05)*(1-ease((t-T(6)+.15)/.3))
        price(d, 700, 1160, 1.0*s)
        if t < T(6)-.1: P["aR"]=75; P["look"]=6; P["mood"]="neutral" if t>T(3) else "happy"
        else:
            P["aR"]=100; P["look"]=6; P["mood"]="sad" if t>T(9) else "neutral"
            u=pop(t,T(6)); rr(d, 430,1140-34*u,452,1140+34*u,6,DRK)
            poly(d,[(450,1110),(540*u+450*(1-u),1070),(540*u+450*(1-u),1210),(450,1170)],BLU)
            for k in range(3):
                q=((t*1.2+k/3)%1); ci(d, 580+q*70, 1140, 5, (170,180,195))
            txt(d, 730, 1140, "value", 46*pop(t,T(7)), GRYC); tag(d,730,1230,"(nobody heard it)",GRYC,sc=pop(t,T(10)),size=30)
    elif si == 1:
        B=dict(BUY,aL=25,aR=25,mood="neutral",look=-6); draw_char(d, 850, G, B)
        if t<T(19): bubble(d, 730, 930, "Too expensive!", pop(t,T(15)), (850,1010), size=48)
        if t>T(17): 
            P["mood"]="neutral" if t<T(19) else "sad"
            v=int(lerp(5000,2000,ease((t-T(19))/.9)))//100*100
            price(d, 560, lerp(1060,1300,ease((t-T(19))/.9)), .72*pop(t,T(17)), RED, f"${v:,}")
    elif si == 2:
        for x,w,c,n in ((560,25,GRN,"PROFIT"),(850,30,BLU,"RESPECT")):
            h=lerp(520,70,ease((t-T(w)+.1)/.6))*min(1,pop(t,t0)); rr(d,x-115,G-h,x+115,G,14,c); txt(d,x,G-35,n,40,(255,255,255))
            if t>T(w)+.3: poly(d,[(x-45,G-190),(x+45,G-190),(x,G-110)],RED); ln(d,[(x,G-300),(x,G-200)],RED,26)
        P["mood"]="neutral" if t<T(25) else "sad"; P["look"]=6; P["aL"]=P["aR"]=10
    elif si == 3:
        X=540; dimmer(d, ease((t-t0)/.25)*.6); light=True
        poly(d, [(470,820),(610,820),(800,G+10),(280,G+10)], (255,230,120,80)); P["aR"]=130
    elif si == 4:
        B=dict(BUY,aL=25,aR=25,look=-6,mood="neutral" if t<T(41) else "happy"); draw_char(d, 840, G, B)
        bubble(d, 420, 900, "You're right. It's a\nlot of money.", pop(t,T(35)), (270,1010), size=46)
        P["jump"]=abs(math.sin((t-T(35))*9))*14 if T(35)<t<T(35)+.7 else 0
        if t>T(41): tag(d, 840, 960, "FINALLY HEARD", GRN, sc=pop(t,T(41)), size=32)
    elif si in (5,6):
        P["aR"]=80; P["look"]=6
        a = math.sin(t*2.2)*.06 if si==5 else lerp(0,.42,ease((t-T(50))/.5))+math.sin(t*3)*.015
        scale(d, 720, 1050, a, "PRICE", "?" if si==5 else ("NOTHING" if t>T(50) else "?"), DRK if si==5 or t<T(50) else RED)
        if si==6 and t>T(53): P["aL"]=P["aR"]=150
    elif si == 7:
        u=ease((t-T(55))/(T(61)+.4-T(55))); r=lerp(70,290,u); x=720
        ci(d,x,G-r,r,RED,(140,34,30),9)
        a=t*1.5
        for k in range(3):
            q=a+k*2.1; ci(d,x+math.cos(q)*r*.72,G-r+math.sin(q)*r*.72,r*.08,(140,34,30))
        txt(d,x,G-r,"PROBLEM",r*.3,(255,255,255)); tag(d,200,960,f"MONTH {1+int(u*5.2)}",DRK,sc=pop(t,T(55)),size=44)
        P["mood"]="neutral" if t<T(60) else "sad"; P["look"]=6; X=lerp(260,200,u)
    elif si == 8:
        r=290; ci(d,740,G-r,r,RED,(140,34,30),9); txt(d,740,G-r,"PROBLEM",87,(255,255,255))
        s=lerp(.9,.3,ease((t-T(64))/.6)); 
        price(d, 290, 950, s*pop(t,t0), GRN)
        P["aR"]=25; P["aL"]=25
        if t>T(66): P["aL"]=P["aR"]=150
    elif si == 9:
        if t<T(74)-.1:
            bx,sw=walk(t,T(71),T(73)+.4,700,1250); draw_char(d,bx,G,dict(BUY,aL=25,aR=25,swing=sw))
            price(d, 520, 960, .6*pop(t,T(67)), RED, "50% OFF"); P["mood"]="happy" if t<T(73) else "sad"
        else:
            for k in range(3):
                s=pop(t,T(74)+.15*k); c=(ORANGE,E.BLUE,((150,80,180),(120,60,150)))[k]
                if s>.05: draw_char(d,500+k*200,G,dict(aL=25,aR=25+(110 if t>T(78) else 0),col=c,hair=((95,60,30),(40,40,44),(150,100,40))[k]),1.1*min(1.05,s))
                tag(d,500+k*200,1080,f"YEAR {k+1}",GRN,sc=pop(t,T(76)+.35*k),size=34)
            if t>T(78): P["aL"]=150
    elif si == 10:
        if t<T(82)-.1:
            price(d, 690, 1180, .9*pop(t,t0), GRYC, "50% OFF"); cross(d,690,1180,150,(t-T(81))/.4,w=22); P["mood"]="neutral"; P["look"]=6
        else:
            for k in range(4):
                h=(150+k*130)*min(1.06,pop(t,T(82)+.12*k,.4)); rr(d,440+k*140,G-h,555+k*140,G,12,GRN)
            tag(d,560,900,"RESULTS",DRK,sc=pop(t,T(83)),size=50)
            P["aL"]=P["aR"]=150; P["jump"]=abs(math.sin((t-T(82))*7))*30
    elif si == 11: X=540; P["aR"]=140+25*math.sin((t-t0)*8)
    draw_char(d, X, Y, P)
    confetti(d,t,T(66)+.1,290,950,1,70); confetti(d,t,T(83)+.1,700,950,2,110); confetti(d,t,T(87),540,1000,3,110)
    return light
E.setup(SC, world, [T(i) for i in (1,7,10,15,19,25,30,35,41,50,55,64,67,71,74,81,82)], [T(53), T(66), T(83)])
if __name__ == "__main__": E.main()
