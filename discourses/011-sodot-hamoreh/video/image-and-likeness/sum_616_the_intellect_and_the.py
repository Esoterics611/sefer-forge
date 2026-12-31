"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 616
    ROWS = [('השכל והדמיון ידועים', 'the intellect and the imagination are known', 'the intellect and the imagination are known', 1), ('צלם ודמות', 'image and likeness', 'image and likeness', 1)]
