"""what remains of a man. Written by scripts/pamphlet-narration.py from image-and-likeness.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-3/pictures/world.py', 'Garment', {'For if it were alive of itself': 'remains of a man'})
