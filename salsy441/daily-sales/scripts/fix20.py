s=open('mkr20.py',encoding='utf-8').read()
for a,b in [
('B["aL"] = 70 + 20 * math.sin(t * 8)','B["aL"] = 70 + 20 * math.sin(t * 8) if t < T(76) else 20'),
('"THURSDAY 10:00", BLU, sc=u','"THURSDAY 10:00", BLU, sc=u'),
('tag(d, 545, 1010, "THURSDAY','tag(d, 545, 925, "THURSDAY'),
('"the|s ORDER|h you|s show|s your", "options,|s because|s the|s FIRST|h", "NUMBER|b becomes", "the|s YARDSTICK.|h"','"the|s ORDER|h you|s show|s your|s options,|s", "because|s the|s FIRST|h NUMBER|h", "becomes|s the|s YARDSTICK.|b"'),
('MISS|b a|b DAY,|b','MISS|b A|b DAY,|b')]:
    assert a in s,a; s=s.replace(a,b)
open('mkr20.py','w',encoding='utf-8').write(s)
