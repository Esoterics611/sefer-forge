"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('לב בנפש כמלך במלחמה', 'the heart in the soul is like a king at war', 'the first letters', 1), ('לבבך', 'your heart', 'your heart', 1)]
