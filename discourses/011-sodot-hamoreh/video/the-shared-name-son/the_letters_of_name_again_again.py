"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שם', 'name', 'name is derived', 1), ('שם בן ארבע אותיות', 'a name, a son of four letters', 'a name a', 1)]
