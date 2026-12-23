p='topics-log.md'; s=open(p,encoding='utf-8').read()
assert '- 2026-12-20 |' not in s
s=s.rstrip('\n')+'''
- 2026-12-20 | how to cold call: stop asking "how are you today?" | 1-how-to-cold-call.mp4 | scheduled 2026-12-20 08:40 ET / 15:40 Israel | cover 5.1 s | search: how to cold call (157K, +1000%) | #salestok #sales #salestips #entrepreneur #coldcall
- 2026-12-20 | show your highest price first | 2-highest-price-first.mp4 | scheduled 2026-12-20 13:10 ET / 20:10 Israel | cover 1.5 s | search: pricing tricks for more sales (2.28M, +96%) | #salestok #sales #salestips #entrepreneur #pricingstrategy
- 2026-12-20 | you don't need motivation, you need proof | 3-proof-not-motivation.mp4 | scheduled 2026-12-20 16:35 ET / 23:35 Israel | cover 2.2 s | search: self growth motivation (263K, +1000%) | #salestok #sales #entrepreneur #mindset #selfgrowth
- 2026-12-20 | PHOTO (Claude Design): freedom has a number, do you know yours | photo-freedom-number.jpg | scheduled 2026-12-20 10:55 ET / 17:55 Israel | search: financial independence and money management (106K, +46%) | #moneytok #money #wealth #entrepreneur #financialindependence
- 2026-12-20 | STORY image (user posts from phone): four words -> video 1 | story-four-words.jpg | suggested 16:02 / 20:33 / 23:53 Israel
'''
open(p,'w',encoding='utf-8').write(s)
p='search-topics.md'; L=open(p,encoding='utf-8').read().split('\n'); n=0
for i,l in enumerate(L):
  if any(l.startswith('- '+k+' |') for k in('self growth motivation','financial independence and money management','pricing tricks for more sales','how to cold call')) and '[used' not in l: L[i]=l+' [used 2026-12-20]'; n+=1
open(p,'w',encoding='utf-8').write('\n'.join(L)); print(n)
p='PLAYBOOK.md'; s=open(p,encoding='utf-8').read()
s=s.rstrip('\n')+'''

## Notes 2026-12-20
- Claude Design free export: Share > Export > More formats and apps > ZIP. Unzip, then render with Edge headless using its own --user-data-dir.
- Studio cover editor: drag the frame handle (clicking the strip is unreliable); time is about offset/378 x duration. Check the chosen frame has no half-drawn text.
'''
open(p,'w',encoding='utf-8').write(s)
