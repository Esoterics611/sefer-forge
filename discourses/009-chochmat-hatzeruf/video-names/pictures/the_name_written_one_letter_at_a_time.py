"""the Name written one letter at a time: c.py, Slowly."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from c import Slowly as Picture  # noqa: E402,F401
