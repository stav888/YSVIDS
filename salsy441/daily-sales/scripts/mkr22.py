import re
D='2026-12-22'
src=open('mkr21.py',encoding='utf-8').read()
HEAD=src[src.index("HEAD='''")+8:src.index("'''\nEND")]
END='if __name__ == "__main__": E.main()\n'
EXTRA='''
def box(d, x, y, w, h, label, col=BLU, sc=1.0, size=22):
    if sc <= .02: return
    w *= sc; h *= sc
    rr(d, x - w / 2 + 5, y - h / 2 + 6, x + w / 2 + 5, y + h / 2 + 6, 12, (205, 205, 208))
    rr(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 12, (255, 255, 255), col, 6)
    if label: txt(d, x, y, label, size * sc, col)
def shield(d, x, y, r, col=GRN, sc=1.0):
    if sc <= .02: return
    r *= sc
    poly(d, [(x - r, y - r), (x + r, y - r), (x + r, y + r * .2), (x, y + r * 1.25), (x - r, y + r * .2)], col)
def magnifier(d, x, y, r, sc=1.0):
    if sc <= .02: return
    r *= sc; ci(d, x, y, r, (235, 245, 255), (60, 60, 70), 9); ln(d, [(x + r * .7, y + r * .7), (x + r * 1.7, y + r * 1.7)], (60, 60, 70), 14)
def dollar(d, x, y, r, sc=1.0):
    coin(d, x, y, r, sc)
'''
R={}
R[1]=HEAD+EXTRA+'''SC = [
 ["Tell|h your|s BUYER|b", "what's|b WRONG|b", "with|s IT.|b"],
 ["If|s you|s want|s SALES|g", "PSYCHOLOGY|g that|s", "BOOSTS|h TRUST,|h"],
 ["ADMIT|g one|s SMALL|h", "FLAW|b before|s", "they|s FIND|h it,|s"],
 ["because|s a|s SELLER|h", "who|s ADMITS|g a|s", "WEAKNESS|g is|s", "BELIEVED|g on|s", "everything|s ELSE.|g"],
 ["Say|s something|s like,|s", "this|s is|s NOT|b", "the|s CHEAPEST,|b", "and|s it|s takes|s a|s", "WEEK|h to|s set|s up,|s", "but|s here|s is|s WHY|g", "people|s STAY.|g"],
 ["Now|s your|s", "STRENGTHS|g", "sound|s HONEST|g", "instead|s of|s SOLD.|b"],
 ["HIDE|b every|s FLAW,|b"],
 ["and|s the|s BUYER|h", "starts|s HUNTING|b", "for|s them,|s"],
 ["and|s that|s is|s when|s", "TRUST|b DIES.|b"],
 ["Be|s HONEST|g about|s", "the|s SMALL|h THING,|h"],
 ["and|s they|s BELIEVE|g", "you|s about|s the|s", "BIG|B THING.|B"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 200; bx = 880; showB = True
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    beat = 1 + .1 * abs(math.sin(t * 5))
    if si == 0:
        B["mood"] = "sad"; B["lean"] = 5 * math.sin(t * 7)
        box(d, 545, 1200, 230, 170, "PRODUCT", BLU)
        magnifier(d, 640, 1150, 45 + 4 * math.sin(t * 6))
        tag(d, 545, 1060, "FLAW", RED, sc=pop(t, -1), size=38)
        bubble(d, 760, 900, "Hmm...", 1, (880, 990), size=44)
    elif si == 1:
        P["mood"] = "happy"; shield(d, 545, 1150, 85, BLU, sc=beat)
        if t > A(1, 5): tag(d, 545, 1330, "TRUST", GRN, sc=pop(t, A(1, 5)), size=40)
    elif si == 2:
        box(d, 545, 1230, 230, 170, "PRODUCT", BLU)
        bubble(d, 420, 900, "It is not\\nperfect.", pop(t, A(2, 0)), (230, 1000), size=36)
        if t > A(2, 3): tag(d, 545, 1090, "1 SMALL FLAW", RED, sc=pop(t, A(2, 3)), size=32)
    elif si == 3:
        B["mood"] = "happy"; P["mood"] = "happy"
        shield(d, 545, 1130, 70, GRN, sc=beat * pop(t, A(3, 4)))
        if t > A(3, 4): tag(d, 545, 1290, "BELIEVED", GRN, sc=pop(t, A(3, 4)), size=34)
        for k in range(3):
            if t > A(3, 8) + k * .15: tick(d, 400 + k * 145, 1400, 30, clamp((t - A(3, 8) - k * .15) / .4), GRN, 14)
    elif si == 4:
        P["mood"] = "happy"; P["aR"] = 100
        if t < A(4, 8): bubble(d, 420, 900, "Not the\\ncheapest.", pop(t, A(4, 3)), (240, 1000), size=40)
        elif t < A(4, 12): bubble(d, 420, 900, "Takes a week\\nto set up.", pop(t, A(4, 8)), (240, 1000), size=36)
        if t > A(4, 12): tag(d, 545, 1190, "WHY THEY STAY", GRN, sc=pop(t, A(4, 12)), size=34)
        if t > A(4, 4): tag(d, 545, 1330, "NOT CHEAPEST", RED, sc=pop(t, A(4, 4)), size=26)
        B["mood"] = "happy"
    elif si == 5:
        P["mood"] = "happy"; B["mood"] = "happy"
        for k in range(3):
            if t > A(5, 1) + k * .2: tag(d, 545, 1060 + k * 120, ("STRONG", "HONEST", "TRUSTED")[k], GRN, sc=pop(t, A(5, 1) + k * .2), size=36)
        if t > A(5, 6): coin(d, 545, 1470, 55, pop(t, A(5, 6)))
    elif si == 6:
        B["mood"] = "neutral"; box(d, 545, 1200, 230, 170, "", BLU)
        txt(d, 545, 1200, "?", 100, GRYC)
        if t > A(6, 2): tag(d, 545, 1060, "HIDDEN FLAW", RED, sc=pop(t, A(6, 2)), size=34)
    elif si == 7:
        box(d, 545, 1230, 230, 170, "", BLU); B["mood"] = "sad"
        magnifier(d, 500 + 120 * math.sin(t * 3), 1190, 50, pop(t, A(7, 1)))
        B["look"] = -6 + 12 * math.sin(t * 4)
        if t > A(7, 3): tag(d, 545, 1060, "SEARCHING", RED, sc=pop(t, A(7, 3)), size=32)
    elif si == 8:
        B["mood"] = "sad"; P["mood"] = "sad"
        shield(d, 545, 1150, 85, GRYC, sc=1)
        if t > A(8, 4): cross(d, 545, 1190, 120, (t - A(8, 4)) / .5, w=26)
        if t > A(8, 4): tag(d, 545, 1370, "TRUST DIES", RED, sc=pop(t, A(8, 4)), size=38)
    elif si == 9:
        P["mood"] = "happy"; P["aR"] = 100
        box(d, 545, 1230, 230, 170, "PRODUCT", BLU)
        if t > A(9, 4): tag(d, 545, 1090, "SMALL FLAW", BLU, sc=pop(t, A(9, 4)), size=32)
        if t > A(9, 1): tick(d, 545, 1380, 45, clamp((t - A(9, 1)) / .5), GRN, 16)
    elif si == 10:
        P["mood"] = "happy"; B["mood"] = "happy"; B["aR"] = 110
        u = clamp((t - A(10, 6)) / 1.2)
        shield(d, 545, 1400 - 280 * ease(u), 60 + 90 * ease(u), GRN, sc=1)
        if t > A(10, 6): tag(d, 545, 1470, "BIG TRUST", GRN, sc=pop(t, A(10, 6)), size=38)
        bubble(d, 760, 900, "I believe\\nyou.", pop(t, A(10, 2)), (880, 990), size=38)
    elif si == 11: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(10, 6) + .1, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [A(1, 5), A(2, 3), A(3, 4), A(4, 3), A(4, 8), A(4, 12), A(5, 1), A(6, 2), A(7, 3), A(8, 4), A(9, 4), A(10, 2)], [A(3, 4), A(10, 6)], hook=True)
'''+END
R[2]=HEAD+EXTRA+'''SC = [
 ["You|s DON'T|b NEED|b", "MORE|B PRODUCTS.|B"],
 ["If|s you|s are|s LOOKING|s for|s", "BUSINESS|g SALES|g", "STRATEGIES|g and|s", "OPPORTUNITIES,|g"],
 ["start|s with|s the|s ONE|h", "THING|h you|s ALREADY|g", "SELL,|g"],
 ["because|s most|s OWNERS|h", "ADD|b new|s PRODUCTS|b", "when|s they|s should|s", "SELL|g the|s OLD|h", "one|s BETTER.|g"],
 ["PICK|g ONE|g clear|s", "OFFER|g for|s ONE|g", "kind|s of|s BUYER,|g"],
 ["and|s say|s it|s in|s", "ONE|h SENTENCE,|h"],
 ["WHO|g it|s HELPS|g", "and|s WHAT|g", "CHANGES|g for|s them.|s"],
 ["Then|s tell|s that|s", "SENTENCE|g to|s", "TEN|B PEOPLE|B", "this|s WEEK.|g"],
 ["A|s SHOP|h with|s", "FIFTY|b PRODUCTS|b", "CONFUSES|b everyone,|s"],
 ["but|s a|s SHOP|h with|s", "ONE|g CLEAR|g", "PROMISE|g gets|s", "REMEMBERED,|g"],
 ["and|s REMEMBERED|g is|s", "what|s gets|s PAID.|B"],
 ["So|s BEFORE|h you|s build|s", "anything|s NEW,|b", "SELL|g what|s you|s", "ALREADY|g HAVE.|g"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def shelf(d, n, y=1250, col=BLU, cx=545, sc=1.0, wob=0):
    cols = 5 if n > 6 else max(1, min(n, 3))
    for k in range(n):
        r_ = k // cols; c_ = k % cols
        x = cx - (cols - 1) * 60 * sc + c_ * 120 * sc; yy = y - r_ * 95 * sc
        box(d, x, yy, 100 * sc, 80 * sc, "", [BLU, RED, GRN, YEL, GRYC][(k + 1) % 5], sc=1.0)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 190; bx = 890; showB = True
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    beat = 1 + .1 * abs(math.sin(t * 5))
    if si == 0:
        P["mood"] = "sad"; P["aR"] = 90; B["mood"] = "sad"
        shelf(d, 8, 1330, sc=.9)
        tag(d, 545, 1030, "NEW! NEW! NEW!", RED, sc=pop(t, -1), size=34)
        bubble(d, 330, 880, "More\\nproducts!", 1, (220, 960), size=40)
        cross(d, 545, 1230, 170, (t - .8) / .6, w=24)
    elif si == 1:
        P["mood"] = "neutral"; showB = False
        if t > A(1, 5): tag(d, 545, 1060, "BUSINESS SALES STRATEGY", BLU, sc=pop(t, A(1, 5)), size=28)
        if t > A(1, 9): tag(d, 545, 1190, "OPPORTUNITIES", GRN, sc=pop(t, A(1, 9)), size=34)
        txt(d, 545, 1330, "?", 150 * (1 + .05 * math.sin(t * 6)), GRYC)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 100; showB = False
        box(d, 545, 1200, 260, 190, "YOUR OFFER", GRN, sc=pop(t, A(2, 3)), size=30)
        if t > A(2, 6): tag(d, 545, 1050, "ALREADY YOURS", BLU, sc=pop(t, A(2, 6)), size=30)
    elif si == 3:
        B["mood"] = "happy"
        shelf(d, 3, 1330, sc=1.0)
        if t > A(3, 4): tag(d, 545, 1100, "+ NEW", RED, sc=pop(t, A(3, 4)), size=34); cross(d, 545, 1220, 100, (t - A(3, 5)) / .4, w=18)
        if t > A(3, 10): tag(d, 545, 1440, "SELL THE OLD ONE BETTER", GRN, sc=pop(t, A(3, 10)), size=26)
    elif si == 4:
        P["mood"] = "happy"; showB = True; B["mood"] = "happy"
        box(d, 545, 1230, 320, 230, "1 OFFER", GRN, sc=pop(t, A(4, 0)) , size=40)
        if t > A(4, 8): tag(d, 545, 1060, "1 BUYER", BLU, sc=pop(t, A(4, 8)), size=36)
    elif si == 5:
        P["mood"] = "happy"; P["aR"] = 110; showB = False
        bubble(d, 560, 900, "One\\nsentence.", pop(t, A(5, 4)), (290, 1010), size=48)
        if t > A(5, 5): tick(d, 545, 1250, 60, clamp((t - A(5, 5)) / .5), GRN, 18)
    elif si == 6:
        P["mood"] = "happy"; showB = False
        if t > A(6, 2): tag(d, 600, 1020, "WHO IT HELPS", BLU, sc=pop(t, A(6, 2)), size=34)
        if t > A(6, 5): tag(d, 600, 1160, "WHAT CHANGES", GRN, sc=pop(t, A(6, 5)), size=34)
        if t > A(6, 7): ln(d, [(600, 1220), (600, 1290)], GRYC, 10); poly(d, [(575, 1280), (625, 1280), (600, 1315)], GRYC)
        if t > A(6, 7): coin(d, 600, 1400, 55, pop(t, A(6, 7)))
    elif si == 7:
        P["mood"] = "happy"; showB = False; P["aR"] = 120
        for k in range(10):
            if t > A(7, 5) + k * .08:
                x = 330 + (k % 5) * 110; y = 1180 + (k // 5) * 140
                ci(d, x, y - 35, 20, GRYC); rr(d, x - 18, y - 12, x + 18, y + 45, 10, GRYC)
        if t > A(7, 5): tag(d, 560, 1060, "10 PEOPLE", BLU, sc=pop(t, A(7, 5)), size=38)
    elif si == 8:
        P["mood"] = "sad"; B["mood"] = "sad"; showB = True
        shelf(d, 15, 1370, sc=.62)
        if t > A(8, 5): tag(d, 545, 1060, "50 PRODUCTS", RED, sc=pop(t, A(8, 5)), size=34)
        txt(d, 700, 1000 + 8 * math.sin(t * 8), "?", 120, RED)
    elif si == 9:
        P["mood"] = "happy"; B["mood"] = "happy"
        box(d, 545, 1250, 250, 190, "1 CLEAR\\nPROMISE", GRN, sc=1.0, size=26)
        if t > A(9, 7): heart(d, 545, 1060, 60, sc=beat)
        if t > A(9, 8): tag(d, 545, 1420, "REMEMBERED", GRN, sc=pop(t, A(9, 8)), size=34)
    elif si == 10:
        P["mood"] = "happy"; B["mood"] = "happy"; B["aR"] = 110
        if t > A(10, 3): coin(d, 545, 1150, 85, pop(t, A(10, 3))); tag(d, 545, 1310, "PAID", GRN, sc=pop(t, A(10, 3)), size=44)
    elif si == 11:
        P["mood"] = "happy"; showB = False
        box(d, 545, 1230, 280, 200, "YOUR OFFER", GRN, sc=1.0, size=30)
        if t > A(11, 8): tag(d, 545, 1080, "SELL IT NOW", GRN, sc=pop(t, A(11, 8)), size=36)
    elif si == 12: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(10, 3) + .1, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [A(1, 5), A(1, 9), A(2, 3), A(2, 6), A(3, 4), A(4, 8), A(6, 2), A(6, 5), A(7, 5), A(8, 5), A(9, 8), A(10, 3), A(11, 8)], [A(2, 3), A(10, 3)], hook=True)
'''+END
R[3]=HEAD+EXTRA+'''SC = [
 ["Your|s SIDE|b", "HUSTLE|b has|s", "NO|B REPEAT|B", "BUYERS.|B"],
 ["If|s you|s want|s to|s go|s", "from|s SIDE|g HUSTLE|g", "to|s STEADY|g INCOME,|g"],
 ["STOP|b selling|s", "ONE|h TIME|h JOBS,|b"],
 ["and|s TURN|g them|s into|s", "a|s MONTHLY|g", "SERVICE.|g"],
 ["A|s ONE|h TIME|h JOB|h", "pays|s you|s ONCE,|b"],
 ["and|s then|s you|s must|s", "FIND|h a|s NEW|h", "CUSTOMER,|h"],
 ["so|s you|s start|s from|s", "ZERO|b every|s", "MONTH.|b"],
 ["Instead,|s offer|s to|s", "HANDLE|g it|s EVERY|g", "MONTH|g for|s a|s", "FIXED|h PRICE,|h"],
 ["like|s CLEANING,|g", "EDITING,|g", "or|s taking|s care|s of|s", "their|s SOCIAL|g POSTS.|g"],
 ["FIVE|B customers|s", "PAYING|g a|s", "HUNDRED|g dollars|s", "a|s MONTH|g"],
 ["is|s FIVE|g HUNDRED|g", "DOLLARS|g you|s", "ALREADY|h KNOW|h", "about|s before|s", "the|s MONTH|h BEGINS.|h"],
 ["That|s is|s how|s a|s", "HUSTLE|g becomes|s", "INCOME.|g"],
 ["Follow|s for|s more", "money|g rules.|g"],
]
def person(d, x, y, col=GRYC, sc=1.0):
    ci(d, x, y - 36 * sc, 20 * sc, col); rr(d, x - 18 * sc, y - 12 * sc, x + 18 * sc, y + 45 * sc, 10, col)
def cal(d, x, y, n, sc=1.0, col=BLU):
    rr(d, x - 90 * sc, y - 70 * sc, x + 90 * sc, y + 70 * sc, 12, (255, 255, 255), col, 5)
    rr(d, x - 90 * sc, y - 70 * sc, x + 90 * sc, y - 38 * sc, 12, col)
    txt(d, x, y + 12 * sc, str(n), 56 * sc, DRK)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 190; bx = 890; showB = True
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    beat = 1 + .1 * abs(math.sin(t * 5))
    if si == 0:
        P["mood"] = "sad"; showB = True; B["mood"] = "neutral"
        tag(d, 545, 1060, "ONE-TIME JOB", RED, sc=pop(t, -1), size=34)
        coin(d, 545, 1230, 70, 1)
        bx = 900 + 400 * ease((t - .5) / 1.2); B["col"] = GREY
        bubble(d, 760, 900, "Thanks,\\nbye!", pop(t, .3), (880, 990), size=40)
    elif si == 1:
        P["mood"] = "happy"; showB = False
        if t > A(1, 6): tag(d, 545, 1050, "SIDE HUSTLE", GRYC, sc=pop(t, A(1, 6)), size=34)
        if t > A(1, 9): ln(d, [(545, 1110), (545, 1200)], GRYC, 10); poly(d, [(515, 1190), (575, 1190), (545, 1230)], GRYC)
        if t > A(1, 9): tag(d, 545, 1310, "STEADY INCOME", GRN, sc=pop(t, A(1, 9)), size=36)
    elif si == 2:
        P["mood"] = "neutral"; showB = False
        tag(d, 545, 1150, "ONE TIME JOBS", RED, sc=1, size=38)
        if t > A(2, 3): cross(d, 545, 1150, 190, (t - A(2, 3)) / .4, w=22)
    elif si == 3:
        P["mood"] = "happy"; showB = False
        for k in range(3):
            if t > A(3, 4) + k * .25: cal(d, 330 + k * 215, 1180, k + 1, sc=pop(t, A(3, 4) + k * .25) * .8, col=GRN)
        if t > A(3, 6): tag(d, 545, 1420, "MONTHLY SERVICE", GRN, sc=pop(t, A(3, 6)), size=34)
    elif si == 4:
        showB = True; B["mood"] = "neutral"; bx = 900
        coin(d, 545, 1230, 70, pop(t, A(4, 5))) 
        tag(d, 545, 1060, "PAID ONCE", RED, sc=pop(t, A(4, 5)), size=36)
    elif si == 5:
        P["mood"] = "sad"; showB = False
        for k in range(4):
            if t > A(5, 4) + k * .12: person(d, 330 + k * 125, 1150, [GRYC, GRYC, GRYC, YEL][k])
        txt(d, 545, 1300, "?", 130 + 6 * math.sin(t * 7), RED)
        if t > A(5, 7): tag(d, 545, 1420, "NEW CUSTOMER", RED, sc=pop(t, A(5, 7)), size=32)
    elif si == 6:
        P["mood"] = "sad"; showB = False
        tag(d, 545, 1100, "$0", RED, sc=pop(t, A(6, 4)), size=90)
        if t > A(6, 5): clock(d, 545, 1330, 80, (t - A(6, 5)) * 220, pop(t, A(6, 5)))
    elif si == 7:
        P["mood"] = "happy"; showB = True; B["mood"] = "happy"; B["aR"] = 110
        bubble(d, 750, 900, "Every month,\\nfixed price?", pop(t, A(7, 0)), (880, 990), size=32)
        if t > A(7, 3): cal(d, 545, 1160, "1", sc=pop(t, A(7, 3)), col=GRN)
        if t > A(7, 8): tag(d, 545, 1320, "FIXED PRICE", GRN, sc=pop(t, A(7, 8)), size=36)
    elif si == 8:
        P["mood"] = "happy"; showB = False
        for w_, s, c, y in ((1, "CLEANING", BLU, 1040), (2, "EDITING", GRN, 1180), (9, "SOCIAL POSTS", RED, 1320)):
            if t > A(8, w_): tag(d, 600, y, s, c, sc=pop(t, A(8, w_)), size=40)
    elif si == 9:
        P["mood"] = "happy"; showB = False
        for k in range(5):
            if t > A(9, 0) + k * .15: person(d, 360 + k * 110, 1120, GRN); tag(d, 360 + k * 110, 1230, "$100", GRN, sc=pop(t, A(9, 0) + k * .15), size=22)
        if t > A(9, 7): tag(d, 545, 1380, "PER MONTH", BLU, sc=pop(t, A(9, 7)), size=34)
    elif si == 10:
        P["mood"] = "happy"; showB = False
        if t > A(10, 1): tag(d, 545, 1100, "$500", GRN, sc=pop(t, A(10, 1)) * 1.0, size=100)
        if t > A(10, 6): tag(d, 545, 1300, "KNOWN IN ADVANCE", BLU, sc=pop(t, A(10, 6)), size=30)
        if t > A(10, 8): cal(d, 545, 1440, "1", sc=pop(t, A(10, 8)) * .6, col=GRN)
    elif si == 11:
        P["mood"] = "happy"; showB = False; P["aR"] = 130
        u = ease((t - A(11, 4)) / 1.0)
        for k in range(3): rr(d, 330 + k * 110, G - (60 + 110 * k) * (.2 + .8 * u), 410 + k * 110, G, 8, GRN)
        if t > A(11, 6): tag(d, 545, 1100, "INCOME", GRN, sc=pop(t, A(11, 6)), size=44)
        coin(d, 800, 1300, 60, pop(t, A(11, 6)))
    elif si == 12: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, A(10, 1) + .1, 545, 1100, 5, 90)
    return False
E.setup(SC, world, [A(1, 6), A(1, 9), A(2, 3), A(3, 4), A(4, 5), A(5, 7), A(6, 4), A(7, 3), A(7, 8), A(8, 1), A(8, 9), A(9, 7), A(10, 1), A(10, 6), A(11, 6)], [A(10, 1), A(11, 6)], hook=True)
'''+END
for i,s in R.items(): open(f'{D}-{i}/render.py','w',encoding='utf-8').write(s)
