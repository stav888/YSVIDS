import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Most salespeople never lose the sale. They just never ask for it. They pitch. They explain. They answer every question. Then they wait for the buyer to say yes. Buyers don't do that. They wait for you to lead. So stop hinting. Ask. Do you want the blue one, or the black one? Should we start Monday, or Friday? Then stop talking. The first one who speaks loses. Silence feels heavy. Let it sit. A closer asks five times. A talker never asks once. Follow for more sales rules."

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

