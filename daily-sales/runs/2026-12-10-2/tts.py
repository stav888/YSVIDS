import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "The most expensive words in sales? Let me think about it. Most sellers say, sure, no problem. And the buyer disappears. They are not thinking. They are hiding a question. So find it. Step one. Agree. Say, that makes sense. Step two. Ask. What is holding you back? The price? The timing? Or me? Step three. Stay quiet. Let them talk. Now you can solve the real problem. And then, ask for the sale again. A maybe pays nothing. A clear answer pays the bills. Follow for more sales rules."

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

