import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Skipping coffee will not make you rich. You cut the coffee. You cut the lunch. You cut the fun. And your bank account barely moved. Here is the truth. Cutting has a floor. Earning has no ceiling. So play offense. Make one more call. Pitch one more client. Raise one price. Then build a second income stream. And a third. Keep your costs low, but make your income huge. You can't shrink your way to wealth. You have to grow it. Follow for more sales rules."

async def main():
    c = edge_tts.Communicate(TEXT, "en-US-AndrewNeural", rate="-8%", boundary="WordBoundary")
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


