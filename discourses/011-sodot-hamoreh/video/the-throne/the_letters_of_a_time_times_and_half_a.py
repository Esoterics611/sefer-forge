"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('עידן עידנין ופלגי עדן', 'a time, times, and half a time', 'a time times', 1), ('מועד מועדים וחצי', 'an appointed time, appointed times, and a half', 'an appointed time', 1)]
