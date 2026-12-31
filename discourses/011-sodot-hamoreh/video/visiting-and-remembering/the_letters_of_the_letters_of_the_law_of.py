"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('מ"ן הפ"ט', 'the letters of the law of judgment', 'these letters you', 1), ('דין המשפט', 'the law of judgment', 'the law of', 1)]
