"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('עצמיית', 'of the essence', 'of the essence', 1), ('קדמוניית', 'ancient', 'ancient', 1), ('קדמוניית שבחדוש', 'ancient, in newness', 'ancient in newness', 1), ('מחדש הצורה', 'making the form new', 'making the form', 1)]
