import sys,glob,subprocess
from PIL import Image
pdf,out=sys.argv[1:3]
subprocess.run(['pdftoppm','-r','88','-f','2','-png',pdf,out+'/p'],check=True)
f=sorted(glob.glob(out+'/p-*.png'))
for k in range(0,len(f),2):
    ims=[Image.open(x).convert('L') for x in f[k:k+2]]
    w=sum(i.width for i in ims)+10; o=Image.new('L',(w,ims[0].height),200); x=w
    for i in ims: x-=i.width; o.paste(i,(x,0)); x-=10
    o.save(f'{out}/s{k//2+1:02}.png')
print(len(f),'pages')
