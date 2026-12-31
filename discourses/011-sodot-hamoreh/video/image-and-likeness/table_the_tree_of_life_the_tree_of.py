"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['The tree of life', 'The tree of knowledge'], ['The true', 'Good and evil, and the false, which is imagined'], ['What the intellect knows', 'Accepted opinions'], ['The contemplative intellect', 'The practical intellect, with the imagination'], ['Life', 'Death']]
    CUES = [[('The tree of life The true', 1), ('The tree of knowledge Good and evil, and the false, which is imagined', 1)], [('The tree of life What the intellect knows', 1), ('The tree of knowledge Accepted opinions', 1)], [('The tree of life The contemplative intellect', 1), ('The tree of knowledge The practical intellect, with the imagination', 1)], [('The tree of life Life', 1), ('The tree of knowledge Death', 1)]]
