import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["One|s big|h deal|h", "can|s destroy|b", "you.|b"],
 ["You|s find|s one|s", "hot|b prospect.|i", "You|s stop|b calling|s", "everyone|h else.|h"],
 ["Then|s they|s say|s NO.|b", "And|s your|s whole|s", "month|h is|s gone.|b"],
 ["Buyers|h can|s smell|s", "desperate.|b"],
 ["So|s never|s NEED|g", "one|h deal.|i"],
 ["Before|s lunch,|i", "start|s TEN|g new|s", "conversations.|h", "Every|s single|s day.|g"],
 ["Good|g day?|i Do|s ten.|h", "Bad|b day?|i Do|s ten.|h", "Just|h closed?|i Do|s", "ten|g more.|g"],
 ["Soon,|s one|s no|b", "means|s nothing.|i", "Because|s nine|g more|g", "are|s waiting.|i"],
 ["A|s full|g pipeline|g", "makes|s you|s calm.|i"],
 ["And|s calm|i people|s", "CLOSE.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95,60,30)}
COLS = [ORANGE, E.BLUE, ((150,80,180),(120,60,150)), ((200,70,90),(165,50,70)), ((30,140,150),(22,110,118))]
def sun(d,x,y,s,t):
    if s<=.02: return
    for k in range(8):
        a=k*math.pi/4+t*.6; ln(d,[(x+math.cos(a)*62*s,y+math.sin(a)*62*s),(x+math.cos(a)*86*s,y+math.sin(a)*86*s)],(245,180,40),9*s)
    ci(d,x,y,48*s,(250,200,60))
def cloud(d,x,y,s,t):
    if s<=.02: return
    for k in range(4):
        q=(t*1.5+k*.29)%1; ln(d,[(x-48*s+k*32*s,y+30*s+q*40*s),(x-54*s+k*32*s,y+48*s+q*40*s)],BLU,6*s)
    for ox,oy,r in ((-45,5,36),(0,-18,48),(48,5,36)): ci(d,x+ox*s,y+oy*s,r*s,(120,128,142))
    rr(d,x-80*s,y,x+84*s,y+42*s,21*s,(120,128,142))
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; X=230; Y=G; light=False; me=True
    if si == 0:
        u=ease(t/(T(5)+.5)); r=265; x=lerp(1120,745,u); rot=t*-2.2
        ci(d,x,G-r,r,(112,108,104),(80,76,72),10)
        for k in range(5):
            q=rot+k*1.26; ci(d,x+math.cos(q)*r*.74,G-r+math.sin(q)*r*.74,18+k*3,(92,88,84))
        txt(d,x,G-r,"BIG\nDEAL",104,(255,255,255))
        X=240; P["swing"]=math.sin(t*18)*34; P["jump"]=abs(math.sin(t*18))*14; P["aL"]=P["aR"]=130+math.sin(t*18)*20; P["mood"]="sad"; P["look"]=-6
    elif si == 1:
        if t<T(11)-.1:
            draw_char(d,800,G,dict(BUY,aL=25,aR=25)); tag(d,800,950,"HOT PROSPECT",RED,sc=pop(t,T(9)),size=42); P["aR"]=90; P["look"]=6
            for k in range(3):
                q=(t*.8+k/3)%1; ci(d,740+k*60,900-q*60,14*(1-q),(240,140,40))
        else:
            rr(d,460,860,980,1440,36,(255,255,255),(205,208,214),5); txt(d,720,925,"CALL LIST",44,GRYC)
            for k in range(5):
                y=1010+k*88; ci(d,530,y,26,[c[0] for c in COLS][k]); rr(d,580,y-14,900-(k%3)*50,y+14,14,(214,218,225))
                q=ease((t-T(12)-k*.2)/.2)
                if q>0: ln(d,[(500,y),(lerp(500,930,q),y)],RED,10)
            P["mood"]="neutral"
            P["aL"]=P["aR"]=12
    elif si == 2:
        bx,sw=walk(t,T(19)+.3,T(21)+.4,760,1280)
        draw_char(d,bx,G,dict(BUY,aL=25,aR=25,swing=sw,mood="neutral",look=-6))
        if t<T(20): bubble(d,690,940,"No.",pop(t,T(19)),(760,1010),size=80)
        else:
            s=pop(t,T(22)); rr(d,690-230*s,1200-210*s,690+230*s,1200+210*s,30,(255,255,255),(205,208,214),5); rr(d,690-230*s,1200-210*s,690+230*s,1200-120*s,30,RED)
            txt(d,690,1035,"THIS MONTH",42*s,(255,255,255)); txt(d,690,1240,"$0",170*pop(t,T(25)),RED)
        P["mood"]="neutral" if t<T(19) else "sad"; P["aL"]=P["aR"]=8
    elif si == 3:
        X=lerp(230,430,ease((t-t0)/1.2)); P["aR"]=95+math.sin(t*16)*8; P["aL"]=-60; P["mood"]="sad" if t>T(29) else "happy"
        for k in range(3):
            xx=X+170+k*70
            ln(d,[(xx+math.sin(i*.9+t*5+k)*16,1010-i*22) for i in range(7)],(120,170,70),9)
        draw_char(d,880,G,dict(BUY,aL=150 if t>T(28) else 25,aR=25,mood="neutral" if t<T(29) else "sad",look=6))
        bubble(d,330,880,"Please? Please?",pop(t,t0+.1),(X,990),size=42)
    elif si == 4:
        X=540; dimmer(d, ease((t-t0)/.25)*.6); light=True
        poly(d, [(470,820),(610,820),(800,G+10),(280,G+10)], (255,230,120,80)); P["aR"]=130
    elif si == 5:
        X=190; clock(d,200,890,95,270+90*ease((t-t0)/1.2)-360*0,pop(t,t0)); P["phone"]=True; P["aR"]=155
        for k in range(10):
            s=pop(t,T(38)+k*.16); cx=460+(k%2)*300; cy=870+(k//2)*130
            bubble(d,cx,cy,f"Hi #{k+1}",s,(cx-40,cy+62),fill=[(226,236,255),(224,245,232)][k%2],size=42)
        if t>T(43): P["jump"]=abs(math.sin((t-T(43))*8))*25
    elif si == 6:
        for y,i,n in ((960,44,0),(1150,48,1),(1340,52,2)):
            s=pop(t,T(i))
            if n==0: sun(d,520,y,s,t)
            elif n==1: cloud(d,520,y-15,s,t)
            else: tag(d,520,y,"SOLD",GRN,sc=s,size=48)
            j=(46,50,54)[n]
            c=int(10*ease((t-T(j))/.6)) if t>T(j) else 0
            if t>T(j): rr(d,640,y-50,640+340,y+50,24,(226,229,234)); rr(d,640,y-50,640+34*max(c,1),y+50,24,GRN); txt(d,810,y,f"{c}/10",52,(255,255,255) if c>5 else DRK)
        P["phone"]=True; P["aR"]=155; P["mood"]="sad" if T(48)<t<T(50) else "happy"; X=200
        if t>T(54): P["jump"]=abs(math.sin((t-T(54))*8))*25
    elif si == 7:
        X=180
        for k in range(10):
            s=min(1.05,pop(t,t0+.04*k)); x=400+(k%5)*140; y=1180 if k<5 else G
            no = k==2 and t>T(59)
            if s>.05: 
                q=dict(aL=25,aR=25,col=COLS[k%5] if not no else E.GREY,hair=((60,40,30),(95,60,30),(150,100,40))[k%3],mood="neutral" if k!=2 or t<T(59) else "sad")
                if t>T(63) and not no: q["mood"]="happy"; q["aL"]=q["aR"]=150; q["jump"]=abs(math.sin(t*7+k))*18
                draw_char(d,x,y,q,.78*s)
            if no: tag(d,x,880,"NO",RED,sc=pop(t,T(59)),size=40)
        if t>T(61): P["aL"]=P["aR"]=35
    elif si == 8:
        u=ease((t-t0)/1.2)
        rr(d,400,1110,1120,1330,30,(70,130,190)); rr(d,400,1140,1120,1300,20,(225,238,250))
        for k in range(7):
            x=440+((k*103+t*170)%721); 
            if x<440+u*700: ci(d,x,1220,46,[c[0] for c in COLS][k%5]); ci(d,x,1206,16,(255,255,255)); d.chord(S2(x-28,1222,x+28,1266),180,360,fill=(255,255,255))
        rr(d,385,1085,440,1355,12,(50,100,155)); rr(d,700,1085,755,1355,12,(50,100,155)); tag(d,725,1010,"PIPELINE: FULL",GRN,sc=pop(t,T(69)),size=46)
        if t>T(72): P["aL"]=P["aR"]=-38
    elif si == 9:
        draw_char(d,840,G,dict(BUY,aL=70,aR=25 if t<T(76) else 150)); P["aR"]=70; X=320 ; s=pop(t,T(74))
        P["aL"]=25 if t<T(76) else 150
        rr(d,580-115*s,1010-150*s,580+115*s,1010+150*s,12,(255,255,255),(200,203,210),4)
        if s>.9:
            for k in range(4): ln(d,[(500,910+k*36),(640-(k%2)*30,910+k*36)],(200,203,210),8)
            uu=ease((t-T(75))/.5); pts=[(505+i*6,1105+math.sin(i*1.1)*16) for i in range(int(24*uu)+1)]
            if uu>0: ln(d,pts,BLU,6)
        if t>T(76): tag(d,580,1010,"CLOSED",GRN,sc=pop(t,T(76)),size=64)
    elif si == 10: X=540; P["aR"]=140+25*math.sin((t-t0)*8)
    draw_char(d, X, Y, P)
    confetti(d,t,T(64),680,1050,1,90); confetti(d,t,T(76)+.05,580,1000,2,120); confetti(d,t,T(80),540,1000,3,110)
    return light
E.setup(SC, world, [T(38)+k*.16 for k in range(10)]+[T(i) for i in (2,9,12,19,22,25,46,50,54,59,69,74)], [T(43), T(64), T(76)])
if __name__ == "__main__": E.main()
