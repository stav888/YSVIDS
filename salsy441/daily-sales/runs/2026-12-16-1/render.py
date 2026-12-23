import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
import engine as E
G = E.GROUND
SC = [
 ["You|s gave|s the|s PERFECT|g PITCH,|h", "they|s LOVED|g it,|s", "and|s then|s they|s said,|s", "\"I|s need|s to|s run|s it", "by|s my|s BOSS.\"|b"],
 ["That|s means|s you|s SOLD|h", "to|s the|s WRONG|b PERSON.|b"],
 ["Before|s you|s present|s ANYTHING,|h", "ask|s ONE|g simple|s question,|i", "\"WHO|b else|h is|s part", "of|s this|s DECISION?\"|g"],
 ["Then|s get|s EVERY|g DECISION|h MAKER|h", "in|s the|s ROOM|g or|s on|s the|s CALL,|g", "because|s a|s buyer|s who|s CANNOT|b say|s YES|g", "can|s only|s say|s NO,|b", "or|s MAYBE|b LATER.|b"],
 ["NEVER|b let|s someone|s else", "CARRY|h your|s pitch|s UPSTAIRS,|h", "because|s they|s will|s tell|s it", "WORSE|b than|s you.|i"],
 ["Find|s the|s person|s who", "SIGNS|g THE|g CHECK,|g", "and|s SELL|B to|s them|s directly.|i"],
 ["Follow|s for|s more", "sales|g rules.|g"],
]
BUY = {"col": ORANGE, "hair": (95, 60, 30)}
BOSS = {"col": GREY, "hair": (170, 170, 175)}
def world(d, t, si, t0):
    P = {"aL": 25, "aR": 25, "look": 6, "mood": "neutral"}; X = 260; bx = 820
    B = dict(BUY, aL=25, aR=25, look=-6, mood="neutral"); boss = None
    if si == 0:
        P["mood"] = "happy"; P["aR"] = 120
        if t > T(6): B["mood"] = "happy"; B["aR"] = 140
        if T(6) < t < T(12): bubble(d, 830, 930, "Love it!", pop(t, T(6)), (830, 1020), size=40)
        if t > T(12): B["mood"] = "neutral"; B["aR"] = 25; bubble(d, 760, 925, "Let me ask my boss...", pop(t, T(12)), (830, 1020), size=34); P["mood"] = "neutral"; P["aR"] = 25
    elif si == 1:
        P["mood"] = "sad"; P["aL"] = P["aR"] = 10
        if t > T(26): tag(d, 820, 960, "WRONG PERSON", RED, sc=pop(t, T(26)), size=36)
    elif si == 2:
        P["mood"] = "happy"; P["aR"] = 70
        if t > T(32): tag(d, 545, 1150, "ASK FIRST", BLU, sc=pop(t, T(32)), size=34)
        if t > T(36): bubble(d, 330, 930, "Who else decides?", pop(t, T(36)), (280, 1020), size=36)
    elif si == 3:
        P["mood"] = "happy"; bx = 570
        boss = dict(BOSS, aL=25, aR=25, look=-6, mood="neutral")
        bxx, sw = walk(t, t0, t0 + 1.2, 1250, 870); boss["swing"] = sw; boss["x"] = bxx
        if T(46) < t < T(65): tag(d, 800, 960, "DECISION MAKER", GRN, sc=pop(t, T(46)), size=30)
        if T(65) < t < T(67): tag(d, 570, 950, "NO", RED, sc=pop(t, T(65)), size=48); B["mood"] = "sad"
        if t > T(67): tag(d, 570, 950, "MAYBE LATER", GRYC, sc=pop(t, T(67)), size=34); B["mood"] = "sad"
    elif si == 4:
        P["mood"] = "sad"
        bx, sw = walk(t, T(73), T(76), 820, 1260); B["swing"] = sw; B["look"] = 6
        if t > T(73) and bx < 1150: tag(d, bx, 960, "YOUR PITCH", BLU, sc=pop(t, T(73)), size=28)
        if t > T(80): bubble(d, 700, 1000, "Uh... it was nice?", pop(t, T(80)), (900, 1100), size=34)
        if t > T(82): tag(d, 700, 1140, "WORSE", RED, sc=pop(t, T(82)), size=44)
    elif si == 5:
        P["mood"] = "happy"; P["aR"] = 110
        boss = dict(BOSS, aL=25, aR=25, look=-6, mood="neutral", x=820)
        if t > T(89): tag(d, 545, 960, "SIGNS THE CHECK", GRN, sc=pop(t, T(89)), size=34)
        if t > T(93): boss["mood"] = "happy"; boss["aR"] = 150; bubble(d, 830, 1060, "Deal!", pop(t, T(93)), (830, 1110), size=42); coin(d, 545, 1250, 50, pop(t, T(93) + .2))
    elif si == 6: X = 540; P["aR"] = 140 + 25 * math.sin((t - t0) * 8); P["look"] = 0; P["mood"] = "happy"
    if si < 6 and si != 5 and bx < 1200: draw_char(d, bx, G, B)
    if boss: draw_char(d, boss.pop("x"), G, boss)
    draw_char(d, X, G, P)
    confetti(d, t, T(93) + .15, 545, 1100, 2, 90)
    return False
E.setup(SC, world, [T(i) for i in (6, 12, 26, 32, 36, 46, 65, 67, 73, 80, 82, 89, 93)], [T(26), T(93)])
if __name__ == "__main__": E.main()
