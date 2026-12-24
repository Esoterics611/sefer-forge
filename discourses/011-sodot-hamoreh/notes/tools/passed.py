#!/usr/bin/env python3
"""What a woven volume passes over of Abulafia's words, written to <volume>/notes/passed-over.md, chapter by chapter,
so that Ronnie sees it and may put any of it back. From the chapters' built pages (check-coverage.py --passed).

    python3 discourses/011-sodot-hamoreh/notes/tools/passed.py volume-1
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

BOOK = Path("discourses/011-sodot-hamoreh") / sys.argv[1]
book = yaml.safe_load((BOOK / "book.yaml").read_text(encoding="utf-8"))
NAME = {"nefesh": "חיי הנפש", "sitrei": "סתרי תורה"}
out = ["# What is passed over, by chapter", "",
       "Written by `notes/tools/passed.py`; each line is Abulafia's words not printed in this volume (his lists of chapters, "
       "words about his own book, a quotation the Rambam's own words already bring, \"I will return to this\").", ""]
files = [(0, f) for p in book["parts"] if not p.get("numbered", True) for f in p["files"]]
files += list(enumerate([f for p in book["parts"] if p.get("numbered", True) for f in p["files"]], 1))
total = 0
for n, f in files:
    if not (BOOK / f).exists():
        continue
    r = subprocess.run([sys.executable, "scripts/check-coverage.py", str(BOOK), "--chapter", f"{n:02d}", "--passed"], capture_output=True, text=True).stdout
    title = re.search(r"(?m)^# (.+)$", (BOOK / f).read_text(encoding="utf-8")).group(1)
    out += [f"## {n:02d} {title}", ""]
    for line in r.splitlines():
        m = re.match(r"(nefesh|sitrei) .*passed over (\d+) letters", line)
        if m:
            total += int(m[2])
            out += [f"**{NAME[m[1]]}** ({m[2]} letters)", ""]
        elif line.startswith("    "):
            out += [f"- {line.strip()}"]
        if line.startswith("pieces"):
            out += [""]
(BOOK / "notes" / "passed-over.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(BOOK / "notes" / "passed-over.md", total, "letters")
