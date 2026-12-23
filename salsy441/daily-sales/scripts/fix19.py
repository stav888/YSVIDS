def sub(f,*prs):
    s=open(f,encoding='utf-8').read()
    for a,b in prs:
        assert a in s,(f,a); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
sub('mkr19.py',
('P["mood"] = "happy"; P["aR"] = 110\n            tag(d, 545, 1150, "TRUST: DONE"','P["mood"] = "happy"\n            tag(d, 545, 1150, "TRUST: DONE"'),
('if t > T(9): tag(d, 560, 1180, "-$10,000"','if t > T(9): P["aR"] = 25; tag(d, 560, 1180, "-$10,000"'),
('draw_char(d, X, G, P); u = abs(math.sin((t - t0) * 6)); glove(d, 560 + 110 * u, 1210); glove(d, 175, 1190)','X = 330 + 110 * abs(math.sin((t - t0) * 5)); draw_char(d, X, G, P); ci(d, X + 196, 1174, 44, RED, (130, 30, 28), 5); ci(d, X - 194, 1162, 44, RED, (130, 30, 28), 5)'),
('tag(d, 820, 950, "AMATEUR"','tag(d, 820, 935, "AMATEUR"'),('tag(d, 260, 950, "PRO"','tag(d, 260, 935, "PRO"'),
('tag(d, 545, 1150, "INVESTOR"','tag(d, 545, 1070, "INVESTOR"'),
('P["mood"] = "happy"; P["aR"] = 110; stack(d, 800, 10)','P["mood"] = "happy"; stack(d, 800, 10)'),
('tag(d, 740, 1060 + k * 125, s, c, sc=pop(t, T(i)), size=38); coin(d, 560,','tag(d, 780, 1060 + k * 125, s, c, sc=pop(t, T(i)), size=38); coin(d, 570,'),
('"ANGRY", RED, sc','"ANGRY", GRYC, sc'))
sub('engine.py',('Pool(max(2, os.cpu_count() - 4)','Pool(int(os.environ.get("RW", max(2, os.cpu_count() - 4)))'))
