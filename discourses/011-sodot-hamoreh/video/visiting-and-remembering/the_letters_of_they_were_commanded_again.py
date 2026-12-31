"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('איפקוד', 'they were commanded', 'commanded it is', 1), ('פקד', 'he visited, he commanded', 'the word for', 1)]
