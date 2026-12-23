import asyncio, json, os, sys
import edge_tts
OUT, VOICE, RATE, TEXTFILE = sys.argv[1:5]
TEXT = open(TEXTFILE, encoding="utf-8").read().strip()
os.makedirs(OUT, exist_ok=True)

async def main():
    c = edge_tts.Communicate(TEXT, VOICE, rate=RATE, boundary="WordBoundary")
    words = []
    with open(os.path.join(OUT, "voice.mp3"), "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    json.dump(words, open(os.path.join(OUT, "words.json"), "w"), indent=0)
    print(len(words), "words, ends", round(words[-1]["t"] + words[-1]["d"], 2))
asyncio.run(main())
