"""gold within silver. Written by scripts/pamphlet-narration.py from visiting-and-remembering.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-3/pictures/world.py', 'Apples', {'golden apples stored': 'through which one sees', 'better than its revealed side': 'apples of gold'})
