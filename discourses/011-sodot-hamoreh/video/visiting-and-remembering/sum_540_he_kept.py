"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 540
    ROWS = [('שמר', 'he kept', 'he kept', 1), ('תקם', 'the letters of five hundred and forty', 'the letters of five hundred and forty', 1)]
