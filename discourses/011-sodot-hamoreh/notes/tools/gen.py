"""Expand '@@ addr[-addr] ; cut words | cut words ; from=… ; to=…' lines into quotation blocks with the library's exact words."""
import sys,re
sys.path.insert(0,'/home/user/sefer-forge/scripts'); import sourcelib as L
def block(spec):
    out=[]; addrs=[]
    for one in spec.split('&&'):
        parts=[x.strip() for x in one.split(';')]; a=parts[0]; opt={k:v for k,v in (p.split('=',1) for p in parts[1:] if '=' in p)}
        cuts=[c.strip() for p in parts[1:] if '=' not in p for c in p.split('|') if c.strip()]
        t=L.text('moreh-nevuchim','Prefatory Remarks'+a[1:] if a.startswith('0.') else 'Part '+re.sub(r'^(\d)\.0\.',r'\1.Introduction.',a)); addrs.append(a)
        lo=0; hi=len(t)
        if 'from' in opt: h=L.locate(t,opt['from']); assert h,(a,'from',opt['from']); lo=h[0]
        if 'to' in opt: h=L.locate(t,opt['to'],lo); assert h,(a,'to',opt['to']); hi=h[1]+len(re.match(r'[׳״.,;:!?)]*',t[h[1]:])[0])
        # keep an opening quote mark of the first word
        while lo>0 and t[lo-1] in '״׳(': lo-=1
        pcs=[]; p=lo
        for c in cuts:
            h=L.locate(t,c,p); assert h,(a,c); e=h[1]+len(re.match(r'[׳״.,;:!?)]*',t[h[1]:])[0]); pcs.append(t[p:e].strip(' –')); p=e
        pcs.append(t[p:hi].strip(' –'))
        if lo>0: pcs[0]='… '+pcs[0] if not re.search(r'[.!?]\s*[״׳(]*$',t[:lo]) else pcs[0]
        if hi<len(t) and not re.search(r'[.!?]$',pcs[-1]): pcs[-1]=pcs[-1].rstrip(' ,;:–')+'\u00a0…'
        for x in pcs:
            n=len(x.split()); 
            if n>60: print('OVER 60',a,n,x[:50],file=sys.stderr)
        out+=pcs
    span=addrs[0] if len(addrs)==1 else f'{addrs[0]}-{addrs[-1]}'
    return '\n>\n'.join('> '+x.replace(' –','\u00a0–') for x in out)+' {{moreh '+span+'}}'
BAD=[]
def safe(spec):
    try: return block(spec)
    except AssertionError as e: BAD.append(e); return ''
src=open(sys.argv[1],encoding='utf-8').read()
print(re.sub(r'^@@ (.+)$',lambda m:safe(m[1]),src,flags=re.M),end='')
for e in BAD: print('NOT FOUND',e,file=sys.stderr)
sys.exit(bool(BAD))
