"""the serpent comes to Eve. Written by scripts/pamphlet-narration.py from image-and-likeness.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hand import Serpent as Picture  # noqa: E402,F401
