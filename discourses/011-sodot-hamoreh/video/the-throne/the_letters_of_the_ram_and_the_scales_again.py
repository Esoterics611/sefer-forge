"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ט"מ', 'the Ram and the Scales', 'the letters of', 1), ('ה"ה', 'two of the letter Hey', 'the two of', 1), ('המטה', 'the staff', 'the staff by', 1)]
