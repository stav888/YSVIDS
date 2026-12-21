"""Smooth a TTS voice track: shorten long pauses between words, re-time words.json,
write a lossless 48 kHz voice.wav with a gentle loudness level.
Usage: python voice_fix.py <workdir> [max_gap_s=0.16] [max_sentence_gap_s=0.28]
Reads workdir/voice.mp3 + words.json; writes voice.wav, words.json (old kept as words_raw.json)."""
import json, os, subprocess, sys, shutil
import numpy as np

FF = r"C:\Users\Stav\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin\ffmpeg.exe"
W = sys.argv[1]
MAXG = float(sys.argv[2]) if len(sys.argv) > 2 else 0.16
MAXS = float(sys.argv[3]) if len(sys.argv) > 3 else 0.28
SR = 48000
FADE = int(0.012 * SR)

raw = subprocess.run([FF, "-v", "error", "-i", os.path.join(W, "voice.mp3"), "-ac", "1", "-ar", str(SR),
                      "-f", "f32le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.float32).copy()

src = os.path.join(W, "words_raw.json")
if not os.path.exists(src):
    shutil.copy(os.path.join(W, "words.json"), src)
words = json.load(open(src))

# Cut out the middle of each long gap (keep the edges so breaths and decays stay natural).
cuts = []  # (start_sample, end_sample)
for i in range(len(words) - 1):
    end = words[i]["t"] + words[i]["d"]
    nxt = words[i + 1]["t"]
    gap = nxt - end
    limit = MAXS if words[i]["w"][-1:] in ".?!" or gap > 0.35 else MAXG
    if gap > limit + 0.03:
        keep = limit / 2
        cuts.append((int((end + keep) * SR), int((nxt - keep) * SR)))

out, pos, removed, shift = [], 0, 0, []
for s, e in cuts:
    seg = a[pos:s].copy()
    if out:
        seg[:FADE] *= np.linspace(0, 1, FADE)
    seg[-FADE:] *= np.linspace(1, 0, FADE)
    out.append(seg)
    removed += e - s
    shift.append((e / SR, removed / SR))
    pos = e
tail = a[pos:].copy()
if out:
    tail[:FADE] *= np.linspace(0, 1, FADE)
out.append(tail)
y = np.concatenate(out)

def moved(t):
    d = 0.0
    for at, r in shift:
        if t >= at - 1e-6:
            d = r
    return t - d

for w in words:
    w["t"] = round(moved(w["t"]), 3)
json.dump(words, open(os.path.join(W, "words.json"), "w"), indent=0)

tmp = os.path.join(W, "voice_tmp.f32")
y.astype(np.float32).tofile(tmp)
# gentle clean-up: remove rumble, soften harsh 'ess', even loudness for phone speakers
subprocess.run([FF, "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp,
                "-af", "highpass=f=70,deesser=i=0.3,loudnorm=I=-16:TP=-1.5:LRA=9",
                "-ar", str(SR), "-c:a", "pcm_s16le", os.path.join(W, "voice.wav")], check=True)
os.remove(tmp)
print(f"pauses shortened: {len(cuts)}, removed {removed / SR:.2f}s, new length {len(y) / SR:.2f}s")
