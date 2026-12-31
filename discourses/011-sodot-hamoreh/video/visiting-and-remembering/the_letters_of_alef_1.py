"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('א', 'Alef: 1', 'alef is one', 1), ('י', 'Yud: 10', 'yud is ten', 1), ('ק', 'Kuf: 100', 'kuf is a', 1), ('אור', 'light', 'light and of', 1), ('העולם כלו', 'the whole world', 'the whole world', 1)]
