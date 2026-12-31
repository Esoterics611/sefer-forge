"""the kind and its single ones. Written by scripts/pamphlet-narration.py from the-shared-name-son.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-3/pictures/world.py', 'Flames', {'the keeping of its single ones': 'to keep its single ones', 'the one who succeeds': 900})
