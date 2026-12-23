import json, sys, wave, os
import numpy as np
OUT = sys.argv[1]
ev = json.load(open(os.path.join(OUT, "events.json")))
SR = 44100
a = np.zeros(int((ev["dur"] + 1) * SR), np.float32)

def add(sig, t):
    i = int(t * SR); j = min(len(a), i + len(sig)); a[i:j] += sig[: j - i]

n = int(0.07 * SR); tt = np.arange(n) / SR
f = np.linspace(950, 420, n)
popsig = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 55) * 0.10
popsig[:int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))  # soft attack, no click
# QA 2026-12-13: pops landed on top of speech ~1.6/s, some doubled -> voice sounded choppy.
# Keep at most one pop per 0.6 s, no stacked duplicates.
last = -9.0
for t in sorted(ev["pops"]):
    if t - last >= 0.6:
        add(popsig, max(0, t - 0.01)); last = t

n = int(1.2 * SR); tt = np.arange(n) / SR
chime = sum(np.sin(2 * np.pi * fr * tt) * g for fr, g in ((784, 1), (988, .7), (1175, .55), (1568, .3)))
chime = chime * np.exp(-tt * 3.2) * 0.12
for t in ev["big"]:
    add(chime.astype(np.float32), t)

pcm = (np.clip(a, -1, 1) * 32767).astype(np.int16)
w = wave.open(os.path.join(OUT, "sfx.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
