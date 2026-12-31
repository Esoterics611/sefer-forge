"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('תקיעה', 'tekiah', 'tekiah the blast', 1), ('שברים', 'shevarim', 'shevarim the broken', 1), ('תרועה', 'teruah', 'teruah the trembling', 1)]
