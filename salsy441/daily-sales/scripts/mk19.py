import re, os
D='2026-12-19'
t={1:"You are chasing strangers all day, while the easiest sale you will ever make is sitting in your phone. It is the customer who already bought from you. They know your name, they trust your work, and they have already paid you once, so why did you stop calling? Most sellers close the deal, say thank you, and disappear. Instead, call every old customer this month, ask how it is going, and then ask what they need next. A stranger needs a reason to trust you, but a happy customer only needs a reason to buy again. Follow for more sales rules.",
2:"You are practicing on your customers, and it is costing you a fortune. A boxer does not learn to punch on fight night, and you should not learn to handle objections in front of a real buyer. So before your first call, take ten minutes, grab a partner, and run the hardest objections you know. Say your answers out loud, again and again, until they sound calm and natural. When the buyer pushes back, you will not freeze, because you have heard it a hundred times already. Amateurs practice on the customer, and pros practice before the customer. Follow for more sales rules.",
3:"Do not quit your job yet, because your boss might be your first investor. Every month that paycheck lands, and most people spend it all and then say they have no money to start. Use it differently. Let your salary pay the bills, and let a piece of it fund your business, your tools, and your first customers. Build at night, sell on weekends, and keep going until the side income covers your life. Then you are not jumping off a cliff, you are walking across a bridge you already built. Quit when the numbers say so, not when you are angry. Follow for more money rules."}
for i,x in t.items():
    w=f'{D}-{i}'; os.makedirs(w,exist_ok=True)
    s=open('2026-12-18-1/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*?"\n',lambda m:'TEXT = "'+x+'"\n',s,flags=re.S)
    open(f'{w}/tts.py','w',encoding='utf-8').write(s)
    print(i,len(x.split()))
