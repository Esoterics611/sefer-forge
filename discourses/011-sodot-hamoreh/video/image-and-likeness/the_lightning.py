"""the lightning. Written by scripts/pamphlet-narration.py from image-and-likeness.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video/pictures/the_lightning.py', 'Picture', {'is day': 'it day', 'flashes #3': 900, 'and again': 900, 'so little': 900, 'constant light': 900, 'for him is': 900})
