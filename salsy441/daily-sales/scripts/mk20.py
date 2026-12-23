import re, os
D='2026-12-20'
t={1:"Stop asking, how are you today? If you want to know how to cold call, start by sounding like a person with a reason to call. Say who you are, say why you picked them, and then ask one easy question about their business. Something like, I work with local gyms, and I noticed you are hiring, so how are you finding new members right now? Now they are talking about their world, and you are not begging for time. If it is a bad moment, book a better one, and call back exactly when you said you would. Your first ten seconds only need to earn the next thirty. Follow for more sales rules.",
2:"Show your highest price first. One of the simplest pricing tricks for more sales is the order you show your options, because the first number becomes the yardstick. Open with a fifty dollar plan, and your hundred dollar plan feels expensive. Open with a three hundred dollar plan, and that same hundred feels easy. Nothing about the product changed, only what the buyer compares it to. But keep it honest, because the top option has to be real, and it has to be worth the money. Then explain who each option is for, and let the buyer choose. Start low and every step feels like a climb, start high and the middle looks smart. Follow for more sales rules.",
3:"You don't need motivation. You need proof. Real self growth motivation does not come from a video, it comes from watching yourself keep a promise. So make one promise so small that you cannot miss it, like one sales call before lunch, or ten pages before bed. Keep it today, mark it down, and keep it again tomorrow. After a week you have seven pieces of proof, and after a month you stop hoping you are disciplined, because you have seen it. If you miss a day, do not start over, just never miss twice. Confidence is not a feeling you wait for, it is a record you build. Follow for more success rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('2026-12-18-1/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*?"\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))
