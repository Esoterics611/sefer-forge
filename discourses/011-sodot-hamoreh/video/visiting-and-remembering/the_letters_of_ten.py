"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('י', 'ten', 'ten and who', 1), ('בן עשרים', 'twenty years old', 'old which is', 1), ('יו"ד', 'Yud: 20', 'the letter yud', 1), ('כתר', 'a crown', 'a crown found', 1), ('מצויר בכרבים', 'drawn in cherubs', 'drawn in cherubs', 1), ('בצורה חדשה', 'in a new form', 'in a new', 1)]
