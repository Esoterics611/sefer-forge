"""three times, one Name: a.py, Three."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from a import Three as Picture  # noqa: E402,F401
