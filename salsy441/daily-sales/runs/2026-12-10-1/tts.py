import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Your lead just went cold. And you were still writing the perfect reply. A buyer asks a question. You wait an hour. Your competitor waits one minute. Guess who gets the sale? Speed beats polish. Every time. So here is the rule. New lead? Call in five minutes. No answer? Text right now. Still nothing? Call again today. Because interest is like ice. It starts melting the second they ask. Be fast. Be first. Be impossible to ignore. The slow seller gets excuses. The fast seller gets paid. Follow for more sales rules."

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

