import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
SC = [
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
