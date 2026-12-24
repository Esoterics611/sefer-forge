import re,sys,io,contextlib,importlib.util
from pathlib import Path
sys.path.insert(0,'/home/user/sefer-forge/scripts')
spec=importlib.util.spec_from_file_location('b','/home/user/sefer-forge/scripts/build-course-he.py'); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
b.MAIN[0]='nefesh'; b.UNPOINTED[0]=True
with contextlib.redirect_stderr(io.StringIO()): h=b.prepare(Path(sys.argv[1]))
ps=[re.sub('<[^>]+>','',x) for d in re.findall(r'<div class="nusach">(.*?)</div>',h,re.S) for x in re.findall(r'<p[^>]*>(.*?)</p>',d,re.S)]
print(len(ps),'pieces; over 60:',[(len(x.split()),' '.join(x.split()[:6]),'…',' '.join(x.split()[-4:])) for x in ps if len(x.split())>60]); print('ending without a stop:',[' '.join(x.split()[-5:]) for x in ps if not re.search(r'[.,:;)"!?]\s*$',x)]); print('starting oddly:',[' '.join(x.split()[:4]) for x in ps if re.match(r'\s*[)\].,:;]',x)])
