#!/usr/bin/env python3
"""ספר הגאולה (Abulafia's first commentary on the Guide) from its hand transcription into the
JSON the source scripts read.

Usage:
    python scripts/geulah-import.py            # write sources/abulafia/geulah/sefer-hageulah.he.json
    python scripts/geulah-import.py --status   # which pages are checked against the image

The transcription, sources/abulafia/geulah/sefer-hageulah.txt, is written by hand from the page
images of R. Rafael Cohen's edition (its header says how). Each page opens with
"=== page N | checked" or "=== page N | tesseract"; its lines follow as the edition prints them.
The address is page.line: "7.4" is page 7, line 4. A page not yet checked is imported too, so
it can be searched, and the JSON lists it under "unchecked".
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "sources" / "abulafia" / "geulah" / "sefer-hageulah.txt"
OUT = SRC.with_suffix(".he.json")


def read() -> tuple[dict[str, list[str]], list[int]]:
    pages: dict[str, list[str]] = {}
    unchecked: list[int] = []
    cur = None
    for line in SRC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"=== page (\d+) \| (checked|tesseract)", line)
        if m:
            cur = m.group(1)
            pages[cur] = []
            if m.group(2) != "checked":
                unchecked.append(int(cur))
            continue
        if cur is None or line.startswith("#"):
            continue
        if line.strip():
            pages[cur].append(line.strip())
    return pages, unchecked


def main(argv: list[str]) -> int:
    pages, unchecked = read()
    if "--status" in argv:
        done = [int(p) for p in pages if int(p) not in unchecked]
        print(f"{len(pages)} pages; checked {len(done)}: {done}")
        print(f"not yet checked against the image: {unchecked}")
        return 0
    data = {
        "title": "Sefer HaGeulah",
        "heTitle": "ספר הגאולה",
        "language": "he",
        "versionTitle": "R. Rafael Cohen ed., from MS Jerusalem 8°1303 and MS Leipzig 39; hand transcription",
        "versionSource": "https://archive.org/details/AbrahamAbulafiaAStarterKit (sefergeula.pdf)",
        "generated_by": "scripts/geulah-import.py (do not edit; edit sefer-hageulah.txt and rerun)",
        "generated_from": "sources/abulafia/geulah/sefer-hageulah.txt",
        "unchecked": unchecked,
        "schema": {"nodes": []},
        "text": pages,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(pages)} pages, {sum(map(len, pages.values()))} lines; "
          f"{len(unchecked)} not yet checked")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
