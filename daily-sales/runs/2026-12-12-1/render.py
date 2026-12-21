import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["Most|s salespeople|h", "never|b lose|b the|s sale.|h", "They|s just|s never|i", "ASK|g for|s it.|i"],
 ["They|s pitch.|b", "They|s explain.|b", "They|s answer|s every|s question.|h"],
 ["Then|s they|s wait|i for|s the|s buyer|h", "to|s say|s YES.|g"],
 ["Buyers|h don't|b do|s that.|i", "They|s wait|s for|s YOU|B", "to|s lead.|g"],
 ["So|s stop|b hinting.|i", "ASK.|B"],
 ["Do|s you|s want|s the|s blue|h one,|s", "or|s the|s black|h one?|s"],
 ["Should|s we|s start|s", "MONDAY,|g or|s FRIDAY?|g"],
 ["Then|s stop|b talking.|i", "The|s first|s one|s who|s speaks", "LOSES.|b"],
 ["Silence|h feels|s heavy.|i", "Let|s it|s SIT.|g"],
 ["A|s closer|g asks|s five|g times.|i", "A|s talker|b never|s asks|s once.|i"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95,60,30)}
def box(d, x, y, s, col, lab):
    if s <= .02: return
    rr(d, x-110*s, y-110*s, x+110*s, y+110*s, 16*s, col)
    ln(d, [(x-110*s, y-40*s), (x+110*s, y-40*s)], (255,255,255), 6*s)
    txt(d, x, y+30*s, lab, 40*s, (255,255,255))
def cal(d, x, y, s, lab, col):
    if s <= .02: return
    rr(d, x-120*s, y-120*s, x+120*s, y+120*s, 18*s, (255,255,255), DRK, 6*s)
    rr(d, x-120*s, y-120*s, x+120*s, y-50*s, 18*s, col)
    txt(d, x, y+30*s, lab, 44*s, DRK)
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; X=260; me=True; light=False
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    bx = 820
    if si == 0:
        draw_char(d, bx, G, dict(B, aR=70))
        coin(d, 950, 1170, 42, pop(t, T(2)))
        P["mood"] = "happy" if t < T(6) else "neutral"; P["look"] = 6
        if t > T(8): tag(d, 540, 1000, "NEVER ASKED", RED, sc=pop(t, T(8)), size=44)
    elif si == 1:
        draw_char(d, bx, G, dict(B, mood="neutral" if t < T(17) else "sad"))
        P["aR"] = 70 + 40*math.sin(t*9); P["look"] = 6; P["aL"] = 40
        cur = [(w, s) for w, s in ((12, "Blah blah..."), (14, "Features..."), (16, "And also...")) if t > T(w)]
        if cur: bubble(d, 470, 930, cur[-1][1], pop(t, T(cur[-1][0])), (300, 1020), size=42)
        for k in range(3):
            if t > T((12, 14, 16)[k]) + .2: tag(d, 640, 1210 - k*70, ("PITCH", "EXPLAIN", "ANSWER")[k], GRYC, sc=pop(t, T((12,14,16)[k])+.2), size=30)
    elif si == 2:
        draw_char(d, bx, G, B)
        clock(d, 560, 1020, 110, (t - t0)*220, pop(t, t0))
        P["mood"] = "neutral"; P["look"] = 6; P["aL"] = P["aR"] = 10
        if t > T(26): bubble(d, 850, 900, "...", pop(t, T(26)), (830, 1000), size=60, thought=True)
    elif si == 3:
        draw_char(d, bx, G, dict(B, aL=25, aR=95, look=-6))
        u = ease((t - T(36))/.4)
        if t > T(36):
            ln(d, [(700, 1120), (lerp(700, 430, u), 1120)], GRN, 16)
            poly(d, [(lerp(700,430,u)-40, 1120), (lerp(700,430,u)+5, 1085), (lerp(700,430,u)+5, 1155)], GRN)
            tag(d, 270, 960, "YOU LEAD", GRN, sc=pop(t, T(38)), size=40)
        P["mood"] = "neutral" if t < T(38) else "happy"; P["look"] = 6
    elif si == 4:
        X = 540; dimmer(d, ease((t - t0)/.25)*.6); light = True
        poly(d, [(470,820),(610,820),(800,G+10),(280,G+10)], (255,230,120,80)); P["aR"] = 130
    elif si == 5:
        draw_char(d, bx+60, G, dict(B, look=-6 if t < T(49) else 6, mood="happy" if t > T(51) else "neutral"))
        box(d, 560, 1050, pop(t, T(47))*(1.08 if T(47) < t < T(49) else 1), BLU, "BLUE")
        box(d, 560, 1330, pop(t, T(51))*(1.08 if t > T(51) else 1), DRK, "BLACK")
        P["aR"] = 85; P["look"] = 6
    elif si == 6:
        draw_char(d, bx+60, G, dict(B, mood="happy"))
        cal(d, 520, 1040, pop(t, T(56)), "MON", GRN); cal(d, 520, 1320, pop(t, T(58)), "FRI", BLU)
        P["aR"] = 85; P["look"] = 6
    elif si == 7:
        draw_char(d, bx, G, dict(B, mood="neutral", look=-6))
        P["mood"] = "neutral"; P["look"] = 6
        if t > T(60):
            s = pop(t, T(60)); rr(d, 260-40*s, 1133-9*s, 260+40*s, 1133+9*s, 4, DRK)
            tag(d, 260, 960, "ZIP IT", DRK, sc=s, size=34)
        if t > T(66): bubble(d, 820, 900, "Hmm...", pop(t, T(66)), (820, 1000), size=48, thought=True)
    elif si == 8:
        u = ease((t - t0)/.5)
        draw_char(d, bx, G, dict(B, mood="neutral" if t < T(72) else "happy", aR=25 if t < T(72) else 140))
        if t < T(72): rr(d, 420, lerp(800, 960, u), 660, lerp(800, 960, u)+150, 20, GRYC)
        if t < T(72): txt(d, 540, lerp(800, 960, u)+75, "SILENCE", 44, (255,255,255))
        P["mood"] = "neutral"; P["look"] = 6
        if t > T(72):
            bubble(d, 820, 900, "Okay. Let's do it!", pop(t, T(72)), (820, 1000), size=46)
            P["mood"] = "happy"; P["aL"] = P["aR"] = 150
    elif si == 9:
        X = 270
        for k in range(5):
            tag(d, 650, 1380 - k*90, f"ASK #{k+1}", GRN, sc=pop(t, T(76)+.14*k), size=36)
        P["mood"] = "happy"; P["aR"] = 140 if t < T(79) else 25
        if t > T(79):
            draw_char(d, 880, G, dict(col=GREY, hair=(40,40,44), mood="sad", aL=10, aR=10))
            tag(d, 880, 960, "ASKS: 0", RED, sc=pop(t, T(81)), size=40)
    elif si == 10: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8)
    draw_char(d, X, G, P)
    confetti(d, t, T(72)+.1, 700, 1000, 1, 90); confetti(d, t, T(78), 650, 1000, 2, 80)
    return light
E.setup(SC, world, [T(i) for i in (2, 8, 12, 14, 16, 26, 36, 47, 51, 56, 58, 60, 66, 72, 76, 81)], [T(42), T(72)])
if __name__ == "__main__": E.main()
