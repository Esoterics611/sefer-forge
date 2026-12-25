# chk.py <a.src> …: the ends given are in the text, in order; pieces over 60 words named
import re,sys
sys.path.insert(0,'/home/user/sefer-forge/scripts'); import sourcelib as L
W={'nefesh':'chayei-hanefesh-pdf','sitrei':'sitrei-torah-pdf'}
for f in sys.argv[1:]:
    pos={}; last=None
    for line in open(f).read().split('\n'):
        m=re.match(r'@(-?) ?(nefesh|sitrei) ([\d.]+)(?: עד: (.+))?$',line)
        if m: last=(m[2],m[3]); neg,end=m[1],m[4]
        elif line.startswith('@| '): neg,end='',line[3:]
        elif line=='@.': neg,end='',None
        elif line=='@- .': neg,end='-',None
        else: continue
        t=L.text(W[last[0]],last[1]); p=pos.get(last,0)
        if end is None: q=len(t)
        else:
            h=L.locate(t,end,p)
            if not h: print('MISSING',last,end); continue
            q=h[1]
        n=len(re.sub(r'\([^)]*\)','',t[p:q]).split())
        if n>60 and not neg: print('LONG',n,last,(end or '')[-50:])
        if n<2 and not neg: print('EMPTY',last,end)
        pos[last]=q
