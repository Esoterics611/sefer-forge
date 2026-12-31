"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('צלם', 'image', 'image is the', 1), ('דמות', 'likeness', 'likeness is the', 1), ('השכל והדמיון ידועים', 'the intellect and the imagination are known', 'known to be', 1), ('צלם ודמות', 'image and likeness', 'likeness', 2), ('הצלם והדמות', 'the image and the likeness', 'likeness the meaning', 1), ('מפורש', 'explicit', 'explicit', 1)]
