import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Never argue with a buyer. You can win the argument and still lose the sale. When they push back, agree first. Too busy? I get it. My best clients were busy too. Already have a supplier? Great. That means you already see the value. Agreeing lowers their guard. Arguing builds a wall. Then ask one simple question. If I could save you time, would you take a look? Agree. Redirect. Close. Fight the buyer, and you both lose. Follow for more sales rules."

async def main():
    c = edge_tts.Communicate(TEXT, "en-US-AndrewNeural", rate="-3%", boundary="WordBoundary")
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

