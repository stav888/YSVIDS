import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
 ["Most|s salespeople|s WAIT|h for", "one|s GIANT|b YES|b", "at|s the|s VERY|s END,|h", "and|s then|s they|s wonder|s why", "the|s buyer|s suddenly|s FREEZES|b UP.|b"],
 ["The|s BIG|g YES|g is|s built", "from|s SMALL|h ONES,|h", "so|s start|s with|s EASY|g questions", "they|s will|s ALWAYS|g agree|s with.|s"],
 ["\"Do|s you|s want|s to|s SAVE|g TIME,|g", "is|s your|s team|s STRETCHED|h THIN,|h", "would|s it|s help|s if|s this", "was|s done|s by|s FRIDAY?\"|g"],
 ["EVERY|g small|s YES|g makes", "the|s NEXT|h one|s EASIER,|h", "because|s people|s like|s to|s stay", "CONSISTENT|B with|s what", "they|s already|s said.|s"],
 ["So|s STACK|B the|s YESES|g", "from|s the|s very|s FIRST|h MINUTE,|h", "and|s by|s the|s time|s you", "ask|s for|s the|s CLOSE,|h", "saying|s YES|g feels|s completely", "NATURAL|g to|s them.|s"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
def yes_stack(d, x, n, sc_last=1):
    for k in range(n): tag(d, x, G - 50 - k * 72, "YES", GRN, sc=sc_last if k == n - 1 else 1, size=34)
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); showB = True
    if si == 0:
        P["mood"] = "happy"; P["aR"] = 120
        if t > T(5): bubble(d, 420, 920, "So... wanna buy?", pop(t, T(5)), (290, 1020), size=36)
        if t > T(18):
            B["aL"] = B["aR"] = 0; B["mood"] = "sad"; P["mood"] = "neutral"; P["aR"] = 25
            tag(d, 820, 950, "FROZEN", (90, 160, 210), sc=pop(t, T(18)), size=36)
    elif si == 1:
        showB = False; X = 260; P["mood"] = "happy"
        n = 0 if t < T(27) else min(5, int((t - T(27)) * 4) + 1)
        for k in range(n):
            rr(d, 560 + k * 80, G - 60 * (k + 1), 640 + k * 80, G, 8, (38 + k * 8, 140, 80))
        if t > T(23): tag(d, 840, 1080, "BIG YES", GRN, sc=pop(t, T(23)), size=40)
        if t > T(32): tag(d, 700, 1300 - 330, "EASY QUESTIONS", BLU, sc=pop(t, T(32)), size=30)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 70
        qs = [(T(39), "Save time?"), (T(45), "Team stretched?"), (T(50), "Done by Friday?")]
        ans = [T(44), T(49), T(58)]
        k = max(i for i, (tt, s) in enumerate(qs) if t >= tt - .05) if t >= T(39) - .05 else -1
        if k >= 0: bubble(d, 380, 900, qs[k][1], pop(t, qs[k][0]), (290, 1020), size=34)
        na = sum(1 for a in ans if t >= a)
        if na: B["mood"] = "happy"; B["aR"] = 120; bubble(d, 830, 930, "Yes!", pop(t, ans[na - 1]), (830, 1020), size=42)
        if na: tag(d, 545, 1380, "YES x%d" % na, GRN, sc=pop(t, ans[na - 1]), size=36)
    elif si == 3:
        showB = False; X = 260; P["mood"] = "happy"
        steps = [T(59), T(61), T(64), T(72), T(76)]
        for k, s in enumerate(steps):
            if t > s: tag(d, 560 + k * 90, 1400 - k * 90, "yes", GRN, sc=pop(t, s), size=30)
        if t > T(72): tag(d, 730, 1000, "CONSISTENT", BLU, sc=pop(t, T(72)), size=34)
    elif si == 4:
        P["mood"] = "happy"; bx = 860
        n = 0 if t < T(79) else min(6, int((t - T(79)) * 2.5) + 1)
        if t < T(95): yes_stack(d, 560, n)
        if T(95) < t < T(97): bubble(d, 560, 1130, "Shall we start?", pop(t, T(95)), (330, 1080), size=34)
        if t > T(97): B["mood"] = "happy"; B["aR"] = 150; bubble(d, 560, 1130, "YES!", pop(t, T(97)), (800, 1080), size=46); coin(d, 560, 1320, 50, pop(t, T(97) + .2))
        elif t > T(79): B["mood"] = "happy"
    elif si == 5: X = 540; showB = False; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if showB and bx < 1200: draw_char(d, bx, G, B)
    draw_char(d, X, G, P)
    confetti(d, t, T(97) + .15, 600, 1100, 4, 90)
    return False
E.setup(SC, world, [T(i) for i in (5, 18, 23, 27, 32, 44, 49, 58, 59, 61, 64, 72, 76, 95, 97)], [T(18), T(97)])
if __name__ == "__main__": E.main()
