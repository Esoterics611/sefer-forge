"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 620
    ROWS = [('עצמיית', 'of the essence', 'of the essence', 1), ('קדמוניית', 'ancient', 'ancient', 1), ('שבחדוש', 'in newness', 'in newness', 1), ('עשרים', 'twenty', 'twenty', 1), ('כתר', 'a crown', 'a crown', 1), ('מצויר בכרבים', 'drawn in cherubs', 'drawn in cherubs', 1), ('בצורה חדשה', 'in a new form', 'in a new form', 1)]
