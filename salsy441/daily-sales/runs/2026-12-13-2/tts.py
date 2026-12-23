import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Do you know your numbers? Most salespeople don't. They just hope. Hope is not a plan. Write it down. One hundred calls. Twenty conversations. Five meetings. One deal. Now you know the price of a sale. Want two deals this week? Make two hundred calls. No guessing. No moods. No luck. Just math. Track every call, every meeting, every close. What you measure, you can grow. What you ignore, you lose. Follow for more sales rules."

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

