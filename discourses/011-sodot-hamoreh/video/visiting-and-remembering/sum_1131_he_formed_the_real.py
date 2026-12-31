"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Sums


class Picture(Sums):
    N = 1131
    ROWS = [('יצר מתהו ממש', 'He formed the real out of chaos', 'He formed the real out of chaos', 1), ('מצורת השמים', 'from the form of the heavens', 'from the form of the heavens', 1), ('מהשמות יצרם', 'from the Names He formed them', 'from the Names He formed them', 1), ('הם צורת שמים', 'they are the form of the heavens, the same letters', 'they are the form of the heavens, the same letters', 1)]
