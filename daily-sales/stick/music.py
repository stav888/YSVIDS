"""Free, royalty-free background music made from scratch (no samples, no downloads, no cost).
Dark phonk-lite loop: kick, 808 bass, hats, soft pad. Usage: python music.py <outdir> <seconds> [seed] -> <outdir>/music.wav (48 kHz stereo)."""
import sys, os, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
OUT, DUR = sys.argv[1], float(sys.argv[2]); SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 1
SR = 48000; rnd = np.random.default_rng(SEED)
BPM = int(rnd.choice([132, 136, 140])); beat = 60 / BPM; N = int((DUR + 2) * SR); out = np.zeros(N)
def add(buf, x, t):
    i = int(t * SR)
    if i < len(buf): buf[i:i + len(x)] += x[:len(buf) - i]
def kick():
    t = np.arange(int(.32 * SR)) / SR; f = 45 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 1.0
def hat(o=False):
    n = int((.22 if o else .05) * SR); t = np.arange(n) / SR
    b, a = butter(2, 7000 / (SR / 2), "high"); return lfilter(b, a, rnd.standard_normal(n)) * np.exp(-t * (18 if o else 70)) * .22
def bass(freq, L):
    n = int(L * SR); t = np.arange(n) / SR
    return np.tanh(2.2 * np.sin(2 * np.pi * freq * t * (1 + .08 * np.exp(-t * 18)))) * np.exp(-t * 2.2) * .55
root = float(rnd.choice([55.0, 61.74, 65.41])); notes = [root, root, root * 1.189, root * 1.0, root * 1.335, root * 1.0, root * 1.189, root * 0.89]
bars = int((DUR + 2) / (beat * 4)) + 1
for b in range(bars):
    t0 = b * beat * 4
    for k in (0, 1.5, 2.5): add(out, kick(), t0 + k * beat)       # kick pattern
    for s in range(8): add(out, hat(s == 7), t0 + s * beat / 2)    # hats
    for j, off in enumerate((0, .75, 1.5, 2.5, 3.0, 3.5)): add(out, bass(notes[(b * 2 + j) % len(notes)], beat * .7), t0 + off * beat)
# pad: two detuned saws on minor chord, lowpass
t = np.arange(N) / SR; pad = np.zeros(N)
for f in (root * 4, root * 4 * 1.189, root * 4 * 1.498):
    for d in (-.004, .004): pad += 2 * ((t * f * (1 + d)) % 1) - 1
b_, a_ = butter(2, 900 / (SR / 2)); pad = lfilter(b_, a_, pad) * .035 * (.6 + .4 * np.sin(2 * np.pi * t / (beat * 8)))
out += pad
n = int(DUR * SR); out = out[:n]; fade = int(1.5 * SR); out[-fade:] *= np.linspace(1, 0, fade)
out /= max(1e-9, np.abs(out).max()); out *= .9
st = np.stack([out, np.roll(out, 40)], 1)   # tiny stereo offset
wavfile.write(os.path.join(OUT, "music.wav"), SR, (st * 32767).astype(np.int16)); print("music", BPM, "bpm", round(DUR, 1), "s")
