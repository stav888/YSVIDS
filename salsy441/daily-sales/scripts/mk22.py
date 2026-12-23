import re, os
D='2026-12-22'
t={1:"Tell your buyer what's wrong with it. If you want sales psychology that boosts trust, admit one small flaw before they find it, because a seller who admits a weakness is believed on everything else. Say something like, this is not the cheapest, and it takes a week to set up, but here is why people stay. Now your strengths sound honest instead of sold. Hide every flaw, and the buyer starts hunting for them, and that is when trust dies. Be honest about the small thing, and they believe you about the big thing. Follow for more sales rules.",
2:"You don't need more products. If you are looking for business sales strategies and opportunities, start with the one thing you already sell, because most owners add new products when they should sell the old one better. Pick one clear offer for one kind of buyer, and say it in one sentence, who it helps and what changes for them. Then tell that sentence to ten people this week. A shop with fifty products confuses everyone, but a shop with one clear promise gets remembered, and remembered is what gets paid. So before you build anything new, sell what you already have. Follow for more sales rules.",
3:"Your side hustle has no repeat buyers. If you want to go from side hustle to steady income, stop selling one time jobs, and turn them into a monthly service. A one time job pays you once, and then you must find a new customer, so you start from zero every month. Instead, offer to handle it every month for a fixed price, like cleaning, editing, or taking care of their social posts. Five customers paying a hundred dollars a month is five hundred dollars you already know about before the month begins. That is how a hustle becomes income. Follow for more money rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('2026-12-21-1/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*?"\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))
