"""Voiceover with word timings, plus a light synthetic music bed and sound effects."""
import asyncio, json, re, subprocess, sys
from pathlib import Path
import numpy as np
import edge_tts

D = Path(__file__).resolve().parent
OUT = D / "build"; OUT.mkdir(exist_ok=True)
VOICE, RATE, SR = "en-US-AndrewNeural", "+9%", 48000
# "|" splits headline phrases, *word* is a red accent word
LINES = [
 "Your brain is a *bucket*|with *four* holes.",
 "That's why so much|of what you *study*|is *gone* by tomorrow.|Let's *plug* them.",
 "Hole one: *rereading.*|It feels like *learning,*|but it's mostly *recognition.*|Close the book|and say it *out loud.*",
 "Hole two: *cramming.*|Spread the same hours|over a *few days,*|and more of it *sticks.*",
 "Hole three:|highlighting *everything.*|Turn each highlight|into a *question.*",
 "Hole four:|never *using* it.|Explain it to someone|in *simple* words.",
 "In one *2006* study,|students who kept|*testing* themselves|remembered *61* percent|a week later.|Those who only *reread:*|*40* percent.",
 "Same brain.|Same hours.|Four fewer *leaks.*",
 "Comment *RECALL*|and I'll send you|the one-page *study plan.*",
]
GAP, LEAD, TAIL = 0.22, 0.15, 1.6
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())

SEM = asyncio.Semaphore(3)
async def say(i, text):
    async with SEM:
        for n in range(4):
            try: return await say1(i, text)
            except edge_tts.exceptions.NoAudioReceived:
                if n == 3: raise
                await asyncio.sleep(1+n)

async def say1(i, text):
    audio, words = b"", []
    async for c in edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary").stream():
        if c["type"] == "audio": audio += c["data"]
        elif c["type"] == "WordBoundary": words.append((c["text"], c["offset"]/1e7, c["duration"]/1e7))
    (OUT / f"l{i}.mp3").write_bytes(audio)
    raw = subprocess.run(["ffmpeg","-v","error","-i",str(OUT/f"l{i}.mp3"),"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout
    return np.frombuffer(raw, np.float32).copy(), words

async def main():
    res = await asyncio.gather(*(say(i, l.replace("*","").replace("|"," ")) for i, l in enumerate(LINES)))
    pos, voice, lines, missed = LEAD, [np.zeros(int(LEAD*SR), np.float32)], [], 0
    for src, (pcm, wb) in zip(LINES, res):
        loud = np.flatnonzero(np.abs(pcm) > 0.004)
        a, b = max(0, loud[0]-int(.03*SR)), min(len(pcm), loud[-1]+int(.08*SR))
        pcm, off = pcm[a:b], a/SR
        k, phrases = 0, []
        for ph in src.split("|"):
            ws, accent = [], False
            for tok in ph.split():
                if tok.startswith("*"): accent = True
                t = None
                for j in range(k, min(k+4, len(wb))):
                    if norm(wb[j][0]) and (norm(wb[j][0]).startswith(norm(tok)) or norm(tok).startswith(norm(wb[j][0]))):
                        t, k = wb[j][1], j+1; break
                if t is None: missed += 1; t = wb[min(k, len(wb)-1)][1]
                ws.append({"w": tok.replace("*",""), "a": accent, "t": round(pos+t-off, 3)})
                if tok.endswith("*"): accent = False
            phrases.append(ws)
        lines.append({"s": round(pos,3), "e": round(pos+len(pcm)/SR,3), "p": phrases})
        voice += [pcm, np.zeros(int(GAP*SR), np.float32)]
        pos += len(pcm)/SR + GAP
    voice.append(np.zeros(int(TAIL*SR), np.float32))
    v = np.concatenate(voice); v *= 0.85/np.abs(v).max()
    n = len(v); dur = n/SR
    # mouth opening envelope, 100 values per second
    hop = SR//100
    env = np.sqrt(np.array([np.mean(v[i:i+hop*3]**2) for i in range(0, n, hop)]))
    env = np.clip(env/np.percentile(env[env>.01], 88), 0, 1)
    json.dump({"dur": dur, "lines": lines, "env": [round(float(x),2) for x in env]}, open(OUT/"timing.json","w"))
    (OUT/"timing.js").write_text("window.T="+(OUT/"timing.json").read_text())
    # music bed: soft chords, quiet pulse
    t = np.arange(n)/SR; m = np.zeros(n)
    beat = 60/96
    chords = [(220,261.6,329.6),(174.6,220,261.6),(130.8*2,329.6,392),(196,246.9,293.7)]
    for c in range(int(dur/(beat*4))+1):
        s, e = int(c*beat*4*SR), min(n, int((c+1)*beat*4*SR))
        if s >= n: break
        tt = np.arange(e-s)/SR; w = np.minimum(1, tt/.2)*np.minimum(1, (tt[-1]-tt)/.3)
        m[s:e] += sum(np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt) for f in chords[c%4])*w*.035
    for b in range(int(dur/beat)):
        s = int(b*beat*SR); tt = np.arange(min(int(.18*SR), n-s))/SR
        m[s:s+len(tt)] += np.sin(2*np.pi*(52*tt+3*(1-np.exp(-tt*40))))*np.exp(-tt*22)*.13
        s2 = int((b+.5)*beat*SR); q = min(int(.03*SR), n-s2)
        if q > 0: m[s2:s2+q] += np.random.default_rng(b).normal(0,.02,q)*np.exp(-np.arange(q)/SR*150)
    duck = np.convolve(np.repeat(env, hop)[:n] if len(env)*hop>=n else np.pad(np.repeat(env,hop),(0,n-len(env)*hop)), np.ones(4800)/4800, "same")
    mix = v + m*(1-.45*np.clip(duck,0,1))
    def pop(at, f=620, g=.16):
        s = int(at*SR); tt = np.arange(int(.09*SR))/SR
        if s+len(tt) < n: mix[s:s+len(tt)] += np.sin(2*np.pi*(f*tt+900*tt**2))*np.exp(-tt*48)*g
    for i, l in enumerate(lines): pop(max(0,l["s"]-.05))
    for i in (2,3,4,5):  # plug in: two rising notes as the next line starts
        pop(lines[i+1]["s"]+.08, 780, .2); pop(lines[i+1]["s"]+.19, 1170, .2)
    mix = np.clip(mix/np.abs(mix).max()*.93, -1, 1).astype(np.float32)
    subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-15:TP=-1.5:LRA=9","-ar","48000",str(OUT/"mix.wav")],input=mix.tobytes(),check=True)
    print("duration", round(dur,2), "unmatched words", missed)
    for l in lines: print(l["s"], l["e"], " / ".join(" ".join(f'{w["w"]}@{w["t"]}' for w in p) for p in l["p"]))
asyncio.run(main())
