"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('גמל', 'camel', 'camel is a', 1), ('גלם', 'lump', 'lump and', 1), ('חומר', 'matter', 'matter the body', 1)]
