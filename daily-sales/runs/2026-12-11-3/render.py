import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["Don't|b buy|s", "the|s car.|h"],
 ["Buy|g the|s thing|h", "that|s pays|g", "for|s the|s car.|i"],
 ["Most|s people|s get|s", "a|s raise,|g", "and|s spend|b it|s", "by|s Friday.|i"],
 ["New|s phone.|i", "New|s watch.|i", "New|s payments.|b"],
 ["They|s look|s rich.|g", "And|s feel|s broke.|b"],
 ["Wealthy|g people|s", "flip|B the|s order.|i"],
 ["First,|s they|s EARN.|g", "Then,|s they|s buy|s", "ASSETS.|g"],
 ["A|s business.|i", "A|s rental.|i", "Something|s that|s PAYS|g", "every|s month.|h"],
 ["Then|s the|s assets|g", "buy|s the|s toys.|i"],
 ["Same|s car.|h", "Different|g owner.|g"],
 ["So|s before|s you|s", "spend,|b ask|s", "ONE|B question.|i"],
 ["Does|s this|s pay|g me?|g", "Or|s do|s I|s", "pay|b it?|b"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
G = E.GROUND
def car(d, x, y, s, col=RED, t=0):
    if s<=.02: return
    poly(d,[(x-120*s,y-130*s),(x-70*s,y-215*s),(x+60*s,y-215*s),(x+140*s,y-130*s)],col)
    poly(d,[(x-95*s,y-132*s),(x-60*s,y-198*s),(x-10*s,y-198*s),(x-10*s,y-132*s)],(200,228,248)); poly(d,[(x+6*s,y-132*s),(x+6*s,y-198*s),(x+52*s,y-198*s),(x+108*s,y-132*s)],(200,228,248))
    rr(d,x-240*s,y-138*s,x+245*s,y-38*s,40*s,col); rr(d,x-240*s,y-76*s,x+245*s,y-38*s,20*s,tuple(int(c*.78) for c in col))
    ci(d,x+222*s,y-105*s,17*s,(255,230,130)); rr(d,x-244*s,y-118*s,x-222*s,y-92*s,4,(255,190,170))
    for k in (-140,140): ci(d,x+k*s,y-44*s,50*s,(36,38,44)); ci(d,x+k*s,y-44*s,24*s,(200,204,210))
def shop(d,x,y,s,label="SHOP"):
    if s<=.02: return
    rr(d,x-120*s,y-190*s,x+120*s,y,8,(250,238,214)); rr(d,x-30*s,y-110*s,x+30*s,y,4,(120,80,50)); rr(d,x-100*s,y-110*s,x-45*s,y-45*s,4,(190,222,245)); rr(d,x+45*s,y-110*s,x+100*s,y-45*s,4,(190,222,245))
    for k in range(6): rr(d,x-132*s+k*44*s,y-205*s,x-88*s+k*44*s,y-135*s,14*s,(BLU,(255,255,255))[k%2])
    rr(d,x-95*s,y-265*s,x+95*s,y-212*s,8,DRK); txt(d,x,y-238*s,label,32*s,(255,255,255))
def house(d,x,y,s):
    if s<=.02: return
    rr(d,x-110*s,y-150*s,x+110*s,y,4,(244,226,190)); poly(d,[(x-140*s,y-145*s),(x,y-265*s),(x+140*s,y-145*s)],(170,70,56))
    rr(d,x-28*s,y-95*s,x+28*s,y,4,(110,70,44))
    for k in (-72,72): rr(d,x+k*s-24*s,y-115*s,x+k*s+24*s,y-65*s,4,(190,222,245))
    tag(d,x,y-180*s,"RENT",GRN,sc=s,size=28)
def stack(d,x,y,n):
    for k in range(int(n)): rr(d,x-95,y-30*(k+1),x+95,y-30*k-4,6,(70,160,95),(36,110,60),3); ci(d,x,y-30*k-17,9,(220,240,224))
def phoneico(d,x,y,s): phone(d,x,y+95*s,s*.33)
def watch(d,x,y,s):
    if s<=.02: return
    rr(d,x-30*s,y-95*s,x+30*s,y+95*s,10,(110,70,44)); clock(d,x,y,60*s,t_*180)
def bill(d,x,y,s):
    if s<=.02: return
    rr(d,x-110*s,y-75*s,x+110*s,y+75*s,10,(255,255,255),(200,203,210),4); txt(d,x,y-35*s,"PAYMENT DUE",26*s,GRYC); txt(d,x,y+20*s,"-$899",58*s,RED)
t_=0
def arc(t,t0,x0,y0,x1,y1,d,n=4,per=.9):
    for k in range(n):
        q=(t-t0)/per-k/n
        if q<0: continue
        q%=1; coin(d,lerp(x0,x1,q),lerp(y0,y1,q)-math.sin(q*math.pi)*200,30)
def world(d, t, si, t0):
    global t_; t_=t
    P={"aL":25,"aR":25}; X=200; Y=G; sc=1.4; light=False; me=True
    if si == 0:
        car(d,690,G+20,1.3*pop(t,.05)); cross(d,690,1340,190,(t-T(3)-.1)/.4,w=26); P["aR"]=75; P["look"]=6
        if t>T(3): P["mood"]="neutral"; P["aR"]=25
    elif si == 1:
        shop(d,480,G,1.0*pop(t,T(6)-.2),"ASSET"); car(d,860,G+10,.72*pop(t,T(11)-.15))
        if t>T(8): arc(t,T(8),480,1180,860,1330,d)
        X=170; P["look"]=6; P["aR"]=70
        if t>T(11): P["aL"]=P["aR"]=150
    elif si == 2:
        n=lerp(9,0,ease((t-T(18))/(T(21)+.3-T(18)))) if t>T(18) else 9*ease((t-T(14))/.6)
        stack(d,690,1440,n); tag(d,690,1100,"RAISE  +$500",GRN,sc=pop(t,T(16))*(1 if t<T(18) else 1-ease((t-T(18))/.3)),size=46)
        if t>T(17):
            for i,dd in enumerate("MTWTF"):
                tag(d,490+i*105,960,dd,RED if i==4 and t>T(21) else DRK,sc=pop(t,T(17)+i*.16),size=50)
        if t>T(21): txt(d,690,1260,"$0",170*pop(t,T(21)+.3),RED)
        P["mood"]="happy" if t<T(21) else "sad"; P["aL"]=P["aR"]=150 if T(16)<t<T(18) else 25
    elif si == 3:
        phoneico(d,560,1010,pop(t,T(23))); watch(d,830,1010,pop(t,T(25))); bill(d,700,1290,1.5*pop(t,T(27)))
        P["mood"]="happy" if t<T(27) else "sad"; P["aR"]=80 if t<T(27) else 10; P["look"]=6
    elif si == 4:
        X=330; hy=G-1.4*(112+118+52)
        car(d,810,G+10,.8,)
        P["aL"]=25; P["aR"]=150 if t<T(31) else 10; P["mood"]="happy" if t<T(31) else "sad"
        if t>T(31): tag(d,810,1170,"EMPTY",RED,sc=pop(t,T(31)+.1),size=44); bubble(d,690,960,"Balance: $3",pop(t,T(33)),(400,1060),size=46)
        draw_char(d,X,Y,P); me=False
        if t<T(31): 
            rr(d,X-56,hy-4,X-6,hy+30,10,(20,20,24)); rr(d,X+6,hy-4,X+56,hy+30,10,(20,20,24)); ln(d,[(X-10,hy+8),(X+10,hy+8)],(20,20,24),6)
    elif si == 5:
        u=ease((t-T(36))/.6); ya,yb=1060,1270
        for lab,c,y0,y1,dx in (("SPEND",RED,ya,yb,60),("INVEST",GRN,yb,ya,-60)):
            y=lerp(y0,y1,u); x=690+math.sin(u*math.pi)*dx*1.5; s=min(1.06,pop(t,t0))
            rr(d,x-260*s,y-80*s,x+260*s,y+80*s,28,(255,255,255),c,8); rank=1 if y<1165 else 2
            ci(d,x-185*s,y,48*s,c); txt(d,x-185*s,y,str(rank),56*s,(255,255,255)); txt(d,x+45*s,y,lab,66*s,(40,40,45))
        P["aR"]=80+60*math.sin(clamp((t-T(36))/.6)*math.pi)
    elif si == 6:
        if t<T(44):
            for k in range(6): 
                if t>T(41)+k*.08: coin(d,700,G-34-k*52,48,min(1.05,pop(t,T(41)+k*.08)))
        else: 
            shop(d,540,G,pop(t,T(45)-.15)); house(d,850,G,pop(t,T(45)+.1))
        P["aR"]=70; P["look"]=6
        if t>T(45): P["aL"]=P["aR"]=150
    elif si == 7:
        shop(d,540,G,1.1*pop(t,T(47)-.15),"BUSINESS" if False else "SHOP"); house(d,860,G,1.1*pop(t,T(49)-.15))
        if t>T(53):
            for i,x in enumerate((540,860)):
                for k in range(3):
                    q=((t-T(53))*.9+k/3)%1; coin(d,x,1190-q*200,34*(1-q*.4))
            tag(d,700,900 if False else 925,"+ EVERY MONTH",GRN,sc=pop(t,T(54)),size=46); P["aL"]=P["aR"]=150
    elif si == 8:
        shop(d,450,G,.85); house(d,650,G,.0); car(d,850,G+10,.75*pop(t,T(60)-.2),RED)
        arc(t,T(57),450,1250,850,1330,d); X=170; P["aR"]=70; P["look"]=6
        if t>T(60): P["aL"]=P["aR"]=150
    elif si == 9:
        car(d,700,G+20,1.2,RED); P["aR"]=75; P["look"]=6
        if t>T(63): tag(d,700,1080,"PAID BY: MY ASSETS",GRN,sc=pop(t,T(64)),size=46); P["aL"]=P["aR"]=150
    elif si == 10:
        X=540; dimmer(d, ease((t-t0)/.25)*.6); light=True
        poly(d, [(470,820),(610,820),(800,G+10),(280,G+10)], (255,230,120,80)); P["aR"]=165 if t>T(70) else 60
    elif si == 11:
        s=pop(t,t0+.1); rr(d,780-150*s,G-300*s,780+150*s,G,24,(96,70,150)); txt(d,780,G-150,"?",190*s,(255,255,255))
        tohim = t<T(76)-.1
        for k in range(4):
            q=((t*.9+k/4)%1); 
            x=lerp(620,330,q) if tohim else lerp(330,620,q)
            if s>.9: coin(d,x,1120-math.sin(q*math.pi)*70,36)
        tag(d,780,1090,"ASSET" if tohim else "LIABILITY",GRN if tohim else RED,sc=pop(t,T(75) if tohim else T(79)),size=50)
        P["mood"]="happy" if tohim else "sad"; P["aR"]=90; P["look"]=6
    elif si == 12: X=540; P["aR"]=140+25*math.sin((t-t0)*8)
    if me: draw_char(d, X, Y, P, sc)
    confetti(d,t,T(45)+.1,690,1000,1,80); confetti(d,t,T(64)+.1,700,1000,2,110); confetti(d,t,T(84),540,1000,3,110)
    return light
E.setup(SC, world, [T(i) for i in (3,6,11,16,21,23,25,27,33,36,41,47,49,54,60,64,75,79)], [T(11), T(45), T(64)])
if __name__ == "__main__": E.main()
