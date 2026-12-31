"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('בלימה', 'without what', 'what one word', 1), ('בלי', 'without', 'without and', 1), ('מה', 'what', 'what', 2)]
