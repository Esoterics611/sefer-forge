"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('יצר מתהו ממש', 'He formed the real out of chaos', 'he formed the', 1), ('מצורת השמים', 'from the form of the heavens', 'from the form', 1), ('מהשמות יצרם', 'from the Names He formed them', 'them since they', 1), ('הם צורת שמים', 'they are the form of the heavens', 'heavens', 2)]
