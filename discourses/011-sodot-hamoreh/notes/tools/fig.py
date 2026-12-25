import sys; sys.path.insert(0,'/home/user/sefer-forge/scripts')
import importlib.util
from pathlib import Path
from PIL import Image
spec=importlib.util.spec_from_file_location('b','/home/user/sefer-forge/scripts/build-course-pdf.py'); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
ims=[Image.open(b.raster(Path(f'/home/user/sefer-forge/discourses/011-sodot-hamoreh/volume-{__import__("os").environ.get("VOL",1)}/figures/{f}.svg'),2)).convert('L') for f in sys.argv[2:]]
o=Image.new('L',(sum(i.width for i in ims)+20*len(ims),max(i.height for i in ims)),255); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+20
o.save(sys.argv[1])
