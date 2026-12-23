# prev.sh <folder> : preview near the end of each scene and mid scene
PREVIEW=$(/c/Python313/python - "$1" <<'P'
import sys,json,re
src=open(sys.argv[1]+'/render.py',encoding='utf-8').read()
w=json.load(open(sys.argv[1]+'/words.json'));ns={}
a=src.index('SC = ['); exec(src[a:src.index('\n]\n',a)+3],ns)
i=0;o=[]
for L in ns['SC']:
    n=sum(len(x.split()) for x in L); a=w[i]['t']; i+=n; b=w[i]['t'] if i<len(w) else w[-1]['t']+1.5
    if n>5:o.append((a+b)/2)
    o.append(b-.2)
print(','.join(f'{x:.2f}' for x in [0,.5,1]+o))
P
) 
rm -f $1/prev_*; PREVIEW=$PREVIEW /c/Python313/python $1/render.py $1 && /c/Python313/python - $1 <<'P'
import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/prev_*.png'));W,H=330,586;c=7
s=Image.new('RGB',(c*W,-(-len(f)//c)*H))
for i,x in enumerate(f): s.paste(Image.open(x).resize((W-6,H-6)),(i%c*W,i//c*H))
s.save(sys.argv[1]+'/sheet.png');print(len(f))
P
