"""Written by scripts/pamphlet-narration.py; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import Words


class Picture(Words):
    ROWS = [('בנים אתם', 'you are sons', 'you are sons', 1), ('מתנבאים', 'prophesying', 'prophesying and in', 1), ('אהיה אשר אהיה', 'I will be what I will be', 'i will be', 1)]
