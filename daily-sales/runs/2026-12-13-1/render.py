import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
SC = [
 ["Never|b argue|b with|s a|s buyer.|h", "You|s can|s win|g the|s argument|h", "and|s still|s LOSE|b the|s sale.|i"],
 ["When|s they|s push|h back,|h", "AGREE|g first.|i"],
 ["Too|s busy?|h", "I|s get|s it.|i", "My|s best|g clients|h were|s busy|s too.|i"],
 ["Already|s have|s a|s supplier?|h", "Great.|g", "That|s means|s you|s already", "see|s the|s VALUE.|g"],
 ["Agreeing|g lowers|s their|s guard.|i", "Arguing|b builds|s a|s WALL.|b"],
 ["Then|s ask|s one|s simple|h question.|i", "If|s I|s could|s save|s you|s time,|h", "would|s you|s take|s a|s look?|i"],
 ["AGREE.|g", "REDIRECT.|h", "CLOSE.|B"],
 ["Fight|b the|s buyer,|h", "and|s you|s BOTH|b lose.|i"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
G = E.GROUND
BUY = {"col": ORANGE, "hair": (95,60,30)}
def wall(d, x, s):
    if s <= .02: return
    h = 330*s
    for r in range(6):
        y0 = G - (r+1)*h/6
        off = 0 if r % 2 == 0 else 35
        for k in range(-2, 3):
            x0 = x - 105 + k*70 + off
            if x0 < x - 105 or x0 + 66 > x + 105: continue
            rr(d, x0, y0+3, x0+66, y0+h/6-3, 4, (178, 82, 60))
def world(d, t, si, t0):
    P = {"aL":25,"aR":25}; X=260; light=False
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral")
    bx = 820
    if si == 0:
        if t < T(12):
            draw_char(d, bx, G, dict(B, aL=60+30*math.sin(t*8), mood="sad"))
            P["aR"] = 70 + 40*math.sin(t*9); P["look"] = 6; P["mood"] = "neutral"
            if T(1) < t < T(7): bubble(d, 300, 900, "You're wrong!", pop(t, T(1)), (280, 1020), size=40)
            if T(3) < t < T(7): bubble(d, 800, 830, "No, YOU are!", pop(t, T(3)), (820, 1010), size=40)
            if t > T(7): tag(d, 260, 960, "I WIN!", GRN, sc=pop(t, T(7)), size=44); P["aL"] = 150; P["mood"] = "happy"
        else:
            X2, sw = walk(t, T(12), T(14)+.6, bx, 1300)
            draw_char(d, X2, G, dict(B, swing=sw, look=6, mood="sad"))
            P["mood"] = "sad"; P["look"] = 6
            tag(d, 600, 960, "SALE LOST", RED, sc=pop(t, T(12)), size=46)
    elif si == 1:
        draw_char(d, bx, G, dict(B, aL=95, aR=95, mood="sad"))
        if t > T(15): bubble(d, 800, 850, "No thanks.", pop(t, T(15)), (820, 1010), size=42)
        P["look"] = 6
        if t > T(19):
            P["mood"] = "happy"; P["aR"] = 70
            tag(d, 300, 960, "AGREE", GRN, sc=pop(t, T(19)), size=46)
    elif si == 2:
        draw_char(d, bx, G, dict(B, mood="neutral" if t < T(26) else "happy"))
        P["look"] = 6
        if t < T(26):
            bubble(d, 800, 880, "Too busy!", pop(t, T(21)), (820, 1010), size=44)
            if t > T(23): bubble(d, 300, 920, "I get it.", pop(t, T(23)), (280, 1020), size=44); P["mood"] = "happy"; P["aR"] = 60
        else:
            clock(d, 545, 1130, 85, (t - t0)*300, pop(t, T(26)))
            tag(d, 545, 960, "BEST CLIENTS", GRN, sc=pop(t, T(27)), size=36)
    elif si == 3:
        draw_char(d, bx, G, dict(B, mood="neutral" if t < T(41) else "happy"))
        P["look"] = 6
        if t < T(37): bubble(d, 790, 880, "I have a supplier.", pop(t, T(32)), (820, 1010), size=36)
        if t > T(36) and t < T(41): bubble(d, 300, 920, "Great!", pop(t, T(36)), (280, 1020), size=46); P["mood"] = "happy"; P["aR"] = 150
        if t > T(41):
            coin(d, 545, 1150, 70, pop(t, T(41))); tag(d, 545, 1000, "VALUE", GRN, sc=pop(t, T(42)), size=42); P["mood"] = "happy"
    elif si == 4:
        if t < T(48):
            draw_char(d, bx, G, dict(B, mood="neutral" if t < T(46) else "happy", aL=25, aR=25))
            P["mood"] = "happy"; P["look"] = 6
            if t > T(46): tag(d, 820, 960, "GUARD DOWN", GRN, sc=pop(t, T(46)), size=34)
        else:
            draw_char(d, bx, G, dict(B, mood="sad", aL=95, aR=95))
            wall(d, 545, ease((t - T(49))/.4))
            tag(d, 545, 1060, "WALL", RED, sc=pop(t, T(51)), size=44)
            P["mood"] = "sad"; P["look"] = 6
    elif si == 5:
        draw_char(d, bx, G, dict(B, mood="neutral" if t < T(65) else "happy"))
        P["look"] = 6; P["aR"] = 60
        if t > T(57) and t < T(64): bubble(d, 330, 900, "Save you time?", pop(t, T(57)), (280, 1020), size=42)
        if t > T(64): bubble(d, 790, 880, "Hmm... sure!", pop(t, T(64)), (820, 1010), size=42, thought=True)
    elif si == 6:
        draw_char(d, bx, G, dict(B, mood="happy", aL=25, aR=70 if t > T(70) else 25))
        for k, (w, lab, col) in enumerate(((68, "1  AGREE", GRN), (69, "2  REDIRECT", BLU), (70, "3  CLOSE", DRK))):
            tag(d, 545, 960 + k*105, lab, col, sc=pop(t, T(w)), size=36)
        P["mood"] = "happy"; P["look"] = 6; P["aR"] = 25
        if t > T(70): tag(d, 545, 1290, "DEAL", YEL, sc=pop(t, T(70)+.2), size=40)
    elif si == 7:
        X = 400
        draw_char(d, 680, G, dict(B, mood="sad", aL=110 + 20*math.sin(t*10), aR=110))
        P["mood"] = "sad"; P["look"] = 6; P["aR"] = 110 + 20*math.sin(t*10 + 1); P["aL"] = 110
        if t > T(76): pass
    elif si == 8: X = 540; P["aR"] = 140 + 25*math.sin((t - t0)*8)
    draw_char(d, X, G, P)
    if si == 7:
        tag(d, 540, 960, "FIGHT", RED, sc=pop(t, T(71)), size=40)
        cross(d, 540, 1200, 190, (t - T(76))/.5, w=26)
    confetti(d, t, T(70)+.15, 545, 1000, 1, 90)
    return light
E.setup(SC, world, [T(i) for i in (1, 3, 7, 12, 15, 19, 21, 23, 26, 32, 36, 41, 46, 49, 51, 57, 64, 68, 69, 70, 71, 76)], [T(12), T(70)])
if __name__ == "__main__": E.main()
