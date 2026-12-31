"""three become one: world.py, ThreeOne."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from world import ThreeOne as Picture  # noqa: E402,F401
