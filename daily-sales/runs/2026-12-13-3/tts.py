import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "The best investment you will ever make is not a stock. It is you. A stock can crash. A skill stays with you forever. Most people spend money on things that lose value. A new phone. New shoes. A new car. Winners buy books, courses and coaching. Learn to sell. Learn to speak. Learn to negotiate. One new skill can double your income, and no market can take it away. Stop upgrading your stuff. Start upgrading yourself. Follow for more money rules."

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

