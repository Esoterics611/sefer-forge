"""The printed contents page against the titles' real pages (outline, level 1, in order)."""
import pymupdf,re,sys
d=pymupdf.open(sys.argv[1]); t=re.sub('[\u200e\u200f\u202a-\u202e\u2066-\u2069]','',d[1].get_text())
nums=[int(x) for x in re.findall(r'^\s*(\d+)\s*$',t,re.M)]; want=[p for l,_,p in d.get_toc() if l==1 and p>2]
print('contents',nums); print('titles  ',want)
