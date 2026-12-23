"""Template/regression: the approved sketch 'FIRST TO REPLY WINS' through stick.py. Copy to daily-sales/YYYY-MM-DD-N/render.py
(put words.json + voice.wav there; stick.py lives in ../stick). Usage: python render.py <outdir> [ffmpeg]"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stick"))
import stick
from stick import *
stick.setup(sys.argv[1], [], None, "FOLLOW FOR MORE SALES RULES", sys.argv[2] if len(sys.argv) > 2 else "ffmpeg")
TA, TB, TC, TD, TE = 0.0, T(7), T(11), T(17), T(34)
stick.SCENES = [
    (TA, "TWO SELLERS. ONE REQUEST.", ["FIRST TO", "REPLY WINS"], "SAME QUOTE REQUEST"),
    (TB, "YOU REPLIED ON", ["TUESDAY"], ""), (TC, "YOUR RIVAL REPLIED ON", ["FRIDAY"], ""),
    (TD, "SAME PRICE. SAME PRODUCT.", ["SPEED FEELS", "LIKE CARE"], "THE BUYER ALREADY CHOSE"),
    (TE, "ONE RULE", ["REPLY FIRST.", "THEN SELL."], "")]
DX = [230, 390, 550, 710, 870]; BUYER_X = 975
def lane(d, t, g, name, send_day, t_start, walk_dur, hair, result, t_result):
    ground(d, g); ticks(d, g, DX, ["MON", "TUE", "WED", "THU", "FRI"]); txt(d, 70, g + 80, name, 28, WHITE, "lm")
    tx = DX[send_day]; u = ease((t - t_start) / walk_dur) if t > t_start else 0.0
    figure(d, lerp(120, tx - 40, u), g, walk=(t * 11) if 0 < u < 1 else 0.0, hair=hair, hold="phone" if u >= 1 else None)
    ts = t_start + walk_dur + 0.15
    if t > ts:
        v = ease((t - ts) / 0.7)
        if v < 1: envelope(d, lerp(tx + 20, BUYER_X - 70, v), g - 150 - math.sin(v * math.pi) * 60)
    figure(d, BUYER_X, g); txt(d, BUYER_X, g + 80, "BUYER", 24, GREY)
    if t > t_result: k = ease((t - t_result) / 0.25); tag(d, BUYER_X - 25, g - 215 - (1 - k) * 18, result, 32)
def world(d, t):
    lane(d, t, 1090, "YOU", 1, TB, 1.1, True, "SOLD", TD + 0.2)
    lane(d, t, 1570, "YOUR RIVAL", 4, TC, 2.2, False, "TOO LATE", TD + 0.7)
stick.WORLD = world
if __name__ == "__main__": stick.main()
