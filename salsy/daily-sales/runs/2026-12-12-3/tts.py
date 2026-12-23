import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "One paycheck is one point of failure. If your boss says goodbye, your income goes to zero. That is not safe. That is fragile. Wealthy people build more pipes. First, master the job you have. Then add a second stream. A side business. A skill you sell on weekends. An investment that pays every month. Then add a third. Now, if one pipe breaks, the money keeps flowing. Stop begging for a raise. Start building streams. Follow for more money rules."

async def main():
    c = edge_tts.Communicate(TEXT, "en-US-AndrewNeural", rate="-4%", boundary="WordBoundary")
    words = []
    with open(OUT + "/voice.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
    json.dump(words, open(OUT + "/words.json", "w"), indent=0)
    for i, w in enumerate(words):
        print(i, round(w["t"], 2), w["w"])

asyncio.run(main())


