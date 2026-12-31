"""Moses weighs as much as all Israel. Written by scripts/pamphlet-narration.py from image-and-likeness.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-3/pictures/world.py', 'Loves', {'And now the two powers': 'Therefore if Israel', 'I will say to you it is true': 'weighs as much as all Israel'}, {'the love of God': 'Moses', 'the love of his son': 'all Israel'})
