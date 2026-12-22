"""2026-12-22-2 stick-v2: you don't need more products. Boxes = products."""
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

A, B, C, D, E, F = 0.0, F("start"), F("pick"), F("then","tell"), F("a","shop"), F("follow")
stick.SCENES = [
 (A, "BUSINESS SALES STRATEGY", ["YOU DON'T NEED", "MORE PRODUCTS"], ""),
 (B, "START WITH WHAT YOU SELL", ["ONE CLEAR OFFER"], "FOR ONE KIND OF BUYER"),
 (C, "SAY IT IN", ["ONE SENTENCE"], "WHO IT HELPS. WHAT CHANGES."),
 (D, "THIS WEEK", ["TELL TEN PEOPLE"], ""),
 (E, "FIFTY PRODUCTS OR ONE PROMISE", ["REMEMBERED", "GETS PAID"], ""),
 (F, "BEFORE YOU BUILD ANYTHING NEW", ["SELL WHAT", "YOU HAVE"], "")]
G = 1250
def box(d, x, y, s=44, col=WHITE): rrect(d, x - s / 2, y - s, x + s / 2, y, 6, 4, col)
def world(d, t):
    ground(d, G)
    if t < B:   # pile of products grows
        n = 3 + int(ease(t / (B - 0.5)) * 9)
        figure(d, 250, G, k=1.5, walk=0.0)
        for i in range(n): box(d, 520 + (i % 4) * 90, G - (i // 4) * 50)
        if t > 3: tag(d, 540, 1000, "MORE AND MORE", 30)
    elif t < D:   # one clear offer
        figure(d, 250, G, hair=True, k=1.5, hold="phone"); rrect(d, 560, G - 150, 760, G, 8, 6); txt(d, 660, G - 75, "OFFER", 36)
        if t >= C: tag(d, 540, 1000, "I HELP YOU GET RESULTS", 28)
    elif t < E:   # ten people
        n = min(10, 1 + int((t - D) / ((E - D) / 10)))
        figure(d, 150, G, hair=True, k=1.1)
        for i in range(n): figure(d, 330 + i * 70, G, k=0.6)
        txt(d, 540, 1000, f"{n} / 10", 60)
    elif t < F:   # compare
        ground(d, G)
        for i in range(24): box(d, 70 + (i % 4) * 44, G - (i // 4) * 40, 36)
        figure(d, 380, G, k=1.1); tag(d, 280, G - 330, "???", 36); txt(d, 280, G + 60, "50 PRODUCTS", 26, GREY)
        line(d, [(540, G - 380), (540, G)], 3, DIM)
        box(d, 740, G - 40, 110); figure(d, 880, G, k=1.1, cheer=1.0); tag(d, 840, G - 330, "REMEMBERED", 30); txt(d, 800, G + 60, "ONE PROMISE", 26, GREY)
    else:
        figure(d, 540, G, hair=True, k=1.5, cheer=1.0); rrect(d, 340, G - 100, 440, G, 8, 6); txt(d, 390, G - 50, "SELL", 30)
stick.WORLD = world
if __name__ == "__main__": stick.main()
