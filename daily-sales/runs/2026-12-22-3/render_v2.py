"""2026-12-22-3 stick-v2: one-time jobs vs monthly service. Bars = money per month."""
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

A, B, C, D, E = 0.0, F("a","one","time","job"), F("instead"), F("five","customers"), F("that","is","how")
stick.SCENES = [
 (A, "SIDE HUSTLE TO STEADY INCOME", ["NO REPEAT", "BUYERS?"], "STOP SELLING ONE TIME JOBS"),
 (B, "ONE TIME JOB", ["PAID ONCE.", "BACK TO ZERO."], "FIND A NEW CUSTOMER EVERY MONTH"),
 (C, "TURN IT INTO", ["A MONTHLY", "SERVICE"], "FIXED PRICE. EVERY MONTH."),
 (D, "FIVE CUSTOMERS. $100 EACH.", ["$500 KNOWN", "IN ADVANCE"], ""),
 (E, "THAT IS HOW", ["A HUSTLE", "BECOMES INCOME"], "")]
ST = (C - B - 2.2) / 4
G = 1450; XS = [200, 380, 560, 740, 920]
def bar(d, x, h):
    if h > 2: rrect(d, x - 50, G - h, x + 50, G, 6, 3, WHITE, fill=WHITE)
def world(d, t):
    ground(d, G); ticks(d, G, XS, ["M1", "M2", "M3", "M4", "M5"]); txt(d, 70, G - 520, "MONEY", 26, GREY, "lm")
    if t < C:   # one-time jobs: income appears once, then back to zero
        for i, x in enumerate(XS):
            if t < B: h = 260 * (1 - ease((t - 1.0) / 1.4)) if i == 0 else 0
            else:
                ph = t - (B + i * ST)
                h = 300 * ease(ph / 0.4) * (1 - ease((ph - 0.6) / 0.6)) if ph > 0 else 0
            bar(d, x, h)
        if t >= B + 4 * ST + 1.8: tag(d, 540, 1000, "ZERO AGAIN", 34)
        figure(d, 75, G, k=0.9)
    else:       # monthly service: income stacks every month
        for i, x in enumerate(XS):
            u = 1.0 if (i == 0 and t >= C + 1) else ease((t - (D + i * 1.2)) / 0.7) if t >= D else 0.0
            bar(d, x, 90 * (i + 1) * u if t >= D else 90 * u)
        if t >= D + 6.8: tag(d, 540, 1000, "$500 / MONTH", 36)
        figure(d, 75, G, hair=True, k=0.9, cheer=1.0 if t >= E else 0.0)
stick.WORLD = world
if __name__ == "__main__": stick.main()
