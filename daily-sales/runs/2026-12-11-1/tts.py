import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Your price is not too high. Your value is too quiet. When a buyer says, too expensive, weak sellers drop the price. They lose the profit. Then they lose the respect. Do this instead. First, agree. It is a lot of money. Then ask. Compared to what? Now show the cost of doing nothing. Every month they wait, the problem gets bigger. Suddenly, your price looks small. Discounts win a customer for a day. Value keeps them for years. So stop cutting. Start proving. Follow for more sales rules."

async def main():
    c = edge_tts.Communicate(TEXT, "en-US-AndrewNeural", rate="-2%", boundary="WordBoundary")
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

