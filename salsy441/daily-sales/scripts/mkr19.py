HEAD='''import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
'''
R={}
R[1]=HEAD+'''SC = [
 ["You|s are|s CHASING|b", "STRANGERS|b all|s day,|s", "while|s the|s EASIEST|g SALE|g", "you|s will|s ever|s make|s is", "sitting|s in|s YOUR|h PHONE.|h"],
 ["It|s is|s the|s CUSTOMER|h", "who|s ALREADY|g", "BOUGHT|g from|s you.|s"],
 ["They|s KNOW|h your|s name,|s", "they|s TRUST|g your|s work,|s", "and|s they|s have|s already", "PAID|g you|s once,|s so|s why", "did|s you|s STOP|b CALLING?|b"],
 ["Most|s sellers|s CLOSE|h", "the|s DEAL,|h say|s thank|s you,|s", "and|s DISAPPEAR.|b"],
 ["Instead,|s CALL|g every", "OLD|h CUSTOMER|h this|s month,|s", "ask|s HOW|h it|s is|s going,|s", "and|s then|s ask|s what", "they|s NEED|g NEXT.|g"],
 ["A|s STRANGER|b needs|s a|s reason", "to|s TRUST|b you,|s but|s a", "HAPPY|g CUSTOMER|g only", "needs|s a|s reason|s to", "BUY|B AGAIN.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="happy"); showB = True
    if si == 0:
        if t < T(15):
            B["col"] = GREY; B["mood"] = "neutral"; P["aR"] = 80
            bx = 800 + 40 * math.sin(t * 2); B["swing"] = 18 * math.sin(t * 9)
            bubble(d, 780, 940, "Who are you?", pop(t, T(3)), (830, 1030), size=36)
        else:
            showB = False; P["mood"] = "happy"; P["aR"] = 80
            u = pop(t, T(15)); phone(d, 780, G, max(.02, .9 * u))
            for k, s in enumerate(("DAN", "MIA", "ALEX")): tag(d, 780, 1100 + k * 105, s, GRN, sc=pop(t, T(16) + k * .15), size=36)
    elif si == 1:
        P["mood"] = "happy"; P["aR"] = 110
        bubble(d, 780, 930, "I bought\\nfrom you!", pop(t, T(22)), (830, 1030), size=38)
        if t > T(25): coin(d, 545, 1280, 55, pop(t, T(25)))
    elif si == 2:
        for k, (i, s, c) in enumerate(((29, "KNOWS YOU", BLU), (33, "TRUSTS YOU", GRN), (40, "PAID YOU", GRN))):
            if t > T(i) and t < T(47): tag(d, 545, 1060 + k * 110, s, c, sc=pop(t, T(i)), size=30)
        if t > T(47):
            B["mood"] = "sad"; P["mood"] = "sad"; P["aL"] = P["aR"] = 5
            bubble(d, 770, 960, "Hello?", pop(t, T(47)), (830, 1040), size=44)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 130
        if t > T(53): tag(d, 545, 1060, "SOLD", GRN, sc=pop(t, T(53)), size=44)
        X, P["swing"] = walk(t, T(57), T(58) + .6, 260, -220)
        if t > T(57): B["mood"] = "sad"
    elif si == 4:
        P["phone"] = True; P["aR"] = 150; P["mood"] = "happy"
        if t < T(74): bubble(d, 430, 930, "How is it going?", pop(t, T(67)), (320, 1030), size=36)
        else: bubble(d, 430, 930, "What do you\\nneed next?", pop(t, T(74)), (320, 1030), size=36)
        if t > T(76): tag(d, 560, 1290, "NEXT SALE", GRN, sc=pop(t, T(76)), size=32)
    elif si == 5:
        if t < T(88):
            B["col"] = GREY; B["mood"] = "neutral"
            if t > T(79): tag(d, 545, 1200, "NO TRUST YET", RED, sc=pop(t, T(79)), size=28)
        else:
            P["mood"] = "happy"
            tag(d, 545, 1150, "TRUST: DONE", GRN, sc=pop(t, T(88)), size=28)
            if t > T(95): bubble(d, 780, 940, "Same again!", pop(t, T(95)), (830, 1030), size=40); B["aR"] = 150; coin(d, 545, 1320, 55, pop(t, T(95) + .2))
    elif si == 6: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    if X > -200: draw_char(d, X, G, P)
    confetti(d, t, T(95) + .15, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (3, 15, 22, 25, 29, 33, 40, 47, 53, 67, 74, 76, 79, 88, 95)], [T(15), T(95)])
if __name__ == "__main__": E.main()
'''
R[2]=HEAD+'''SC = [
 ["You|s are|s PRACTICING|b", "on|s your|s CUSTOMERS,|b", "and|s it|s is|s costing|s you", "a|s FORTUNE.|B"],
 ["A|s BOXER|h does|s not", "learn|s to|s PUNCH|h", "on|s FIGHT|b NIGHT,|b"],
 ["and|s you|s should|s not|s learn", "to|s handle|s OBJECTIONS|h", "in|s front|s of|s a", "REAL|b BUYER.|b"],
 ["So|s BEFORE|g your", "FIRST|g CALL,|g", "take|s TEN|h MINUTES,|h", "grab|s a|s PARTNER,|h and|s run", "the|s HARDEST|b OBJECTIONS|b you|s know.|s"],
 ["Say|s your|s answers", "OUT|h LOUD,|h", "AGAIN|b and|s AGAIN,|b", "until|s they|s sound", "CALM|g and|s NATURAL.|g"],
 ["When|s the|s buyer", "PUSHES|b BACK,|b", "you|s will|s NOT|g FREEZE,|g", "because|s you|s have|s heard|s it", "a|s HUNDRED|h TIMES|h already.|s"],
 ["AMATEURS|b practice", "ON|b the|s customer,|s", "and|s PROS|g practice", "BEFORE|g the|s customer.|s"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
PAR = {"col": ((120, 80, 180), (94, 60, 146)), "hair": (30, 30, 34)}
def glove(d, x, y, s=1): ci(d, x, y, 46 * s, RED, (130, 30, 28), 5); rr(d, x - 26 * s, y + 34 * s, x + 26 * s, y + 66 * s, 8, (250, 250, 250), (200, 200, 205), 3)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = True
    if si == 0:
        P["mood"] = "sad" if t > T(5) else "neutral"; P["aR"] = 80
        bubble(d, 330, 940, "Uh... um... well...", pop(t, T(2)), (290, 1030), size=34)
        if t > T(9): P["aR"] = 25; tag(d, 560, 1180, "-$10,000", RED, sc=pop(t, T(9)), size=40)
        if t > T(9): bubble(d, 830, 940, "Bye.", pop(t, T(9)), (840, 1030), size=40)
    elif si == 1:
        X = 330; showB = False; P["mood"] = "neutral"; P["aL"] = 100; P["aR"] = 95
        ln(d, [(790, 900), (790, 985)], GRYC, 8); rr(d, 705, 985, 875, 1390, 60, RED)
        txt(d, 790, 1190, "BAG", 46, (255, 255, 255))
        if t > T(21): tag(d, 560, 830, "FIGHT NIGHT", DRK, sc=pop(t, T(21)), size=36)
    elif si == 2:
        P["mood"] = "sad"; P["aL"] = P["aR"] = 5
        bubble(d, 760, 940, "Too expensive.", pop(t, T(30)), (830, 1030), size=38)
        if t > T(35): tag(d, 545, 1200, "REAL MONEY", RED, sc=pop(t, T(35)), size=32)
    elif si == 3:
        P["mood"] = "happy"
        if t < T(47): clock(d, 780, 1200, 130, (t - t0) * 300, pop(t, T(43))) ; showB = False
        else:
            B = dict(PAR, aL=25, aR=110, look=-6, mood="happy")
            bubble(d, 760, 985, "Convince me!", pop(t, T(49)), (830, 1060), size=36)
            tag(d, 545, 1290, "PARTNER", BLU, sc=pop(t, T(47)), size=32)
    elif si == 4:
        B = dict(PAR, aL=25, aR=25, look=-6, mood="happy"); P["mood"] = "happy"; P["aR"] = 110
        n = 1 + (t > T(60)) + (t > T(62))
        bubble(d, 380, 960, "I hear you, and...", pop(t, T(58)), (300, 1040), size=34)
        if t > T(60): tag(d, 560, 1180, "REP %d" % (n * 10 if t < T(66) else 100), BLU, sc=pop(t, T(60)), size=38)
        if t > T(66): tag(d, 560, 1300, "CALM", GRN, sc=pop(t, T(66)), size=38)
    elif si == 5:
        if t < T(76): bubble(d, 770, 940, "Too expensive.", pop(t, T(72)), (830, 1030), size=38)
        else:
            P["mood"] = "happy"; P["aR"] = 120
            bubble(d, 400, 940, "Heard that before!", pop(t, T(76)), (300, 1030), size=36)
        if t > T(84): tag(d, 560, 1250, "100 REPS", GRN, sc=pop(t, T(84)), size=38)
    elif si == 6:
        B = dict(col=GREY, hair=(95, 60, 30), aL=5, aR=5, look=0, mood="sad")
        tag(d, 820, 935, "AMATEUR", RED, sc=pop(t, T(87)), size=38)
        if t > T(93): tag(d, 260, 935, "PRO", GRN, sc=pop(t, T(93)), size=46); P["mood"] = "happy"; P["aR"] = 150; coin(d, 540, 1300, 55, pop(t, T(95)))
    elif si == 7: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    if si == 1:
        X = 330 + 110 * abs(math.sin((t - t0) * 5)); draw_char(d, X, G, P); ci(d, X + 196, 1174, 44, RED, (130, 30, 28), 5); ci(d, X - 194, 1162, 44, RED, (130, 30, 28), 5)
    else: draw_char(d, X, G, P)
    confetti(d, t, T(95) + .1, 300, 1000, 6, 80)
    return False
E.setup(SC, world, [T(i) for i in (2, 9, 21, 30, 35, 43, 47, 60, 66, 72, 76, 84, 87, 93)], [T(9), T(95)])
if __name__ == "__main__": E.main()
'''
R[3]=HEAD+'''SC = [
 ["Do|s NOT|b QUIT|b", "your|s JOB|h yet,|s", "because|s your|s BOSS|h", "might|s be|s your", "FIRST|g INVESTOR.|g"],
 ["Every|s month|s that", "PAYCHECK|g lands,|s and|s most", "people|s SPEND|b IT|b ALL|b", "and|s then|s say|s they|s have", "NO|b MONEY|b to|s start.|s"],
 ["Use|s it|s DIFFERENTLY.|B", "Let|s your|s salary", "PAY|h the|s BILLS,|h"],
 ["and|s let|s a|s PIECE|h of|s it", "FUND|g your|s BUSINESS,|g", "your|s TOOLS,|h and|s your", "FIRST|g CUSTOMERS.|g"],
 ["BUILD|h at|s NIGHT,|h", "SELL|h on|s WEEKENDS,|h", "and|s KEEP|b GOING|b until", "the|s SIDE|g INCOME|g", "covers|s your|s LIFE.|s"],
 ["Then|s you|s are|s not", "JUMPING|b off|s a|s CLIFF,|b", "you|s are|s WALKING|g across", "a|s BRIDGE|g you", "already|s BUILT.|g"],
 ["QUIT|h when|s the", "NUMBERS|g say|s so,|s", "not|s when|s you", "are|s ANGRY.|b"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
BOSS = {"col": GREY, "hair": (120, 120, 125)}
def stack(d, x, n):
    for k in range(n): coin(d, x + (k % 2) * 8, G - 30 - k * 26, 40)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BOSS, aL=25, aR=25, look=-6, mood="neutral"); showB = False; gy = G
    if si == 0:
        showB = True
        if t < T(8): bubble(d, 330, 985, "I QUIT!", pop(t, T(2)), (290, 1050), size=44); cross(d, 330, 985, 70, (t - T(5)) / .4, w=12)
        if t > T(8): tag(d, 820, 985, "BOSS", DRK, sc=pop(t, T(8)), size=36)
        if t > T(12): tag(d, 545, 1070, "INVESTOR", GRN, sc=pop(t, T(12)), size=36); B["mood"] = P["mood"] = "happy"; B["aL"] = 80; coin(d, 545, 1290, 50, pop(t, T(13)))
    elif si == 1:
        n = 10 if t > T(17) else 0
        if t > T(22): n = max(0, 10 - int((t - T(22)) * 9))
        stack(d, 800, n)
        if t > T(17) and t < T(22): P["mood"] = "happy"; tag(d, 780, 1120, "+ PAYCHECK", GRN, sc=pop(t, T(17)), size=34)
        if t > T(22): P["mood"] = "sad"; P["aL"] = P["aR"] = 5
        if t > T(30): tag(d, 780, 1200, "BALANCE: $0", RED, sc=pop(t, T(30)), size=38)
    elif si == 2:
        P["mood"] = "happy"; stack(d, 800, 10)
        if t > T(39): tag(d, 560, 1080, "SALARY", BLU, sc=pop(t, T(39)), size=36)
        if t > T(42): tag(d, 560, 1200, "BILLS: PAID", GRN, sc=pop(t, T(42)), size=32)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 110
        for k, (i, s, c) in enumerate(((51, "BUSINESS", GRN), (53, "TOOLS", BLU), (57, "CUSTOMERS", GRN))):
            if t > T(i): tag(d, 780, 1060 + k * 125, s, c, sc=pop(t, T(i)), size=38); coin(d, 570, 1060 + k * 125, 34, pop(t, T(i) + .1))
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 90
        rr(d, 560, 1330, 980, 1350, 8, (150, 110, 70)); rr(d, 590, 1350, 612, G, 4, (150, 110, 70)); rr(d, 928, 1350, 950, G, 4, (150, 110, 70))
        rr(d, 650, 1150, 890, 1310, 14, DRK); rr(d, 664, 1164, 876, 1296, 8, (235, 242, 252)); rr(d, 620, 1310, 920, 1330, 8, GRYC)
        u = clamp((t - t0) / (T(73) - t0))
        for k in range(5):
            h = 20 + k * 20 * u; rr(d, 688 + k * 36, 1284 - h, 712 + k * 36, 1284, 3, GRN)
        if t > T(60) and t < T(61): tag(d, 770, 1060, "NIGHT", DRK, sc=pop(t, T(60)), size=38)
        if t > T(63) and t < T(69): tag(d, 770, 1060, "WEEKEND", BLU, sc=pop(t, T(63)), size=38)
        if t > T(69): tag(d, 770, 1060, "SIDE INCOME", GRN, sc=pop(t, T(69)), size=36)
    elif si == 5:
        poly(d, [(400, G), (800, G), (770, 1920), (430, 1920)], (150, 168, 190))
        X = 240
        if t > T(81) and t < T(84): tag(d, 600, 1250, "CLIFF", RED, sc=pop(t, T(81)), size=40)
        if t < T(84): P["mood"] = "sad"
        else:
            P["mood"] = "happy"
            u = ease((t - T(84)) / .5); rr(d, 380, G - 8, lerp(380, 820, u), G + 26, 6, (150, 110, 70), (112, 80, 48), 4)
            for k in range(6):
                px = 420 + k * 72
                if px < 380 + 440 * u: rr(d, px - 6, G + 22, px + 6, G + 90, 3, (112, 80, 48))
            X, P["swing"] = walk(t, T(84) + .3, T(90) + .3, 240, 860)
    elif si == 6:
        P["mood"] = "happy"; P["aR"] = 110
        if t > T(94):
            tag(d, 700, 1080, "SIDE: $6,000", GRN, sc=pop(t, T(94)), size=36); tag(d, 700, 1200, "BILLS: $4,000", BLU, sc=pop(t, T(94) + .25), size=36)
        if t > T(101): tag(d, 700, 1330, "ANGRY", GRYC, sc=pop(t, T(101)), size=36); cross(d, 700, 1330, 50, (t - T(101) - .25) / .35, w=12)
    elif si == 7: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, gy, P)
    confetti(d, t, T(90) + .15, 800, 1000, 9, 80)
    return False
E.setup(SC, world, [T(i) for i in (2, 8, 12, 17, 22, 30, 39, 42, 51, 53, 57, 60, 63, 69, 81, 84, 94, 101)], [T(12), T(90)])
if __name__ == "__main__": E.main()
'''
for i,s in R.items(): open(f'2026-12-19-{i}/render.py','w',encoding='utf-8').write(s)
