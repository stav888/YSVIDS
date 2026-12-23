import re, os
D='2026-12-21'
t={1:"Buyers decide first, then they explain. If you want to understand sales psychology, start here, because people choose with a feeling, and then look for reasons to defend it. So speak to the feeling first, like the relief of never chasing late invoices again. Then hand them the reasons, a number, a result, a story from a customer like them, so they can explain the choice to their boss and to themselves. Lead with facts and they nod, but they do not move. Lead with the feeling, and the facts become permission. Follow for more sales rules.",
2:"Never answer the first concern. If you want to know how to answer customer concerns, start by asking what is behind it, because the first thing a buyer says is rarely the real thing. When they say it is too expensive, ask, compared to what, or what would make it worth it. Then listen, because the real concern comes second, like trust, or timing, or fear of choosing wrong. Answer that one, and the first one usually disappears. Argue with the first, and you win a debate and lose the sale. Follow for more sales rules.",
3:"Don't start with a logo. If you want to know how to make money as a beginner, sell one useful skill to one person before you build a brand. Think of something you can do that someone else would happily pay to avoid, like editing, cleaning, or setting up their accounts. Offer it to one person you know, charge a fair price, even a small one, and do the work well. Then ask for feedback, and ask who else needs it. The logo and the website can wait, because proof comes before polish. No promises on income, but a first paying customer teaches more than a month of planning. Follow for more money rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('2026-12-20-1/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*?"\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))
