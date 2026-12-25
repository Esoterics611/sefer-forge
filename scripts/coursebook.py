"""A book's settings (`book.yaml`), with `joins:` opened: a book made of other books' chapters, each a part of it.

    joins:
      - {from: ../volume-1, label: "חלק ראשון", title: "אורח חיים", names: [["יום מועד", "חיי הנפש"]]}

Each part takes its volume's chapters and everything its volume says of the text (charts, lines, words mended), so a change in
a volume is a change in the whole; its secrets are numbered from א again. Used by build-course-he.py and check-coverage.py.
"""
from pathlib import Path

import yaml

LISTS, MAPS = ("lines", "prose"), ("twice", "charts", "together", "apart")


def load(folder: Path) -> dict:
    book = yaml.safe_load((folder / "book.yaml").read_text(encoding="utf-8"))
    for join in book.get("joins", []):
        sub = load(folder / join["from"])
        for k in LISTS:
            book.setdefault(k, []).extend(sub.get(k) or [])
        for k in MAPS:
            book.setdefault(k, {}).update(sub.get(k) or {})
        for i, part in enumerate(sub["parts"]):
            part = {**part, "files": [f"{join['from']}/{f}" for f in part["files"]]}
            if i == 0:
                part.update({k: join[k] for k in ("label", "title", "names", "line", "intro") if k in join}, restart=True)
            book.setdefault("parts", []).append(part)
    return book
