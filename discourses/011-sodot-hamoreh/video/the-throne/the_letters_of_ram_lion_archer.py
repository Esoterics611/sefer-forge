"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('טא"ק', 'Ram, Lion, Archer', 'they are named', 1), ('שב"ג', 'Bull, Virgin, Goat', 'each letter is', 1), ('תמ"ד', 'Twins, Scales, Water Bearer', 'the first letter', 1), ('סע"ד', 'Crab, Scorpion, Fish', 'of a constellation’s', 1)]
