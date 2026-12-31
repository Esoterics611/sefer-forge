"""the camp. Written by scripts/pamphlet-narration.py from the-throne.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-2/pictures/one.py', 'Camp', {'The lion is Judah': 0.6, 'The ox is Joseph': 0.9, 'The eagle': 1.2, 'And the form of man': 1.5, 'form of man': 1.5, 'Joseph’s banner': 'Ephraim is in the west', 'were gathered into': 'within the camps'})
