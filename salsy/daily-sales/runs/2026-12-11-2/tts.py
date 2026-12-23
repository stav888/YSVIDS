import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "One big deal can destroy you. You find one hot prospect. You stop calling everyone else. Then they say no. And your whole month is gone. Buyers can smell desperate. So never need one deal. Before lunch, start ten new conversations. Every single day. Good day? Do ten. Bad day? Do ten. Just closed? Do ten more. Soon, one no means nothing. Because nine more are waiting. A full pipeline makes you calm. And calm people close. Follow for more sales rules."

async def main():
    c = edge_tts.Communicate(TEXT, "en-US-AndrewNeural", rate="-5%", boundary="WordBoundary")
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

