"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 1214
    ROWS = [('צירוף האותיות', 'joining the letters', 'joining the letters', 1), ('כל המצות רוח הקדש', 'all the commandments are the holy spirit', 'all the commandments are the holy spirit', 1), ('שבעים לשונות', 'seventy languages', 'seventy languages', 1)]
