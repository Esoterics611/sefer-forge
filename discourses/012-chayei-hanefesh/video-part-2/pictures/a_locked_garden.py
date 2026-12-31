"""a locked garden: three.py, Garden."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from three import Garden as Picture  # noqa: E402,F401
