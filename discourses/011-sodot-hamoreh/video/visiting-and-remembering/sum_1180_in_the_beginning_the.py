"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 1180
    ROWS = [('בראשית מרכבה', 'in the beginning, the Chariot', 'in the beginning, the Chariot', 1), ('ראש מכתב בריה', 'the head of writing is a creature', 'the head of writing is a creature', 1)]
