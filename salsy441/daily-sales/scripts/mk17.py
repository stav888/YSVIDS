import re, os
D='2026-12-17'
t={1:"You made the call, you gave it everything, and they said no, so now it feels like the whole day is ruined. But a no is not about you, it is about the offer, the timing, or something they still do not understand. So stop taking it personally, because a no is just information, and start getting curious. Ask them, what would have to change for this to be a yes? Their answer tells you exactly what to fix, and then you go back and ask again. The best closers hear no all day long, and they never let it slow them down. Follow for more sales rules.",
2:"Most salespeople wait for one giant yes at the very end, and then they wonder why the buyer suddenly freezes up. The big yes is built from small ones, so start with easy questions they will always agree with. Do you want to save time, is your team stretched thin, would it help if this was done by Friday? Every small yes makes the next one easier, because people like to stay consistent with what they already said. So stack the yeses from the very first minute, and by the time you ask for the close, saying yes feels completely natural to them. Follow for more sales rules.",
3:"You got the raise, you closed a big month, and suddenly you need a new car, a bigger apartment, and nicer dinners every single week. That is lifestyle creep, and it is the reason so many people who earn more still end up broke, because every time your income goes up, your spending quietly follows it. So here is the rule, when you earn more, keep living like you did before, and send the difference straight into investments and your business. Let your lifestyle grow from what your money earns, not from what you earn. Follow for more money rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('2026-12-16-1/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*?"\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))

