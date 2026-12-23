import asyncio, json, sys
import edge_tts

OUT = sys.argv[1]
TEXT = "Don't buy the car. Buy the thing that pays for the car. Most people get a raise, and spend it by Friday. New phone. New watch. New payments. They look rich. And feel broke. Wealthy people flip the order. First, they earn. Then, they buy assets. A business. A rental. Something that pays every month. Then the assets buy the toys. Same car. Different owner. So before you spend, ask one question. Does this pay me? Or do I pay it? Follow for more money rules."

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


