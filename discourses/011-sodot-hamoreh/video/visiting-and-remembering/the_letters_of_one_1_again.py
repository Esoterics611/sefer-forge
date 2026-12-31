"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('א', 'one: 1', 'one what is', 1), ('ד', 'four: 4', 'four what is', 1), ('נ', 'fifty: 50', 'fifty what is', 1), ('י', 'ten: 10', 'ten what is', 1)]
