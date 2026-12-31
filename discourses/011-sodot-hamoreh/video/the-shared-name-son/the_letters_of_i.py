"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('אנכי', 'I', 'i is what', 1), ('הייתי', 'I was', 'i was is', 1), ('ואהיה', 'and I will be', 'and i will', 1)]
