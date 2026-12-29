import re
T = {
1: ["Ask what happens if they do nothing. ",
"The best customer conversations that close sales make the cost of waiting real, ",
"before you ever pitch. ",
"Ask, what happens to your numbers if nothing changes by next quarter? ",
"Then let them answer, because their own words weigh more than any slide. ",
"Next, ask what that costs them each month, ",
"and write the number down where they can see it. ",
"Now your price is not an expense, it is the smaller of two costs. ",
"If they say nothing would change, ",
"then it is not a problem yet, so thank them and move on. ",
"A buyer who feels the cost of delay stops asking for more time. ",
"Follow for more ",
"sales rules. "],
2: ["Agree first, then show one proof. ",
"When you want to know how to answer customer doubts fast, ",
"start by agreeing that the doubt is fair, ",
"because arguing makes people dig in. ",
"Say, that is a fair worry, and here is what happened for a customer like you. ",
"Then give one specific example, with a real number and a real timeline. ",
"One clear proof beats ten claims, ",
"because a story is easier to believe than a promise. ",
"After that, stop talking and let the doubt breathe. ",
"If they are still unsure, ask what would make them feel safe, ",
"and answer only that one thing. ",
"Follow for more ",
"sales rules. "],
3: ["Stop buying things to look successful. ",
"The best money mindset shifts for independence start with one question: ",
"does this buy me freedom, or only a picture of freedom? ",
"A car payment of five hundred dollars a month is six thousand a year, ",
"and it only impresses strangers. ",
"The same six thousand in an index fund can grow into real income, ",
"that keeps paying you while you sleep. ",
"So buy assets first, and appearances last. ",
"Before any big purchase, wait thirty days, ",
"and ask who you are trying to impress. ",
"Rich looks quiet, because the money is working, not shining. ",
"Follow for more ",
"money rules. "],
}
for k, lines in T.items():
    p = f"2026-12-29-{k}/tts.py"
    s = open(p, encoding="utf-8").read()
    a = s.index("TEXT = ("); b = s.index("        )\n", a)
    body = "TEXT = (\n" + "".join(f"        {l!r}\n" for l in lines)
    s = s[:a] + body + s[b:]
    open(p, "w", encoding="utf-8").write(s)
