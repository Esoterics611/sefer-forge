"""same.py <volume dir> <name> <last>: which pages of the volume differ from the chapters' own prints (already read)."""
import subprocess,re,sys
from pathlib import Path
R=Path(sys.argv[1])/'pdf'; name=sys.argv[2]; last=int(sys.argv[3])
def pages(p):
    t=subprocess.run(['pdftotext','-layout',str(p),'-'],capture_output=True,text=True).stdout.split('\f')
    out=[]
    for x in t:
        x=re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]','',x)
        x=re.sub(r'\s+',' ',x).strip(); out.append(re.sub(r'\s*\d+$','',x))
    return out
v=pages(R/f'{name}.pdf'); v=v[:-1] if not v[-1] else v
at=2
for n in range(0,last+1):
    c=pages(Path('output/course')/f'{name}-{n:02d}.pdf'); c=[x for x in c[1:]]; c=c[:-1] if not c[-1] else c
    st=next((i for i in range(at,len(v)) if v[i]==c[0]),None)
    if st is None: print(n,'start not found'); continue
    seg=v[st:st+len(c)]; bad=[st+j+1 for j,(a,b) in enumerate(zip(seg,c)) if a!=b]
    print(f'{n:02d}: {len(c)} pages, volume p. {st+1}-{st+len(c)}, differing: {bad}'); at=st+1
print(len(v))
