"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('לעמק', 'for depth', 'depth comes the', 1), ('עמלק', 'Amalek', 'amalek', 1), ('מעוקל', 'crooked', 'crooked and', 1), ('מקולקל', 'spoiled', 'spoiled and he', 1), ('עמ לק', 'the name cut in two', 'am lak and', 1), ('קל', 'of no weight', 'of no weight', 1)]
