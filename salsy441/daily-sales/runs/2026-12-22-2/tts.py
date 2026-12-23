import asyncio, json, subprocess, sys, time
import edge_tts

# QA 2026-12-13: the old voice sounded choppy. Fixes: flowing sentences (commas, "and", "because"
# instead of many 1-3 word sentences), the more natural AndrewMultilingual voice at normal speed,
# then voice_fix.py shortens long pauses, re-times words.json and writes a lossless voice.wav.
OUT = sys.argv[1]
VOICE = "en-US-AndrewMultilingualNeural"
RATE = "+0%"
TEXT = "You don't need more products. If you are looking for business sales strategies and opportunities, start with the one thing you already sell, because most owners add new products when they should sell the old one better. Pick one clear offer for one kind of buyer, and say it in one sentence, who it helps and what changes for them. Then tell that sentence to ten people this week. A shop with fifty products confuses everyone, but a shop with one clear promise gets remembered, and remembered is what gets paid. So before you build anything new, sell what you already have. Follow for more sales rules."

async def main():
    c = edge_tts.Communicate(TEXT, VOICE, rate=RATE, boundary="WordBoundary")
    words = []
    with open(OUT + "/voice.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    json.dump(words, open(OUT + "/words.json", "w"), indent=0)

for attempt in range(4):  # the free Edge service sometimes returns no audio; just retry
    try:
        asyncio.run(main()); break
    except edge_tts.exceptions.NoAudioReceived:
        time.sleep(3)
else:
    sys.exit("Edge TTS returned no audio 4 times")

import os
try:
    os.remove(OUT + "/words_raw.json")
except FileNotFoundError:
    pass
subprocess.run([sys.executable, r"C:\Users\Stav\OpenBot\Agents\agent-2f83d313-49b5-423e-b46e-a2f0840076c1\daily-sales\voice_fix.py", OUT], check=True)
for i, w in enumerate(json.load(open(OUT + "/words.json"))):
    print(i, round(w["t"], 2), w["w"])
