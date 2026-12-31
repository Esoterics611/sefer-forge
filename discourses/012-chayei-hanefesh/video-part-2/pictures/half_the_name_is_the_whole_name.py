"""half the Name is the whole Name: two.py, Half."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from two import Half as Picture  # noqa: E402,F401
