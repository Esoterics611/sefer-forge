"""in the beginning, in two heads: three.py, Heads."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from three import Heads as Picture  # noqa: E402,F401
