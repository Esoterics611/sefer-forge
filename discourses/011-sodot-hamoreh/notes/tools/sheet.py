"""sheet.py <spreads dir> <out.png> [from] [to]: spreads side by side at two thirds, for the look of the pages."""
import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/s*.png')); a=int(sys.argv[3]) if len(sys.argv)>3 else 1; b=int(sys.argv[4]) if len(sys.argv)>4 else len(f)
ims=[Image.open(x) for x in f[a-1:b]]; ims=[i.resize((int(i.width*.72),int(i.height*.72)),Image.LANCZOS) for i in ims]
cols=2; w=max(i.width for i in ims); h=ims[0].height; rows=(len(ims)+cols-1)//cols
o=Image.new('L',(cols*w+10,rows*(h+10)),120)
for k,i in enumerate(ims): r,c=divmod(k,cols); o.paste(i,((cols-1-c)*(w+10),r*(h+10)))
o.save(sys.argv[2]); print(o.size)
