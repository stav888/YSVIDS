HEAD='''import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
def tick(d, x, y, r, u, col=(38, 140, 80), w=12):
    if u <= 0: return
    a = ease(u * 2); b = ease(u * 2 - 1)
    ln(d, [(x - r, y), (x - r + r * .7 * a, y + r * .7 * a)], col, w)
    if b > 0: ln(d, [(x - r * .3, y + r * .7), (x - r * .3 + r * 1.3 * b, y + r * .7 - r * 1.5 * b)], col, w)
'''
END='''if __name__ == "__main__": E.main()
'''
R={}
R[1]=HEAD+'''SC = [
 ["Stop|h asking|h", "How|b are|b you|b", "today?|b"],
 ["If|s you|s want|s to|s know", "HOW|g TO|g COLD|g CALL,|g", "start|s by|s sounding|s like|s a", "PERSON|h with|s a", "REASON|g to|s call.|s"],
 ["Say|s WHO|h you|h are,|h", "say|s WHY|b you|s picked|s them,|s", "and|s then|s ask|s one", "EASY|g QUESTION|g", "about|s their|s business.|s"],
 ["Something|s like,|s", "I|s work|s with|s LOCAL|h GYMS,|h", "and|s I|s noticed|s you|s are|s HIRING,|b", "so|s how|s are|s you|s finding", "NEW|g MEMBERS|g right|s now?|s"],
 ["Now|s they|s are|s TALKING|g", "about|s THEIR|g WORLD,|g", "and|s you|s are|s not", "BEGGING|b for|s time.|s"],
 ["If|s it|s is|s a|s BAD|b MOMENT,|b", "book|s a|s BETTER|g ONE,|g", "and|s call|s back|s EXACTLY|h", "when|s you|s said|s you|s would.|s"],
 ["Your|s first|s TEN|b SECONDS|b", "only|s need|s to|s EARN|g", "the|s next|s THIRTY.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 150, "look": 6, "mood": "neutral", "phone": True}; X = 250; bx = 820
    B = dict(BUY, aL=25, aR=150, look=-6, mood="neutral", phone=True); showB = True
    if si == 0:
        P["mood"] = "happy"; B["mood"] = "sad"
        bubble(d, 270, 890, "How are you\\ntoday?", 1, (290, 1010), size=40)
        cross(d, 270, 890, 90, (t - .3) / .5, w=14)
        bubble(d, 800, 890 + 10 * math.sin(t * 7), "Who is this?!", 1, (830, 1010), size=40)
        B["lean"] = 8 * math.sin(t * 9)
        if t > T(5): tag(d, 545, 1260, "CLICK.", RED, sc=pop(t, T(5)), size=46)
    elif si == 1:
        P["mood"] = "happy"
        if t > T(20): tag(d, 260, 985, "A PERSON", BLU, sc=pop(t, T(20)), size=36)
        if t > T(23): tag(d, 545, 1230, "A REASON", GRN, sc=pop(t, T(23)), size=38); B["mood"] = "happy"
    elif si == 2:
        P["mood"] = "happy"
        for k, (i, s, c) in enumerate(((27, "1  WHO", BLU), (31, "2  WHY YOU", RED), (39, "3  QUESTION", GRN))):
            if t > T(i): tag(d, 545, 1080 + k * 115, s, c, sc=pop(t, T(i)), size=34)
        if t > T(39): B["mood"] = "happy"
    elif si == 3:
        P["mood"] = "happy"
        if t < T(57): bubble(d, 330, 960, "I work with local gyms", pop(t, T(46)), (280, 1040), size=34)
        else: bubble(d, 400, 960, "How do you find new members?", pop(t, T(57)), (280, 1040), size=34)
        tag(d, 820, 1560, "GYM OWNER", DRK, sc=pop(t, T(50)), size=32)
        if t > T(56): tag(d, 545, 1230, "HIRING", RED, sc=pop(t, T(56)), size=38)
        if t > T(62): B["mood"] = "happy"
    elif si == 4:
        B["mood"] = P["mood"] = "happy"; B["aL"] = 70 + 20 * math.sin(t * 8) if t < T(76) else 20
        bubble(d, 700, 940, "So, last month we...", pop(t, T(69)), (830, 1030), size=40)
        if t > T(77): tag(d, 545, 1230, "BEGGING", GRYC, sc=pop(t, T(77)), size=38); cross(d, 545, 1230, 55, (t - T(77) - .2) / .35, w=12)
    elif si == 5:
        if t < T(88): bubble(d, 760, 940, "I'm busy now.", pop(t, T(84)), (830, 1030), size=40); B["mood"] = "sad"
        else:
            P["mood"] = B["mood"] = "happy"
            u = pop(t, T(88)); tag(d, 545, 925, "THURSDAY 10:00", BLU, sc=u, size=40)
            clock(d, 545, 1230, 110, 360 * ease((t - T(91)) / 1.2), u)
            if t > T(93): tag(d, 545, 1410, "ON TIME", GRN, sc=pop(t, T(93)), size=34)
    elif si == 6:
        P["mood"] = "happy"; B["mood"] = "happy"
        n = int(clamp((t - T(101)) / 1.0) * 10) if t < T(109) else 10 + int(clamp((t - T(109)) / .6) * 30)
        rr(d, 180, 880, 900, 940, 20, (222, 224, 230)); rr(d, 180, 880, 180 + 720 * n / 40, 940, 20, GRN if n > 10 else RED)
        tag(d, 545, 1230, "%d sec" % n, GRN if n > 10 else RED, sc=1, size=48)
    elif si == 7: X = 540; showB = False; P["phone"] = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(109) + .2, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (5, 20, 23, 27, 31, 39, 46, 56, 57, 69, 77, 84, 88, 93, 101, 109)], [T(39), T(109)], hook=True)
'''+END
R[2]=HEAD+'''SC = [
 ["Show|h your|h", "HIGHEST|b PRICE|b", "FIRST.|b"],
 ["One|s of|s the|s simplest", "PRICING|g TRICKS|g", "for|s MORE|g SALES|g is", "the|s ORDER|h you|s show|s your|s options,|s", "because|s the|s FIRST|h NUMBER|h", "becomes|s the|s YARDSTICK.|b"],
 ["Open|s with|s a", "$50|b dollar|- PLAN,|b", "and|s your|s $100|h dollar|- plan", "feels|s EXPENSIVE.|b"],
 ["Open|s with|s a", "$300|g hundred|- dollar|- PLAN,|g", "and|s that|s same|s $100|h", "feels|s EASY.|g"],
 ["Nothing|s about|s the", "PRODUCT|h CHANGED,|h", "only|s what|s the|s buyer", "COMPARES|b it|s to.|s"],
 ["But|s KEEP|h IT|h HONEST,|g", "because|s the|s TOP|h OPTION|h", "has|s to|s BE|g REAL,|g", "and|s it|s has|s to|s be", "WORTH|g the|s MONEY.|g"],
 ["Then|s explain|s WHO|h", "each|s option|s is|s FOR,|h", "and|s let|s the|s BUYER|g", "CHOOSE.|g"],
 ["Start|s LOW|b and", "every|s step|s feels|s like|s a|s CLIMB,|b", "start|s HIGH|g and", "the|s MIDDLE|g looks|s SMART.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def card(d, x, y, p, name, col, sc=1.0, hi=False):
    if sc <= .02: return
    w, h = 105 * sc, 130 * sc
    rr(d, x - w + 6, y - h + 8, x + w + 6, y + h + 8, 22 * sc, (205, 205, 208))
    rr(d, x - w, y - h, x + w, y + h, 22 * sc, (255, 255, 255), col, 10 if hi else 5)
    rr(d, x - w, y - h, x + w, y - h + 62 * sc, 22 * sc, col)
    txt(d, x, y - h + 31 * sc, name, 30 * sc, (255, 255, 255)); txt(d, x, y + 32 * sc, p, 62 * sc, (40, 40, 45))
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "happy"}; X = 230; showP = True
    if si == 0:
        P["aR"] = 95 + 8 * math.sin(t * 8)
        k = 1.12 + .05 * math.sin(t * 6)
        card(d, 590, 1090, "$300", "TOP", GRN, k, True)
        card(d, 790, 1330, "$50", "BASIC", GRYC, .8); cross(d, 790, 1330, 70, (t - .35) / .5)
    elif si == 1:
        P["aR"] = 90
        for k, (p, n, c) in enumerate((("$300", "TOP", GRN), ("$100", "MIDDLE", BLU), ("$50", "BASIC", GRYC))):
            card(d, 530 + k * 205, 1260, p, n, c, pop(t, t0 + .3 + k * .3) * .88, k == 0 and t > T(22))
        if t > T(22): tag(d, 530, 1440, "FIRST", RED, sc=pop(t, T(22)), size=34)
    elif si == 2:
        P = dict(BUY, aL=25, aR=25, look=6, mood="neutral")
        card(d, 570, 1230, "$50", "FIRST", GRYC, pop(t, T(31)), True)
        if t > T(36): card(d, 830, 1230, "$100", "NEXT", RED, pop(t, T(36)) * (1 + .18 * ease((t - T(39)) * 3)))
        if t > T(39): P["mood"] = "sad"; bubble(d, 290, 900, "Double?!", pop(t, T(39)), (250, 1010), size=46)
    elif si == 3:
        P = dict(BUY, aL=25, aR=25, look=6, mood="neutral")
        card(d, 570, 1230, "$300", "FIRST", GRN, pop(t, T(44)), True)
        if t > T(51): card(d, 830, 1230, "$100", "NEXT", BLU, pop(t, T(51)) * (1 - .1 * ease((t - T(52)) * 3)))
        if t > T(52): P["mood"] = "happy"; P["aR"] = 120; bubble(d, 330, 900, "That's fair!", pop(t, T(52)), (250, 1010), size=46)
    elif si == 4:
        P = dict(BUY, aL=25, aR=25, look=10 * math.sin(t * 4), mood="neutral"); X = 540
        card(d, 230, 1230, "$100", "SAME", BLU, 1); card(d, 850, 1230, "$100", "SAME", BLU, 1)
        if t > T(63): tag(d, 230, 1040, "vs $50", RED, sc=pop(t, T(63)), size=44); tag(d, 850, 1040, "vs $300", GRN, sc=pop(t, T(63) + .2), size=44)
    elif si == 5:
        P["aR"] = 90; card(d, 640, 1210, "$300", "TOP", GRN, 1.15, True)
        if t > T(77): tag(d, 900, 1120, "REAL", BLU, sc=pop(t, T(77)), size=38)
        if t > T(83): tag(d, 900, 1270, "WORTH IT", GRN, sc=pop(t, T(83)), size=34)
    elif si == 6:
        P = dict(BUY, aL=25, aR=25, look=6, mood="happy"); X = 200
        for k, (p, n, c, w) in enumerate((("$300", "TOP", GRN, "TEAMS"), ("$100", "MIDDLE", BLU, "GROWING"), ("$50", "BASIC", GRYC, "STARTING"))):
            card(d, 500 + k * 215, 1200, p, n, c, .92, k == 1 and t > T(96))
            if t > T(88) + k * .25: tag(d, 500 + k * 215, 1380, w, c, sc=pop(t, T(88) + k * .25), size=26)
        if t > T(96): P["aR"] = 100; tick(d, 715, 1010, 46, (t - T(96)) / .4, GRN, 18)
    elif si == 7:
        showP = False
        hi = t >= T(107)
        if not hi:
            for k, p in enumerate(("$50", "$100", "$300")):
                h = 60 + k * 130; rr(d, 330 + k * 220, G - h, 550 + k * 220, G, 6, (GRYC, BLU, RED)[k]); txt(d, 440 + k * 220, G - 32, p, 40, (255, 255, 255))
            P = dict(BUY, aL=60, aR=60, look=6, mood="sad", swing=20 * math.sin(t * 9)); draw_char(d, 190, G, P, 1.1)
        else:
            P = dict(BUY, aL=25, aR=100, look=6, mood="happy"); draw_char(d, 190, G, P)
            for k, (p, n, c) in enumerate((("$300", "TOP", GRYC), ("$100", "MIDDLE", GRN), ("$50", "BASIC", GRYC))):
                m = k == 1 and t > T(111)
                card(d, 495 + k * 215, 1230, p, n, c, .88 + (.16 * ease((t - T(111)) * 4) if m else 0), m)
            if t > T(113): tag(d, 710, 1440, "SMART PICK", GRN, sc=pop(t, T(113)), size=34)
    elif si == 8: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0
    if showP: draw_char(d, X, G, P)
    confetti(d, t, T(113) + .1, 710, 1150, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (22, 31, 36, 39, 44, 51, 63, 77, 83, 88, 96, 107, 111)], [T(52), T(113)], hook=True)
'''+END
R[3]=HEAD+'''SC = [
 ["You|s don't|s need|s", "MOTIVATION.|b", "You|s need|s PROOF.|g"],
 ["Real|s SELF|g GROWTH|g", "MOTIVATION|g does|s not", "come|s from|s a|s VIDEO,|b", "it|s comes|s from|s watching", "YOURSELF|h KEEP|h", "a|s PROMISE.|h"],
 ["So|s make|s one|s PROMISE|h", "SO|b SMALL|b that|s you", "cannot|s miss|s it,|s like|s ONE|g", "SALES|g CALL|g before|s lunch,|s", "or|s TEN|h PAGES|h before|s bed.|s"],
 ["KEEP|g IT|g TODAY,|g", "MARK|h it|s down,|s", "and|s keep|s it|s AGAIN|g", "TOMORROW.|h"],
 ["After|s a|s WEEK|h you|s have", "SEVEN|g pieces|s of|s PROOF,|g", "and|s after|s a|s MONTH|h you|s stop", "HOPING|b you|s are|s disciplined,|s", "because|s you|s have|s SEEN|g IT.|g"],
 ["If|s you|s MISS|b A|b DAY,|b", "do|s not|s start|s over,|s", "just|s NEVER|g", "miss|s TWICE.|g"],
 ["CONFIDENCE|h is|s not", "a|s FEELING|b you|s wait|s for,|s", "it|s is|s a|s RECORD|g", "you|s BUILD.|g"],
 ["Follow|s for|s more", "success|g rules.|g"],
]
def board(d, n, x0=500, y0=1010, cols=5, rows=4, miss=None, c=92, sc=1.0):
    """calendar with n ticks; n may be fractional"""
    W = cols * c + 30; H = rows * c + 90
    rr(d, x0 + 7, y0 + 9, x0 + W + 7, y0 + H + 9, 22, (205, 205, 208))
    rr(d, x0, y0, x0 + W, y0 + H, 22, (255, 255, 255), (205, 208, 214), 4); rr(d, x0, y0, x0 + W, y0 + 62, 22, RED)
    txt(d, x0 + W / 2, y0 + 31, "PROOF", 36, (255, 255, 255))
    for k in range(cols * rows):
        x = x0 + 15 + (k % cols) * c; y = y0 + 76 + (k // cols) * c
        rr(d, x + 5, y + 5, x + c - 5, y + c - 5, 10, (238, 240, 244))
        if k == miss and n > k: cross(d, x + c / 2, y + c / 2, c * .22, (n - k) * 1.5, w=9)
        elif n > k: tick(d, x + c / 2, y + c / 2, c * .27, n - k, w=10)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 230
    if si == 0:
        P["aR"] = 85; P["mood"] = "neutral" if t < T(4) else "happy"
        bubble(d, 250, 900, "I'll start when\\nI feel ready", 1, (240, 1010), size=36); cross(d, 250, 900, 80, (t - .5) / .5)
        board(d, 2 + t * 3.2)
    elif si == 1:
        if t < T(17):
            P["mood"] = "neutral"; phone(d, 720, G, .85)
            poly(d, [(680, 1210), (680, 1310), (765, 1260)], RED)
            cross(d, 720, 1260, 120, (t - T(16)) / .4, w=20)
        else: P["mood"] = "happy"; P["aR"] = 85; board(d, clamp((t - T(21)) / .5) if t > T(21) else 0, y0=1030)
    elif si == 2:
        P["mood"] = "happy"
        if t < T(37): tag(d, 700, 1250, "ONE PROMISE", BLU, sc=pop(t, T(28)) * lerp(1.4, .8, ease((t - T(30)) * 2)), size=52)
        else:
            P["phone"] = t < T(43); P["aR"] = 150 if t < T(43) else 60
            tag(d, 700, 1150, "1 CALL BEFORE LUNCH", GRN, sc=pop(t, T(37)), size=38)
            if t > T(43): tag(d, 700, 1290, "10 PAGES BEFORE BED", BLU, sc=pop(t, T(43)), size=38)
    elif si == 3:
        P["mood"] = "happy"; P["aR"] = 85 + 10 * math.sin(t * 8)
        board(d, clamp((t - T(50)) / .4) + (clamp((t - T(56)) / .4) if t > T(56) else 0), y0=960)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 85
        u = 7 * clamp((t - T(60)) / (T(66) - T(60))) if t < T(68) else 7 + 23 * clamp((t - T(68)) / (T(76) - T(68)))
        board(d, max(0, u), x0=480, y0=1010, cols=7, rows=5, c=72)
        if t > T(80): P["aR"] = 150
    elif si == 5:
        P["mood"] = "sad" if t < T(91) else "happy"; P["aR"] = 85
        n = 10 + clamp((t - T(84)) / .4) if t < T(92) else 11 + 4 * clamp((t - T(92)) / 1.0)
        board(d, n, y0=960, miss=10)
    elif si == 6:
        P["mood"] = "neutral" if t < T(103) else "happy"
        if t < T(103): clock(d, 720, 1220, 150, (t - t0) * 260, 1); tag(d, 720, 1430, "STILL WAITING", GRYC, sc=pop(t, T(101)), size=34)
        else:
            P["aR"] = 85; h = ease((t - T(103)) / 1.0)
            for k in range(5):
                u = clamp(h * 5 - k); H = (70 + k * 75) * u; rr(d, 500 + k * 96, G - H, 580 + k * 96, G, 8, GRN)
                if u >= 1: tick(d, 540 + k * 96, G - H + 34, 18, 1, (255, 255, 255), 8)
    elif si == 7: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    draw_char(d, X, G, P)
    confetti(d, t, T(108) + .1, 720, 1100, 5, 90)
    return False
E.setup(SC, world, [T(i) for i in (16, 28, 37, 43, 50, 56, 66, 80, 84, 92, 103)], [T(80), T(108)], hook=True)
'''+END
for i,s in R.items(): open(f'2026-12-20-{i}/render.py','w',encoding='utf-8').write(s)
