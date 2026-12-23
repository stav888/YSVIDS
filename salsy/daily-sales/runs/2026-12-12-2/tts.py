import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Your next customer is hiding inside your last one. Most sellers close the deal, say thanks, and disappear. Big mistake. A happy buyer is the warmest lead you will ever get. So right after the sale, ask one question. Who else do you know who needs this? Then ask for three names. Not one. Three. Call them today, while the trust is hot. One customer becomes three. Three become nine. Cold calls are hard. Warm names are easy. Follow for more sales rules."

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

