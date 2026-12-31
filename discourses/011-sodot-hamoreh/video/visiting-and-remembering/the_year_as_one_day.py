"""the year as one day. Written by scripts/pamphlet-narration.py from visiting-and-remembering.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/012-chayei-hanefesh/video-part-2/pictures/one.py', 'Year', {'Nisan is the head': 'For Nisan is a head', 'Tishrei is the head': 'Tishrei is a head', 'Tammuz is the middle': 'Tammuz is the middle', 'Tevet is the middle': 'Tevet is the middle'})
