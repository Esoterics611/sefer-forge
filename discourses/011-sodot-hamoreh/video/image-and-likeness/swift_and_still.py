"""swift and still. Written by scripts/pamphlet-narration.py from image-and-likeness.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video/pictures/swift_and_still.py', 'Picture', {'He is swift': 'speech and silence', 'He runs': ['speech and silence', 1.2], 'stopping': 'the stop that', 'he halts': 'At times they are silent', 'lightning': 'at times they speak', 'on a dark night': 900})
