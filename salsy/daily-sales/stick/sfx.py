"""Free synthesized sound effects (no samples, no cost). Usage: python sfx.py <dir> <seconds>
Reads <dir>/sfx.json = [[time_sec, kind], ...]; kinds: whoosh, pop, chime, thud, tick, swipe. Writes <dir>/sfx.wav (48 kHz stereo)."""
import sys, json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
D, DUR = sys.argv[1], float(sys.argv[2]); SR = 48000; rnd = np.random.default_rng(5)
def bp(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), min(hi, SR / 2 - 1) / (SR / 2)], "band"); return lfilter(b, a, x)
def env(n, a, r): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t * r)
def whoosh(L=0.55):
    n = int(L * SR); x = rnd.standard_normal(n); t = np.arange(n) / SR
    out = np.zeros(n); seg = 60
    for i in range(0, n, seg):                       # sweeping band-pass: low to high
        c = 400 + 3200 * (i / n) ** 1.5; out[i:i + seg] = bp(x[max(0, i - 400):i + seg], c * .6, c * 1.5)[-len(out[i:i + seg]):]
    return out * np.sin(np.pi * t / L) ** 2 * 2.2
def swipe(): return whoosh(0.3) * .8
def pop():
    n = int(.12 * SR); t = np.arange(n) / SR; f = 520 + 700 * np.exp(-t * 40)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28) * .9
def chime():
    n = int(.9 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 988 * t) + .6 * np.sin(2 * np.pi * 1480 * t) + .3 * np.sin(2 * np.pi * 1976 * t)) * np.exp(-t * 4.5) * .5
def thud():
    n = int(.25 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 14) + 40) / SR) * np.exp(-t * 16) * 1.0
def tick():
    n = int(.03 * SR); return bp(rnd.standard_normal(n), 2000, 9000) * np.exp(-np.arange(n) / SR * 140) * .6
K = dict(whoosh=whoosh, swipe=swipe, pop=pop, chime=chime, thud=thud, tick=tick)
out = np.zeros(int((DUR + 1) * SR))
for t, kind in json.load(open(D + "/sfx.json")):
    x = K[kind](); i = int(t * SR); out[i:i + len(x)] += x[:max(0, len(out) - i)]
out = out / max(1.0, np.abs(out).max()) * 0.9
wavfile.write(D + "/sfx.wav", SR, (np.stack([out, out], 1) * 32767).astype(np.int16))
