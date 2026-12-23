import re, shutil, os
D='2026-12-14'
t={1:"Most salespeople talk their way right out of the deal. They pitch, they explain, they list every feature, and the buyer just tunes out. Here is the truth, whoever asks the questions controls the sale. So stop pitching and start asking. What made you look at this today? What happens if you do not fix it? And what would it mean for you if you did? A pitch makes people defend their money, but a good question makes them sell themselves. Then be quiet and listen, because the buyer will tell you exactly how to sell them. Talk less, ask more, and close more. Follow for more sales rules.",
2:"The fastest way to lose money in sales is to decide who cannot afford you. The guy in old boots, the young couple, the lady who says she is just looking, you write them off before they even talk. But you do not know their bank account, and you do not know their reasons. Some of the biggest buyers look like they have nothing, and people buy from the one who respects them, and they remember the one who did not. So treat every person like your best customer, give everyone the same energy and the full presentation, and let them decide what they can afford, not you. Follow for more sales rules.",
3:"Waiting for the perfect time is the most expensive habit you have. You tell yourself you will start the business next year, invest when the market calms down, and ask for the raise when things get better. But every year you wait is a year of growth you never get back. Money grows with time, and so do skills, clients and reputation. Nobody who made it started at the perfect moment, they started before they were ready and fixed it on the way. So pick one move today and make it, because later usually means never. Follow for more money rules."}
for i,x in t.items():
    if i==3: continue
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('../sales10x/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = \(.*?\)\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))

