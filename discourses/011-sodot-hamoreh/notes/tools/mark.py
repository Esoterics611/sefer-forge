"""Mark a secret's rows ☑ in a volume's tracker, only after its checks pass now: every quotation and reckoning, every letter,
the kept PDF the one last built, its proof at 0 errors, and its reading written down. Stops if no row was marked.

    python discourses/011-sodot-hamoreh/notes/tools/mark.py volume-1 9 [10 ...]
"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

D = Path(__file__).resolve().parents[2]
ROOT = D.parents[1]
LETTER = " אבגדהוזחטי"


def run(*a: str) -> tuple[int, str]:
    r = subprocess.run([sys.executable, *a], cwd=ROOT, capture_output=True, text=True, check=False)
    return r.returncode, r.stdout + r.stderr


def main() -> None:
    vol = D / sys.argv[1]
    book = yaml.safe_load((vol / "book.yaml").read_text(encoding="utf-8"))
    first = [f for p in book["parts"] if not p.get("numbered", True) for f in p["files"]]      # secret 0: the opening
    files = [f for p in book["parts"] if p.get("numbered", True) for f in p["files"]]
    track = vol / "notes" / "sections.md"
    reads = (vol / "notes" / "read-through.md").read_text(encoding="utf-8")
    for n in map(int, sys.argv[2:]):
        nn = f"{n:02d}"
        pdf = f"{book['name']}-{nn}.pdf"
        jobs = [("scripts/check-section.py", str(vol / (files[n - 1] if n else first[0]))), ("scripts/check-coverage.py", str(vol), "--chapter", nn),
                ("scripts/proof-pdf.py", str(vol / "pdf" / pdf), "--profile", "course-he")]
        with ThreadPoolExecutor(3) as ex:
            out = list(ex.map(lambda j: run(*j), jobs))
        assert out[0][0] == 0 and out[1][0] == 0, out[0][1] + out[1][1]
        assert " 0 error(s)" in out[2][1], out[2][1]
        built = ROOT / "output" / "course" / pdf
        assert not built.exists() or built.read_bytes() == (vol / "pdf" / pdf).read_bytes(), f"{pdf}: the kept PDF is not the one built"
        assert pdf in reads, f"{pdf}: no reading written down"
        t = track.read_text(encoding="utf-8")
        new, k = re.subn(rf"^(\| {n}\.\d+ \|.*\| )[◐☐☑] \|$", r"\1☑ |", t, flags=re.M)
        assert k, f"no row of secret {n} in the tracker"
        track.write_text(new, encoding="utf-8")
        print(f"{pdf}: checks pass, {k} row(s) ☑")


if __name__ == "__main__":
    main()
