import asyncio, json, subprocess, sys, time
import edge_tts

# QA 2026-12-13: the old voice sounded choppy. Fixes: flowing sentences (commas, "and", "because"
# instead of many 1-3 word sentences), the more natural AndrewMultilingual voice at normal speed,
# then voice_fix.py shortens long pauses, re-times words.json and writes a lossless voice.wav.
OUT = sys.argv[1]
VOICE = "en-US-AndrewMultilingualNeural"
RATE = "+0%"
TEXT = ("Most salespeople lose the deal before it even starts. "
        "They set small goals, they hit them, and they still wonder why they're broke. "
        "So try this instead: set a target ten times bigger, then take ten times the action. "
        "Five calls becomes fifty, and one follow-up becomes ten, "
        "because the money isn't in the first call, it's in the fifth, the seventh, the tenth. "
        "Your biggest problem isn't the price, it's that nobody knows you exist. "
        "So get seen everywhere, every single day. "
        "Average is a failing formula, so go ten X or go home. "
        "Follow for more sales rules.")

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
