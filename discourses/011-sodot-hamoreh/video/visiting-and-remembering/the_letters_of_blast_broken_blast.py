"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תש"ת', 'blast, broken, blast', 'three', 1), ('תשר"ת', 'blast, broken, trembling, blast', 'groups', 1), ('תר"ת', 'blast, trembling, blast', 'of letters', 1)]
