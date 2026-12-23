#!/usr/bin/env python3
"""The numbers a passage of חיי העולם הבא carries: for each paragraph of Gross's edition, the phrases of one to four
words marked with gershayim that share a value (three or more), by the plain reckoning. What Abulafia is read by
(course/understanding.md §7); a list to read from, not a result: chance pairs stand in it too.

    python scripts/number-chains.py [L17411]
"""
import sys,re; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parent))
import sourcelib as S
from collections import defaultdict
V=dict(zip('אבגדהוזחטיכלמנסעפצקרשת',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]));V.update(zip('ךםןףץ',[20,40,50,80,90]))
g=lambda s:sum(V.get(c,0) for c in s)
B='chayei-haolam-haba-gross'
for k in S.paragraphs(B):
    n=int(k[1:])
    if len(sys.argv)>1 and k!=sys.argv[1]: continue
    if not 14440<n<19760 or 15969<=n<16418: continue
    t=re.sub(r'\([^)]*\)',' ',S.text(B,k))
    w=t.split()
    m=['"' in x.strip('".,:') and len(re.sub('[^א-ת]','',x))>1 for x in w]
    d=defaultdict(list)
    for i in range(len(w)):
        for L in (1,2,3,4):
            if i+L>len(w): break
            seg=range(i,i+L)
            if sum(m[j] for j in seg)<L: continue          # every word marked with gershayim
            ph=' '.join(re.sub('[^א-ת ]','',w[j]) for j in seg); v=g(ph)
            if v>40: d[v].append((i,i+L,ph))
    out=[]
    for v,l in d.items():
        l2=[];seen=set();end=-1
        for a,b,p in l:
            key=''.join(sorted(p.replace(' ','')))
            if a>=end and p not in seen: l2.append(p);seen.add(p);end=b
        if len(l2)>=3: out.append((len(l2),v,l2))
    if out:
        print(f'\n[{k}]',' '.join(w[:6]))
        for c,v,l in sorted(out,reverse=True)[:7]: print('  ',v,' · '.join(l))
