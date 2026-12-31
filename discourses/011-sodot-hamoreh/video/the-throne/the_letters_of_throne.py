"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('כסא', 'throne', 'throne points to', 1), ('כיסוי', 'covering', 'covering of a', 1), ('עולם', 'world', 'world whose name', 1), ('עלום', 'concealed', 'concealed and hidden', 1)]
