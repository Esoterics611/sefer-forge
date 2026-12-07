#!/usr/bin/env python3
"""Turn the text of a printed edition, read from its PDF, into the JSON the scripts read.

The editions here were read from their PDFs (scripts/pdf-font-decode.py: the PDF's own
type, decoded; or the OCR of a scan) into one text file each, kept in sources/ as the raw
copy and never edited: a "=== page N ===" line before each PDF page, the page's lines in
reading order, an empty line where a paragraph ends, a tab between the cells of a table.
One file can hold several works (Gross prints שערי צדק and סולם העליה in one book).

Each work is an entry in sources/sources.yaml with `importer: edition` and an `edition:`
block saying how to read it:

    edition:
      pages: 7-72                  # the PDF pages of this work in the raw file
      printed: [7, 1, hebrew]      # PDF page 7 is the printed page 1 (א); or arabic
      head: "שערי צדק"             # the running head: a page's first line, if it has these words
      head_re: "^דרך"              # or if it matches this (a head that names only the section)
      headings:                    # the words that open its sections, in order
        - "הקדמה"
        - {at: "החלק הב'", title: "דרך א' חלק ב'"}   # opening words, and the section's name
      drop: ["^הערות( ה?קורא)?:$"] # lines to leave out (regular expressions)
      corrections: sources/abulafia/school/shaarei-tzedek-sulam-haaliyah.corrections.yaml
                                   # one per raw file (its lines are the keys)

The running head and the page number (a page's last line, a numeral) are left out. A
paragraph the page cuts off (its last line ends without . or :) is joined to the first
paragraph of the next page. Section N is the Nth heading (in the JSON's schema), so the
address is section.paragraph, as for the works from hebrew.grimoar.cz: `sulam-haaliyah
3.12`. Text before the first heading is section 0. A heading that stands alone becomes the
section's title (in the schema); one run into its paragraph stays in the text as well. The printed page is marked where it
begins (<i data-overlay="Pages" data-value="מט"></i>; ⟦עמ' מט⟧ in the markdown). Rows of
a table (cells set apart by tabs) become ⟦טבלה: c | c / c | c⟧.

Corrections (decoding errors put right by reading the page image) are keyed, as for
Gross's OCR, by the raw line a paragraph starts on: [old, new] with old found once in the
paragraph; [ALL, ''] drops the paragraph, [ALL, text] replaces it.

    python scripts/edition-import.py [work ...]          # write the JSON (all such works)
    python scripts/edition-import.py --check             # stale or missing JSON, bad corrections
    python scripts/edition-import.py --where <work> <address>   # its PDF page and raw lines
    python scripts/edition-import.py --headings <work>   # short lines that could open sections
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "sources" / "sources.yaml"
PAGE = re.compile(r"^=== page (\d+) ===$")
NUMERAL = re.compile(r"^[-–\s]*(?:[א-ת][א-ת\"'׳״]{0,4}|\d{1,4})[-–\s]*$")
LETTERS = re.compile(r"[^א-ת0-9]")
ENDS = (".", ":", "!", "?", "׃")
HEB = "אבגדהוזחטיכלמנסעפצקרשת"


def heb(n: int) -> str:
    """A Hebrew numeral without marks (קכט; טו, טז for 15, 16)."""
    out = ""
    for v, ch in ((400, "ת"), (300, "ש"), (200, "ר"), (100, "ק")):
        while n >= v:
            out, n = out + ch, n - v
    if n in (15, 16):
        return out + ("טו" if n == 15 else "טז")
    tens = "יכלמנסעפצ"
    if n >= 10:
        out, n = out + tens[n // 10 - 1], n % 10
    return out + (HEB[n - 1] if n else "")


def letters(s: str) -> str:
    """The letters and digits alone (no tags, points, marks or spaces), for matching."""
    return LETTERS.sub("", re.sub(r"[֑-ׇ]", "", re.sub(r"<[^>]+>", "", s)))


def works() -> dict:
    cat = yaml.safe_load(CATALOG.read_text(encoding="utf-8"))["works"]
    return {k: v for k, v in cat.items() if v.get("importer") == "edition"}


def raw_pages(path: Path) -> dict[int, list[tuple[int, str]]]:
    """{PDF page: [(raw line number, text)]}."""
    pages: dict[int, list[tuple[int, str]]] = {}
    cur = None
    for n, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        m = PAGE.match(line)
        if m:
            cur = pages.setdefault(int(m.group(1)), [])
        elif cur is not None:
            cur.append((n, line))
    return pages


def page_span(spec: str) -> range:
    a, _, b = str(spec).partition("-")
    return range(int(a), int(b or a) + 1)


def printed(ed: dict, pdf: int) -> str:
    first_pdf, first_no, kind = ed["printed"]
    n = pdf - first_pdf + first_no
    return heb(n) if kind == "hebrew" else str(n)


def blocks(ed: dict, pages: dict) -> list[dict]:
    """The work's paragraphs in order: {lines: [(raw line, text)], page: printed page where
    it starts, pages: [(index into lines, printed page)] where a new page begins in it}."""
    head = letters(ed.get("head", ""))
    head_words = [letters(w) for w in ed.get("head", "").split()]
    drops = [re.compile(d) for d in ed.get("drop", [])]
    out: list[dict] = []
    for pdf in page_span(ed["pages"]):
        lines = list(pages.get(pdf, []))
        body = [i for i, (_, t) in enumerate(lines) if t.strip()]
        if body and (head or ed.get("head_re")):
            first = lines[body[0]][1]
            w = [letters(x) for x in first.split()]
            if len(w) <= 12 and (any(h in w for h in head_words)
                                 or (ed.get("head_re") and re.search(ed["head_re"], first.strip()))):
                lines[body[0]] = (lines[body[0]][0], "")
        body = [i for i, (_, t) in enumerate(lines) if t.strip()]
        if body and NUMERAL.match(lines[body[-1]][1]):
            lines[body[-1]] = (lines[body[-1]][0], "")
        lines = [(n, "" if any(d.search(t.strip()) for d in drops) else t) for n, t in lines]
        page = printed(ed, pdf)
        cur: list[tuple[int, str]] = []
        paras: list[list[tuple[int, str]]] = []
        for n, t in lines:
            if t.strip():
                cur.append((n, t.strip()))
            elif cur:
                paras.append(cur)
                cur = []
        if cur:
            paras.append(cur)
        for k, p in enumerate(paras):
            if k == 0 and out and not out[-1]["closed"] and not is_heading(ed, p):
                out[-1]["pages"].append((len(out[-1]["lines"]), page))
                out[-1]["lines"] += p
            else:   # the page's mark goes on the first paragraph that starts on it
                out.append({"lines": p, "page": page, "pages": [(0, page)] if k == 0 else []})
            out[-1]["closed"] = out[-1]["lines"][-1][1].rstrip("\"'”)] ").endswith(ENDS) or "\t" in out[-1]["lines"][-1][1]
    return out


def rowlike(t: str) -> bool:
    """A line of a table of letters: short groups (אל בת גש, אבג"ד אבד"ג), no sentence."""
    if re.search(r"[.,:;!?()]", t):
        return False
    cells = t.split()
    return len(cells) >= 2 and all(0 < len(letters(c)) <= 8 for c in cells)


def group_rows(ed: dict, bl: list[dict]) -> list[dict]:
    """Three or more one-line paragraphs in a row that are rows of letters, on one page,
    become one paragraph of rows (⟦שורות⟧, each row's groups spread across the line)."""
    out: list[dict] = []
    run: list[dict] = []

    def flush():
        if len(run) >= 3:
            lines = [ln for b in run for ln in b["lines"]]
            out.append({"lines": lines, "page": run[0]["page"], "pages": run[0]["pages"],
                        "closed": True, "rows": True})
        else:
            out.extend(run)
        run.clear()

    for b in bl:
        one = len(b["lines"]) == 1
        if one and rowlike(b["lines"][0][1]) and not is_heading(ed, b["lines"]) and (not run or run[0]["page"] == b["page"]):
            run.append(b)
            continue
        flush()
        if one and rowlike(b["lines"][0][1]) and not is_heading(ed, b["lines"]):
            run.append(b)
        else:
            out.append(b)
    flush()
    return out


def is_heading(ed: dict, para: list[tuple[int, str]]) -> bool:
    t = letters(" ".join(x for _, x in para))
    hs = [h["at"] if isinstance(h, dict) else h for h in ed.get("headings", [])]
    return any(t.startswith(letters(h)) for h in hs if letters(h))


def render(b: dict) -> str:
    """A paragraph's text: its lines joined, table rows as a ⟦טבלה⟧, page marks set in."""
    marks = dict(b["pages"])
    if b.get("rows"):
        mark = f'<i data-overlay="Pages" data-value="{b["page"]}"></i> ' if b["pages"] else ""
        return mark + "⟦שורות: " + " / ".join(" | ".join(t.split()) for _, t in b["lines"]) + "⟧"
    parts: list[str] = []
    rows: list[str] = []

    def flush():
        if rows:
            parts.append("⟦טבלה: " + " / ".join(rows) + "⟧")
            rows.clear()

    for i, (_, t) in enumerate(b["lines"]):
        if i in marks:
            flush()
            parts.append(f'<i data-overlay="Pages" data-value="{marks[i]}"></i>')
        if "\t" in t:
            rows.append(" | ".join(c.strip() for c in t.split("\t")))
        else:
            flush()
            parts.append(t)
    flush()
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


def strip_heading(text: str, heading: str) -> tuple[str, str]:
    """(the page mark the paragraph opens with, if any; the paragraph after the heading's
    words): the heading's letters are counted off the start of the text. Used only to see
    whether the heading stands alone."""
    mark = ""
    m = re.match(r'\s*(<i data-overlay="Pages"[^>]*></i>)\s*', text)
    if m:
        mark, text = m.group(1), text[m.end():]
    need, got, i = len(letters(heading)), 0, 0
    while i < len(text) and got < need:
        if text[i] == "<":
            i = text.index(">", i)
        elif letters(text[i]):
            got += 1
        i += 1
    while i < len(text) and text[i] in "\"'׳״":      # a quote mark inside the heading's last word
        i += 1
    return mark, text[i:].lstrip(" -–:.,")


def corrections(ed: dict) -> dict:
    path = ed.get("corrections")
    if not path or not (ROOT / path).exists():
        return {}
    return yaml.safe_load((ROOT / path).read_text(encoding="utf-8")) or {}


def corrected(fixes: dict, addr: str, text: str, problems: list[str]) -> str | None:
    for old, new in fixes.get(addr, []):
        if old == "ALL":
            return new or None
        n = text.count(old)
        if n != 1:
            problems.append(f"{addr}: {old!r} found {n} times")
            continue
        text = text.replace(old, new)
    return text


def build(wid: str, entry: dict, problems: list[str]) -> tuple[dict, dict[str, dict]]:
    ed = entry["edition"]
    raw = ROOT / entry["raw"]
    bl = group_rows(ed, blocks(ed, raw_pages(raw)))
    fixes = corrections(ed)
    # a heading is the words that open its section, or {at: those words, title: its name}
    heads = [h if isinstance(h, dict) else {"at": h, "title": h} for h in ed.get("headings", [])]
    sections: dict[str, list[str]] = {}
    nodes: list[dict] = []
    where: dict[str, dict] = {}
    sec, h, carry = 0, 0, ""
    for b in bl:
        first = b["lines"][0][0]
        text = corrected(fixes, f"L{first}", render(b), problems)
        if text is None:
            continue
        if carry:
            text = text if text.startswith(carry) else carry + " " + text
            carry = ""
        if h < len(heads) and letters(heads[h]["at"]) and letters(text).startswith(letters(heads[h]["at"])):
            sec, h = sec + 1, h + 1
            nodes.append({"enTitle": str(sec), "heTitle": heads[h - 1]["title"]})
            mark, rest = strip_heading(text, heads[h - 1]["at"])
            if not letters(rest):          # the heading stood alone: its page mark goes on
                carry = mark
                continue
            # a heading run into its paragraph stays in it: no word of the text is lost
        key = str(sec)
        paras = sections.setdefault(key, [])
        paras.append(text)
        where[f"{key}.{len(paras)}"] = {"page": b["page"], "lines": [first, b["lines"][-1][0]]}
    missing = heads[h:]
    if missing:
        problems.append(f"{wid}: headings not found: {[m['at'] for m in missing]}")
    data = {
        "title": wid,
        "heTitle": entry["title"],
        "language": "he",
        "versionTitle": entry.get("version", ""),
        "versionSource": entry.get("from", ""),
        "generated_by": "scripts/edition-import.py (do not edit; rerun the script)",
        "generated_from": f"{entry['raw']} pages {ed['pages']}",
        "schema": {"nodes": nodes},
        "text": {k: v for k, v in sections.items() if v},
    }
    return data, where


def dump(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=1) + "\n"


def main(argv: list[str]) -> int:
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cat = works()
    if argv and argv[0] == "--where":
        wid, addr = argv[1], argv[2]
        _, where = build(wid, cat[wid], [])
        w = where.get(addr)
        if not w:
            print(f"{wid}: no paragraph {addr}")
            return 1
        print(f"{wid} {addr}: printed page {w['page']}; raw {cat[wid]['raw']} lines {w['lines'][0]}-{w['lines'][1]}")
        return 0
    if argv and argv[0] == "--headings":
        ed = cat[argv[1]]["edition"]
        for b in blocks(ed, raw_pages(ROOT / cat[argv[1]]["raw"])):
            t = " ".join(x for _, x in b["lines"])
            if len(t.split()) <= 8 and "\t" not in t:
                print(f"L{b['lines'][0][0]}  [{b['page']}]  {t}")
        return 0
    check = "--check" in argv
    ids = [a for a in argv if not a.startswith("--")] or list(cat)
    bad = 0
    for wid in ids:
        entry = cat[wid]
        problems: list[str] = []
        data, _ = build(wid, entry, problems)
        out = dump(data)
        path = ROOT / entry["file"]
        for p in problems:
            print(f"  {p}")
        bad += len(problems)
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != out:
                print(f"stale or missing: {entry['file']}")
                bad += 1
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(out, encoding="utf-8")
        n = sum(len(v) for v in data["text"].values())
        print(f"{wid}: {len(data['schema']['nodes'])} sections, {n} paragraphs → {entry['file']}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
