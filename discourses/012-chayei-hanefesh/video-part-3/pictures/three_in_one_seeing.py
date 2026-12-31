"""three in one seeing: world.py, Seeing."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from world import Seeing as Picture  # noqa: E402,F401
