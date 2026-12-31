"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('ט"מ', 'the Ram and the Scales', 'the ram and', 1), ('ה"ה', 'the two letters Hey', 'the two letters', 1)]
