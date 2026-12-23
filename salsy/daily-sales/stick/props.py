"""Shared props for stick-v3 day scripts (qmark, heart, bubble, star, confetti, paper, phone, flag, bin, track).
Usage in render.py: sys.path.insert(0, ../stick); import stick; from stick import *; from props import *"""
import math, random
import stick
from stick import *

def acc(): return stick.ACC or WHITE

def qmark(d, x, y, t, t0, size=90, col=None):
    k = pop((t - t0) / 0.35)
    if k > 0.02:
        txt(d, x, y - min(1.0, (t - t0) / 1.2) * 40, "?", int(size * k), col or acc())

def heart(d, x, y, s, col):
    r = 10 * s
    for cx in (x - r, x + r): circ(d, cx, y, r, 5, fill=col, col=col)
    d.polygon([((x - 2 * r + 1) * S, (y + r * 0.6) * S), ((x + 2 * r - 1) * S, (y + r * 0.6) * S), (x * S, (y + 2.6 * r) * S)], fill=col)

def bubble(d, x0, y0, x1, y1, tailx):
    rrect(d, x0, y0, x1, y1, 26, 4, WHITE, fill=(0, 0, 0))
    d.polygon([((tailx - 16) * S, (y1 - 1) * S), ((tailx + 16) * S, (y1 - 1) * S), (tailx * S, (y1 + 30) * S)], fill=(0, 0, 0), outline=WHITE)
    line(d, [(tailx - 15, y1), (tailx + 15, y1)], 6, (0, 0, 0))

def star(d, x, y, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append(((x + math.cos(a) * rr) * S, (y + math.sin(a) * rr) * S))
    d.polygon(pts, fill=col)

def confetti(d, t, t0, n=26, top=760, span=560):
    if t < t0: return
    rnd = random.Random(3)
    for i in range(n):
        x = rnd.uniform(90, 990); sp = rnd.uniform(260, 520); ph = rnd.uniform(0, 1.2)
        if t - t0 > ph * 0.3:
            y = top + ((t - t0 - ph * 0.3) * sp) % span
            d.rectangle([(x - 7) * S, y * S, (x + 7) * S, (y + 14) * S], fill=acc() if i % 2 else WHITE)

def paper(d, x, y, w=130, h=180, col=WHITE, lines=6, ang=0.0):
    rrect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 6, 4, col, fill=(0, 0, 0))
    for i in range(lines):
        yy = y - h / 2 + 28 + i * (h - 52) / max(1, lines - 1)
        line(d, [(x - w / 2 + 18, yy), (x + w / 2 - 18 - (i % 3) * 14, yy)], 3, GREY)

def phone(d, x, y, col=WHITE, w=40, h=66):
    rrect(d, x - w / 2, y - h / 2, x + w / 2, y + h / 2, 7, 4, col, fill=(0, 0, 0))
    line(d, [(x - 7, y + h / 2 - 9), (x + 7, y + h / 2 - 9)], 3, col)

def flag(d, x, g, label, t, t0, col=None):
    u = ease((t - t0) / 0.35)
    if u <= 0.01: return
    col = col or acc(); h = 190 * u
    line(d, [(x, g), (x, g - h)], 6)
    if u > 0.6:
        k = pop((t - t0 - 0.2) / 0.3)
        rrect(d, x, g - 190, x + 78 * k, g - 190 + 62 * k, 8, 4, col, fill=(0, 0, 0))
        if k > 0.5: txt(d, x + 39 * k, g - 190 + 31 * k, label, int(40 * k), col)

def trash(d, x, g, shake=0.0):
    x = x + shake
    line(d, [(x - 42, g - 110), (x - 34, g)], 6); line(d, [(x + 42, g - 110), (x + 34, g)], 6); line(d, [(x - 34, g), (x + 34, g)], 6)
    line(d, [(x - 52, g - 110), (x + 52, g - 110)], 6)
    for dx in (-14, 0, 14): line(d, [(x + dx, g - 92), (x + dx * 0.8, g - 20)], 3, GREY)

def track(t, pts):
    """pts = [(time, x), ...] -> (x, moving) eased between points."""
    if t <= pts[0][0]: return pts[0][1], False
    for (t0, x0), (t1, x1) in zip(pts, pts[1:]):
        if t < t1:
            if x1 == x0: return x0, False
            return lerp(x0, x1, ease((t - t0) / (t1 - t0))), True
    return pts[-1][1], False
