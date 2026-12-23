"""10 s sample, stick-v2 + animation upgrade: reply first, then sell. Env ACCENT=RRGGBB picks the accent colour."""
import sys, os, json
CFG=json.load(open(os.environ["CFG"],encoding="utf8"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stick"))
import stick
from stick import *
stick.setup(sys.argv[1], [], None, "FOLLOW FOR MORE SALES RULES", sys.argv[2] if len(sys.argv) > 2 else "ffmpeg")
A, B, C = 0.0, T(4), T(8)
stick.SCENES = [
 (A, "SALES RULE", CFG["a"], ""),
 (B, CFG["b0"], CFG["b"], CFG["bs"]),
 (C, CFG["c0"], CFG["c"], "")]
G = 1300; SX, RX, BX = 430, 150, 890
SEND = T(4) - 0.05; ARRIVE = SEND + 0.95            # envelope leaves with "Speed", lands 0.95 s later
WALK0 = T(8); WALK1 = WALK0 + 2.3                    # rival walks in during "so the seller..."
def world(d, t):
    ground(d, G, t0=0.0)
    # YOU: taps the phone just before sending
    figure(d, SX, G, hair=True, k=1.4, hold="phone"); txt(d, SX, G + 60, "YOU", 26)
    # RIVAL: walks in with planted steps, stops, shrugs
    if t < WALK0: rx, walk = -90, 0.0
    elif t < WALK1: u = ease((t - WALK0) / (WALK1 - WALK0)); rx, walk = lerp(-90, RX, u), t * 10
    else: rx, walk = RX, 0.0
    figure(d, rx, G, walk=walk, k=1.4)
    if t > WALK1: txt(d, RX, G + 60, "RIVAL", 26, GREY)
    # BUYER: jumps for joy when the reply lands
    cheer = 1.0 if ARRIVE <= t < ARRIVE + 1.3 else 0.0
    figure(d, BX, G, k=1.4, cheer=cheer); txt(d, BX, G + 60, "BUYER", 26, GREY)
    # envelope on an arc, with speed lines
    if SEND <= t < ARRIVE:
        v = ease((t - SEND) / (ARRIVE - SEND)); ex = lerp(SX + 50, BX - 60, v); ey = G - 230 - math.sin(v * math.pi) * 170
        envelope(d, ex, ey)
        for i in range(3): line(d, [(ex - 40 - i * 18, ey - 12 + i * 12), (ex - 80 - i * 22, ey - 12 + i * 12)], 3, GREY)
    tag(d, SX + 70, G - 340, CFG["t1"], 30, t0=SEND + 0.1)
    tag(d, BX, G - 380, "SOLD", 32, t0=ARRIVE)
    tag(d, RX, G - 340, CFG["t2"], 30, t0=WALK1)
stick.ACC = tuple(int(os.environ.get("ACCENT", "FFD60A")[i:i + 2], 16) for i in (0, 2, 4)); stick.WOB = 1.4
stick.ANIM = True; stick.SHAKES = [ARRIVE, WALK1]
stick.WORLD = world
if __name__ == "__main__":
    json.dump([[B - 0.02, "swipe"], [SEND, "whoosh"], [SEND + 0.1, "tick"], [ARRIVE, "thud"], [ARRIVE + 0.03, "chime"],
               [C - 0.02, "swipe"], [WALK1, "thud"], [WALK1 + 0.05, "pop"]], open(os.path.join(sys.argv[1], "sfx.json"), "w"))
    stick.main()
