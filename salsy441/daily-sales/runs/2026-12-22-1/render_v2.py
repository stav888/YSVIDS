"""2026-12-22-1 stick-v2: tell the buyer the flaw first. Trust meter between seller and buyer."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stick"))
import stick
from stick import *
stick.setup(sys.argv[1], [], None, "FOLLOW FOR MORE SALES RULES", sys.argv[2] if len(sys.argv) > 2 else "ffmpeg")

import re as _re
def F(*ws, after=0.0):
    toks = [_re.sub(r"[^a-z0-9$']", "", x["w"].lower()) for x in stick.WORDS]
    for i in range(len(toks) - len(ws) + 1):
        if stick.WORDS[i]["t"] >= after and toks[i:i + len(ws)] == [w.lower() for w in ws]: return stick.WORDS[i]["t"]
    raise SystemExit("phrase not found: %s" % (ws,))

A, B, C, D, E = 0.0, F("admit"), F("say","it","like"), F("hide"), F("be","honest")
stick.SCENES = [
 (A, "SALES PSYCHOLOGY", ["TELL THE BUYER", "THE FLAW FIRST"], "THEY WILL FIND IT ANYWAY"),
 (B, "ADMIT ONE SMALL FLAW", ["THEY BELIEVE", "EVERYTHING ELSE"], ""),
 (C, "SAY IT LIKE THIS", ["NOT THE", "CHEAPEST."], "TAKES A WEEK TO SET UP"),
 (D, "HIDE EVERY FLAW", ["BUYER STARTS", "HUNTING"], "THAT IS WHEN TRUST DIES"),
 (E, "ONE RULE", ["SMALL FLAW.", "BIG TRUST."], "")]
G = 1300; SX, BX = 230, 850
def trust(t):
    if t < B: return 0.45
    if t < F("because"): return lerp(0.45, 0.95, ease((t - B) / 2.5))
    if t < D: return 0.95
    if t < F("trust","dies"): return lerp(0.95, 0.08, ease((t - D) / 5.5))
    return lerp(0.08, 1.0, ease((t - E) / 2.0))
def world(d, t):
    ground(d, G)
    figure(d, SX, G, hair=True, k=1.5, hold="phone"); txt(d, SX, G + 60, "YOU", 28)
    figure(d, BX, G, k=1.5, cheer=1.0 if t > E + 2 else 0.0); txt(d, BX, G + 60, "BUYER", 28, GREY)
    # trust meter
    v = trust(t); x0, x1, y = 160, 920, 880
    txt(d, 540, y - 70, "TRUST", 30, GREY)
    rrect(d, x0, y - 24, x1, y + 24, 14, 4)
    if v > 0.02: rrect(d, x0 + 6, y - 18, x0 + 6 + (x1 - x0 - 12) * v, y + 18, 10, 2, WHITE, fill=WHITE)
    if B <= t < D:
        k = ease((t - B) / 0.3); tag(d, SX, G - 330 - (1 - k) * 20, "SMALL FLAW", 32)
    if C <= t < D: tag(d, 540, 1050, "NOT THE CHEAPEST", 30)
    if D <= t < E:   # buyer hunts with a magnifier
        mx = BX - 120 + math.sin(t * 5) * 25; circ(d, mx, G - 150, 36, 5); line(d, [(mx + 26, G - 124), (mx + 62, G - 90)], 7)
        if t > F("and","that"): tag(d, 540, 1050, "TRUST DIES", 34)
    if t >= E: tag(d, BX, G - 360, "BELIEVED", 32)
stick.WORLD = world
if __name__ == "__main__": stick.main()
