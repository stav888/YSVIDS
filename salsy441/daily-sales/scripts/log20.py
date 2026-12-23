import re,datetime
# retention
R='''2026-12-20,They Said No (never take no personally),old,5.97,1.4,1
2026-12-20,Stack Small Yeses,old,7.55,3.5,1
2026-12-20,Lifestyle Creep,old,5.74,3.1,1
2026-12-20,Stop Emailing,old,5.74,2.2,1
2026-12-20,Decision Maker,old,5.31,2.5,1
2026-12-20,Next Step,old,6.75,3.8,1
2026-12-20,Certainty Sells,old,6.97,2.1,1
2026-12-20,Waiting Costs You,old,5.22,3.9,1
2026-12-20,Never Prejudge,old,8.70,7.1,1
2026-12-20,Ask Dont Pitch,old,8.13,1.3,1
2026-12-20,Invest In Yourself,old,5.55,4,1
2026-12-20,Know Your Numbers,old,5.95,4.1,1
2026-12-20,Income Streams,old,5.89,3,1
2026-12-20,Referrals,old,7.76,4.2,1
2026-12-20,Ask For The Close,old,7.17,3.8,1
2026-12-20,One Big Deal,old,5.29,2.7,1
2026-12-20,Too Expensive,old,7.08,4,1
2026-12-20,Skipping Coffee,old,6.50,2.8,1
'''
s=open('retention.csv',encoding='utf-8').read().rstrip('\n')+'\n'
if '2026-12-20,' not in s: open('retention.csv','w',encoding='utf-8').write(s+R)
log=open('topics-log.md',encoding='utf-8').read().splitlines()
now=datetime.datetime(2026,12,20,8,2); out=[]
rows='''19 23:05 84 3 0
19 19:20 67 2 0
19 17:05 78 1 0
19 14:50 83 1 0
18 22:20 95 3 0
18 19:10 97 4 0
18 16:50 81 1 0
18 14:40 79 8 1
17 22:55 80 3 0
17 19:50 85 6 0
17 17:35 71 1 0
17 15:25 64 7 0
16 22:40 77 2 0
16 19:25 81 10 0
16 17:20 72 1 0
16 15:10 70 4 0
15 22:10 199 14 0
15 18:50 203 6 1
15 16:40 178 2 0
15 14:35 218 9 0
14 22:40 97 10 0
14 19:20 73 5 0
14 17:15 191 0 0
14 14:55 62 7 0
13 23:25 87 11 0
13 20:05 74 3 1
13 17:50 59 1 0
13 15:40 ? ? ?
12 23:10 418 9 0
12 19:35 416 11 0
12 15:05 419 13 0
11 22:20 133 7 0
11 18:55 132 2 0
11 14:40 130 2 0'''
for r in rows.splitlines():
    day,hm,v,l,c=r.split()
    if v=='?': continue
    d=f'2026-12-{day}'
    for L in log:
        if L.startswith('- '+d) and hm+' Israel' in L:
            p=[x.strip() for x in L.split('|')]; f=re.sub(r'\.(mp4|jpg)$','',p[2].split(' ')[0]); tags=[x for x in p if x.startswith('#')][0]
            h=(now-datetime.datetime.fromisoformat(d+' '+hm)).total_seconds()/3600
            out.append(f'2026-12-20 08:02,{f},{tags},{h:.1f},{v},{l},{c}'); break
    else: print('nomatch',r)
open('tags-results.csv','a',encoding='utf-8').write('\n'.join(out)+'\n'); print(len(out))
