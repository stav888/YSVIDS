import re, os
D='2026-12-16'
t={1:"You gave the perfect pitch, they loved it, and then they said, I need to run it by my boss. That means you sold to the wrong person. Before you present anything, ask one simple question, who else is part of this decision? Then get every decision maker in the room or on the call, because a buyer who cannot say yes can only say no, or maybe later. Never let someone else carry your pitch upstairs, because they will tell it worse than you. Find the person who signs the check, and sell to them directly. Follow for more sales rules.",
2:"You sent the proposal by email, then a follow up text, and now you are waiting for an answer that never comes. Email is where deals go to hide. A buyer can ignore a message in one second, but it is much harder to ignore a real voice that asks you a direct question. So pick up the phone, or even better, get face to face, because people buy from people they can hear and see. Use email only to confirm what you already agreed on the call. Stop typing and hoping, and start calling and closing. Follow for more sales rules.",
3:"Most new business owners think the lowest price will win them more customers, so they keep cutting it until there is no profit left. But cheap prices attract the hardest customers, the ones who complain the most, pay the latest, and leave the moment someone is cheaper. When you raise your price, you can deliver better service, spend more to win customers, and still keep money in the bank. So stop competing on price and start competing on value. You do not have a sales problem, you have a pricing problem. Follow for more money rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('2026-12-15-1/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*?"\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))
