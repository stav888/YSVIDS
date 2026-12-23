import re, os
D='2026-12-15'
t={1:"Buyers do not buy your product first, they buy your certainty. If you sound unsure, they feel it in two seconds, and they start looking for a reason to say no. You say maybe, I think, it could work, and the deal is already slipping away. So know your product cold, believe in it completely, and speak like you already know it will help them. Look them in the eye, slow down, and recommend it with confidence, because people follow the one who is sure. Your doubt is contagious, but so is your certainty. Follow for more sales rules.",
2:"Never end a sales call without a next step on the calendar. Most deals do not die from a no, they die from silence. You have a great meeting, you say I will send you some info, and then nobody calls anybody for three weeks. So before you hang up, book the next move while they are still with you. Ask them, are you free Thursday at ten or Friday at two? Put it in both calendars, send the invite right away, and confirm it the day before. A deal with no next step is just a nice conversation. Follow for more sales rules.",
3:"Most people pay everyone first, the landlord, the car, the phone and the shopping, and then they save whatever is left, which is usually nothing. Flip it, and pay yourself first. The day the money comes in, move a fixed part into an account you never touch, before you spend a single dollar. Start with ten percent if that is all you can do, and raise it every time your income grows. Then put that money to work, so it grows while you sleep. You are not broke because you earn too little, you are broke because you pay yourself last. Follow for more money rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('../sales10x/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = \(.*?\)\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))
