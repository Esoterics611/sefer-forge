"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('נתנה', 'gave it', 'gave it is', 1), ('גמול', 'recompense', 'recompense and', 1), ('עונש', 'punishment', 'punishment that is', 1)]
