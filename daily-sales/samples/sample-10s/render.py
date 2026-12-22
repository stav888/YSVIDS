"""10 s sample in stick-v2 style: reply first, then sell."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stick"))
import stick
from stick import *
stick.setup(sys.argv[1], [], None, "FOLLOW FOR MORE SALES RULES", sys.argv[2] if len(sys.argv) > 2 else "ffmpeg")
A, B, C = 0.0, T(4), T(8)
stick.SCENES = [
 (A, "SALES RULE", ["REPLY FIRST,", "THEN SELL"], ""),
 (B, "SPEED FEELS", ["LIKE CARE"], "THE BUYER NOTICES"),
 (C, "SAME PRICE", ["FASTEST", "WINS"], "")]
G = 1300; SX, RX, BX = 200, 520, 880
def world(d, t):
    ground(d, G)
    figure(d, SX, G, hair=True, k=1.4, hold="phone" if t > T(1) else None); txt(d, SX, G + 60, "YOU", 26)
    figure(d, RX, G, k=1.4); txt(d, RX, G + 60, "RIVAL", 26, GREY)
    figure(d, BX, G, k=1.4, cheer=1.0 if t > T(15) else 0.0); txt(d, BX, G + 60, "BUYER", 26, GREY)
    if t > T(1):                      # your reply flies fast
        v = ease((t - T(1)) / 0.8)
        if v < 1: envelope(d, lerp(SX + 40, BX - 70, v), G - 220 - math.sin(v * math.pi) * 80)
        else: tag(d, SX + 60, G - 330, "5 MIN", 30)
    if t > T(10):                     # rival is slow
        tag(d, RX, G - 330, "2 DAYS", 30, )
    if t > T(15): tag(d, BX, G - 360, "SOLD", 32)
stick.ACC = tuple(int(os.environ.get("ACCENT","FFD60A")[i:i+2],16) for i in (0,2,4)); stick.WOB = 1.6
stick.WORLD = world
if __name__ == "__main__": stick.main()
