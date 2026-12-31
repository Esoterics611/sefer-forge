"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('מילה', 'circumcision', 'circumcision is cutting', 1), ('ערלה', 'foreskin', 'foreskin is covering', 1), ('פריעה', 'uncovering', 'uncovering is revealing', 1)]
