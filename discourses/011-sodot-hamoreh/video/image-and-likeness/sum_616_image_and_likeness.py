"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 616
    ROWS = [('צלם ודמות', 'image and likeness', 'image and likeness', 1), ('דורות', 'generations', 'generations', 1), ('למוד מצות', 'the study of the commandments', 'the study of the commandments', 1)]
