import re, os
D='2026-12-18'
t={1:"You explained every feature, you showed the price, and the buyer still said they were fine without it. That is because you sold the solution before they felt the problem. Nobody buys a fix for a problem they do not feel, so slow down and ask about the pain first. What is this costing you every month, and what happens if nothing changes? Let them say the cost out loud, because when they hear their own words, the problem becomes real. Then your offer is not a pitch anymore, it is the relief they were looking for. Follow for more sales rules.",
2:"The buyer loves the offer, nods at everything, and then says, let's talk next quarter. Next quarter never comes, because you never gave them a reason to act today. Without urgency, even a happy buyer will wait, and waiting is how deals die. So find the real cost of waiting, like the money they lose every week, a price that is going up, or a spot that will be gone. Keep it honest, never fake it, and put it right in front of them. When waiting costs more than buying, the decision makes itself. Follow for more sales rules.",
3:"One slow month, one client who pays late, and suddenly you are panicking about rent. When you have no cash saved, every decision is made from fear, so you take bad deals, you drop your price, and you say yes to clients you should fire. Build a cash reserve of at least six months of expenses, and protect it like it is your business, because it is. Cash in the bank lets you walk away, negotiate hard, and wait for the right deal. Broke people chase money, and people with reserves get to choose. Follow for more money rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('2026-12-17-1/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*?"\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))
