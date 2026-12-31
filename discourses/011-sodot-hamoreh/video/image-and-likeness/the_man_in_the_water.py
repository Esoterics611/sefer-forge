"""the man in the water. Written by scripts/pamphlet-narration.py from image-and-likeness.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video/pictures/the_man_in_the_water.py', 'Picture', {'in the water': 'engraved in water', 'It is not he': 'which is not it', 'and yet it is': 'though it is in'})
