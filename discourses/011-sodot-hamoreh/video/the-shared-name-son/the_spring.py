"""the spring. Written by scripts/pamphlet-narration.py from the-shared-name-son.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-3/pictures/world.py', 'Spring', {'which flows out on every side': 'likened to a spring', 'those near to it': 'which waters on'})
