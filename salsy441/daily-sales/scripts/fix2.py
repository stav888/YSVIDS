def sub(f,*prs):
    s=open(f,encoding='utf-8').read()
    for a,b in prs:
        assert a in s,(f,a); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
sub('2026-12-13-1/render.py',('P["mood"] = "happy"; P["look"] = 6; P["aR"] = 70 if t > T(70) else 25\n        if t > T(70): tag(d, 690, 1260,','P["mood"] = "happy"; P["look"] = 6; P["aR"] = 25\n        if t > T(70): tag(d, 545, 1290,'))
sub('2026-12-13-2/render.py',('        cloud(d, 760, 1050, pop(t, T(11)), "HOPE")\n        cross(d, 760, 1050, 120, (t - T(13))/.45, w=22)','        if t < T(16):\n            cloud(d, 760, 1050, pop(t, T(11)), "HOPE")\n            cross(d, 760, 1050, 120, (t - T(13))/.45, w=22)'),('            rr(d, 600, 1000, 940, 1440, 0, (255,255,255,0))\n',''))
sub('2026-12-13-3/render.py',('tag(d, 540, 960, "UPGRADE: YOU"','tag(d, 540, 880, "UPGRADE: YOU"'))
