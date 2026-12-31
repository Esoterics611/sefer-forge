"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ב"א א"ה ו"ה', 'In the beginning God created the heavens and the earth', 'six letters the', 1)]
