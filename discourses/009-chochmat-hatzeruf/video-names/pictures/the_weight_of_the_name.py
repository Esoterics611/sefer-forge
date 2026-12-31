"""the weight of the Name: a.py, Weight."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from a import Weight as Picture  # noqa: E402,F401
