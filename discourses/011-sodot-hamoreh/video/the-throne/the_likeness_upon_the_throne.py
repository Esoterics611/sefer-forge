"""the likeness upon the throne. Written by scripts/pamphlet-narration.py from the-throne.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from animation.parts import again

Picture = again('discourses/011-sodot-hamoreh/video/hand.py', 'Living', {'among the living beings that': 'over the four living', 'among those who sit': 'over the throne a'})
