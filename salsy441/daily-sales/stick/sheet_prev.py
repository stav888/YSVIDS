import sys,glob
from PIL import Image
d=sys.argv[1]; fs=sorted(glob.glob(d+"/prev_??.??.png"))
ims=[Image.open(f).resize((360,640)) for f in fs]
s=Image.new("RGB",(360*len(ims),640))
for i,im in enumerate(ims): s.paste(im,(i*360,0))
s.save(d+"/sheet.png")
