"""a passing shadow: three.py, Shadow."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from three import Shadow as Picture  # noqa: E402,F401
