"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('חוה', 'Eve', 'eve her name', 1), ('חי', 'all that lives', 'lives', 1), ('קין', 'Cain', 'cain i have', 1), ('קניתי', 'I have acquired', 'acquired a man', 1), ('קניין', 'acquiring', 'acquiring and by', 1), ('קנאה', 'envy', 'envy for he', 1)]
