"""ten and thirty-two: b.py, Paths."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from b import Paths as Picture  # noqa: E402,F401
