import sys, os, math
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
SC = [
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
        bubble(d, 270, 890, "How are you\ntoday?", 1, (290, 1010), size=40)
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
if __name__ == "__main__": E.main()
