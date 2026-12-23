import re
D='2026-12-13'
t={1:("Never argue with a buyer. You can win the argument and still lose the sale. When they push back, agree first. Too busy? I get it. My best clients were busy too. Already have a supplier? Great. That means you already see the value. Agreeing lowers their guard. Arguing builds a wall. Then ask one simple question. If I could save you time, would you take a look? Agree. Redirect. Close. Fight the buyer, and you both lose. Follow for more sales rules.","-3%"),
2:("Do you know your numbers? Most salespeople don't. They just hope. Hope is not a plan. Write it down. One hundred calls. Twenty conversations. Five meetings. One deal. Now you know the price of a sale. Want two deals this week? Make two hundred calls. No guessing. No moods. No luck. Just math. Track every call, every meeting, every close. What you measure, you can grow. What you ignore, you lose. Follow for more sales rules.","-4%"),
3:("The best investment you will ever make is not a stock. It is you. A stock can crash. A skill stays with you forever. Most people spend money on things that lose value. A new phone. New shoes. A new car. Winners buy books, courses and coaching. Learn to sell. Learn to speak. Learn to negotiate. One new skill can double your income, and no market can take it away. Stop upgrading your stuff. Start upgrading yourself. Follow for more money rules.","-4%")}
for i,(x,r) in t.items():
    s=open(f'{D}-{i}/tts.py',encoding='utf-8').read()
    s=re.sub(r'TEXT = ".*"',lambda m:'TEXT = "'+x.replace('"','\\"')+'"',s); s=re.sub(r'rate="[^"]*"',f'rate="{r}"',s)
    open(f'{D}-{i}/tts.py','w',encoding='utf-8').write(s)
