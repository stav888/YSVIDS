def sub(f,*prs):
    s=open(f,encoding='utf-8').read()
    for a,b in prs:
        assert a in s,(f,a); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
sub('2026-12-11-1/render.py',('label, 78*s,','label, (78 if len(label)<7 else 62)*s,'),('txt(d,710,G-50,"RESULTS",50*pop(t,T(83)),(255,255,255))','tag(d,560,900,"RESULTS",DRK,sc=pop(t,T(83)),size=50)'))
sub('2026-12-11-2/render.py',('for k in range(12):\n            x=440+((k*100+t*170)%720)','for k in range(7):\n            x=440+((k*103+t*170)%721)'),('xx=X+90+k*70','xx=X+170+k*70'),('if t>T(61): P["aL"]=P["aR"]=60','if t>T(61): P["aL"]=P["aR"]=35'),('T(64),680,900','T(64),680,1050'))
sub('2026-12-11-3/render.py',(',BLU)\n        arc',',RED)\n        arc'),('1.2,RED if t<T(63) else GRN)','1.2,RED)'))
