"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Table


class Picture(Table):
    ROWS = [['The letter', 'What is made new', 'The witness'], ['א, one', 'Every day', 'The year'], ['ד, four', 'The four turnings', 'The year'], ['נ, fifty', 'The jubilee', 'The world'], ['י, ten', 'The ten days of return', 'The soul']]
    CUES = [[('The letter א, one', 1), ('What is made new Every day', 1), ('The witness The year', 1)], [('The letter ד, four', 1), ('What is made new The four turnings', 1), ('The witness The year', 2)], [('The letter נ, fifty', 1), ('What is made new The jubilee', 1), ('The witness The world', 1)], [('The letter י, ten', 1), ('What is made new The ten days of return', 1), ('The witness The soul', 1)]]
