"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('שמיטה', 'release', 'release', 1), ('ג"ט', 'three and nine', 'three and nine', 1), ('י"ד', 'ten and four', 'ten and four', 1)]
