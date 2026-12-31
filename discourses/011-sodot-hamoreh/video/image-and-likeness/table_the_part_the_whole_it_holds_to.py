"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['The part', 'The whole it holds to'], ['The body', 'The soul'], ['The understanding soul', 'The intellect']]
    CUES = [[('The part The body', 1), ('The whole it holds to The soul', 1)], [('The part The understanding soul', 1), ('The whole it holds to The intellect', 1)]]
