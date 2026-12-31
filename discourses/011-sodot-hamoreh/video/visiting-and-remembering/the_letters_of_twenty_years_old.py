"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('בן עשרים', 'twenty years old', 'old the name', 1), ('יו"ד', 'Yud: 10, 6, 4', 'yud comes to', 1)]
