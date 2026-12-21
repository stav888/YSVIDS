import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E

SC = [
 ["Skipping|s coffee|b", "will|s not|s make|s", "you|s rich.|g"],
 ["You|s cut|b the|s coffee.|i", "You|s cut|b the|s lunch.|i", "You|s cut|b the|s fun.|i"],
 ["And|s your|s bank|h", "account|h barely|b", "moved.|i"],
 ["Here|s is|s", "the|s TRUTH.|B"],
 ["Cutting|b has|s", "a|s floor.|i", "Earning|g has|s", "no|s ceiling.|i"],
 ["So|s play|s", "OFFENSE.|g"],
 ["Make|s one|s more|s call.|g", "Pitch|s one|s more|s", "client.|g", "Raise|s one|s price.|g"],
 ["Then|s build|s a|s", "second|g income|s", "stream.|i", "And|s a|s third.|g"],
 ["Keep|s your|s costs|s low,|b", "but|s make|s your|s", "income|i huge.|g"],
 ["You|s can't|s shrink|b", "your|s way|s to|s wealth.|i", "You|s have|s to|s grow|g it.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
def cup(d, x, y, s):
    if s <= .02: return
    poly(d, [(x-60*s,y-70*s),(x+60*s,y-70*s),(x+44*s,y+90*s),(x-44*s,y+90*s)], (222,214,202))
    poly(d, [(x-55*s,y-20*s),(x+55*s,y-20*s),(x+49*s,y+45*s),(x-49*s,y+45*s)], (150,98,60))
    rr(d, x-70*s, y-92*s, x+70*s, y-64*s, 8*s, (90,58,38))
def burger(d, x, y, s):
    if s <= .02: return
    d.pieslice(S2(x-85*s,y-85*s,x+85*s,y+65*s),180,360,fill=(226,160,80))
    rr(d,x-92*s,y-12*s,x+92*s,y+12*s,10*s,(90,170,70)); rr(d,x-84*s,y+10*s,x+84*s,y+44*s,14*s,(110,64,40)); rr(d,x-84*s,y+46*s,x+84*s,y+82*s,18*s,(226,160,80))
def pad(d, x, y, s):
    if s <= .02: return
    rr(d,x-95*s,y-50*s,x+95*s,y+50*s,48*s,(70,76,96)); ci(d,x-62*s,y+38*s,34*s,(70,76,96)); ci(d,x+62*s,y+38*s,34*s,(70,76,96))
    rr(d,x-72*s,y-10*s,x-24*s,y+6*s,2,(255,255,255)); rr(d,x-56*s,y-26*s,x-40*s,y+22*s,2,(255,255,255))
    ci(d,x+36*s,y+6*s,11*s,(230,80,70)); ci(d,x+62*s,y-14*s,11*s,(80,200,120))
def bar(d, x, w, h, col, s="", top=True):
    if h < 2: return
    rr(d, x-w, G-h, x+w, G, 12, col)
    if s and h > 60: txt(d, x, G-h/2, s, 36, (255,255,255))
def world(d, t, si, t0):
    P={"aL":25,"aR":25}; X=230; Y=G; sc=1.4; light=False
    if si == 0:
        cup(d, 680, 1230, 1.9*pop(t, T(1)-.1)); 
        if t > T(3): cross(d, 680, 1240, 150, (t-T(3))/.4, w=22)
        P["aR"]=70; P["look"]=6
        if t > T(3): P["mood"]="neutral"; P["aR"]=25
    elif si == 1:
        for i,(f,w) in enumerate(((cup,10),(burger,14),(pad,18))):
            y=970+i*190; f(d, 700, y, pop(t, t0+.05+i*.08))
            cross(d, 700, y, 80, (t-T(w)-.1)/.3, w=18)
        P["mood"]="happy" if t < T(14) else "neutral" if t < T(18) else "sad"
        P["aR"]=70+20*math.sin(t*12) if t < T(18) else 10
    elif si == 2:
        s=min(1.05,pop(t,t0)); rr(d, 700-240*s, 1210-190*s, 700+240*s, 1210+190*s, 34, (255,255,255), (205,208,214), 5)
        if s > .9:
            txt(d,700,1100,"BANK ACCOUNT",36,GRYC)
            v = int(lerp(1000,1012,ease((t-T(23))/.7))); txt(d,700,1200,f"${v:,}",92,DRK)
            if t > T(23): txt(d,700,1310,"+$12",50*min(1,pop(t,T(24))),RED)
        P["mood"]="sad" if t>T(23) else "neutral"; P["look"]=6; P["aL"]=P["aR"]=10
    elif si == 3:
        X=540; a=ease((t-t0)/.25)*.6; dimmer(d,a); light=True
        poly(d, [(470,820),(610,820),(800,G+10),(280,G+10)], (255,230,120,80)); P["aR"]=130
    elif si == 4:
        X=200
        u=ease((t-T(29))/(T(32)-T(29))); h=lerp(420,130,u)
        if t > T(32): h=130+abs(math.sin((t-T(32))*14))*14*max(0,1-(t-T(32))*2.5)
        bar(d, 480, 80, h, RED, "COSTS")
        ln(d,[(380,G),(580,G)],DRK,12)
        tag(d,480,G+60,"FLOOR",DRK,sc=pop(t,T(32)),size=38)
        if t > T(33)-.1:
            g=ease((t-T(33))/(T(36)+.3-T(33))); bar(d,760,80,80+600*g,GRN,"EARNINGS" if False else "EARN")
            y=1100
            if g < .52: ln(d,[(630,y),(890,y)],GRYC,12)
            else:
                k=clamp((t-T(34))*1.2)
                ln(d,[(620-60*k,y),(700-80*k,y+60*k)],GRYC,12); ln(d,[(820+60*k,y+70*k),(900+50*k,y)],GRYC,12)
            top=G-80-600*g; poly(d,[(680,top+6),(760,top-70),(840,top+6)],GRN)
        P["look"]=6; P["mood"]="neutral" if t<T(34) else "happy"
        if t > T(36): P["aL"]=P["aR"]=150
    elif si == 5:
        X=lerp(230,540,ease((t-t0)/.8)); P["swing"]=math.sin(t*18)*34; P["aL"]=P["aR"]=70+25*math.sin(t*18); P["jump"]=abs(math.sin(t*9))*20
        for k in range(4): ln(d,[(X-170-k*12,1130+k*80),(X-300-k*12,1130+k*80)],(180,188,200),9)
    elif si == 6:
        for x,h,i,s,w in ((430,170,43,"CALLS",43),(640,310,47,"CLIENTS",47),(850,450,50,"PRICE",50)):
            hh=h*min(1.08,pop(t,T(i)-.15,.4)); bar(d,x,95,hh,[BLU,YEL,GRN][(x-430)//210],s)
        Xs=[(T(40),190,G),(T(43)+.1,430,G-170),(T(47)+.1,640,G-310),(T(50)+.1,850,G-450)]
        for k in range(1,4):
            tt,xb,yb=Xs[k]; _,xa,ya=Xs[k-1]
            if t>=tt:
                u=ease((t-tt)/.4); X=lerp(xa,xb,u); Y=lerp(ya,yb,u)-math.sin(u*math.pi)*90
            elif k==1: X=190
        sc=1.05
        if t<T(47): P["phone"]=t>T(41); P["aR"]=155 if t>T(41) else 25
        if t>T(50)+.5: P["aL"]=P["aR"]=155
    elif si == 7:
        lv = .12 + .25*ease((t-T(54))/1.2)+.4*ease((t-T(59))/1.0)
        pipes=[(520,t0-1,BLU),(680,T(54),GRN),(840,T(59),YEL)]
        for x,tt,c in pipes:
            u=min(1,pop(t,tt)); 
            if u<=0: continue
            rr(d,x-45,880-40*(1-u),x+45,980,8,c); rr(d,x-58,960,x+58,1000,8,c)
            f=ease((t-tt-.15)/.3); rr(d,x-24+math.sin(t*12)*2,1000,x+24,1000+(G-1000-20)*f,6,(244,200,70))
            txt(d,x,922,str((x-520)//160+1),40,(255,255,255))
        rr(d,420,1180,940,G,24,(255,255,255,60),DRK,9)
        h=290*lv; rr(d,430,G-12-h,930,G-9,16,(240,190,50)); txt(d,680,G-8-h/2 if h>90 else G-40,"INCOME",54 if h>90 else 34,(120,80,0))
        P["look"]=6
        if t>T(59): P["aL"]=P["aR"]=150; P["jump"]=abs(math.sin((t-T(59))*7))*30
    elif si == 8:
        X=190
        hc=lerp(260,90,ease((t-T(61))/.8)); bar(d,480,90,hc,RED,"COSTS")
        u=ease((t-T(65))/(T(68)+.2-T(65))); hi=lerp(130,640,u); bar(d,770,130,hi,GRN); txt(d,770,G-70,"INCOME",46,(255,255,255))
        if u>.9: txt(d,770,G-hi/2,"$$$",100*min(1,pop(t,T(68))),(255,255,255))
        P["look"]=6
        if t>T(68): P["aL"]=P["aR"]=150
    elif si == 9:
        X=540
        if t<T(76): sc=lerp(1.4,.45,ease((t-T(71))/.8)); P["mood"]="neutral" if t<T(71) else "sad"; P["aL"]=P["aR"]=10
        else:
            u=clamp((t-T(79))/.5); sc=.45+(1.95-.45)*(back(u) if u>0 else 0); P["aL"]=P["aR"]=lerp(25,120,u)
    elif si == 10: X=540; P["aR"]=140+25*math.sin((t-t0)*8)
    draw_char(d, X, Y, P, sc)
    confetti(d,t,T(36)+.1,760,900,1,80); confetti(d,t,T(79)+.3,540,950,2,130); confetti(d,t,T(84),540,1000,3,110)
    return light
E.setup(SC, world, [T(i) for i in (1,3,10,14,18,23,32,43,47,50,54,59,61)], [T(36), T(68), T(79)+.2])
if __name__ == "__main__": E.main()
