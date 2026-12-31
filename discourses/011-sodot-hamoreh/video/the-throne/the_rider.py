"""the rider. Written by scripts/pamphlet-narration.py from the-throne.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-2/pictures/one.py', 'Rider', {'The rider moves': 'the rider too is', 'but outside it': 'but outside it', 'carries all': 'mover of the highest sphere'})
