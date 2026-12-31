"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('כח', 'power', 'power of the', 1), ('אלד"א', 'year one', 'these letters and', 1), ('בלה"ו', 'year two', 'these which are', 1)]
