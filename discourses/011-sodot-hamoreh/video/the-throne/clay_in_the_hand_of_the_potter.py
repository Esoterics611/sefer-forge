"""clay in the hand of the potter. Written by scripts/pamphlet-narration.py from the-throne.yaml; never by hand."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hand import Potter as Picture  # noqa: E402,F401
