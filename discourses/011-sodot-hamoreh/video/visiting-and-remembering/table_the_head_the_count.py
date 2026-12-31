"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['', 'The head', 'The count'], ['The moon', 'Nisan, the head of the months', 'The births, from Tishrei'], ['The sun', 'Tishrei, the head of the year', 'The turnings, from Nisan']]
    CUES = [[(' The moon', 1), ('The head Nisan, the head of the months', 1), ('The count The births, from Tishrei', 1)], [(' The sun', 1), ('The head Tishrei, the head of the year', 1), ('The count The turnings, from Nisan', 1)]]
