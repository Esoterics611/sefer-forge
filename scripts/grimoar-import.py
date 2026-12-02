#!/usr/bin/env python3
"""Turn a work saved from hebrew.grimoar.cz (one HTML page, printed pages marked
"דף X עמוד Y") into a JSON the source scripts read, shaped like a Sefaria export.

Usage:
    python scripts/grimoar-import.py nahar-shalom chasdei-david     # works named in sources/sources.yaml
    python scripts/grimoar-import.py --check                        # every grimoar work: JSON up to date?

The HTML is kept exactly as downloaded (`raw:` in sources.yaml, never edited);
the JSON (`file:`) is generated from it by this script, so it is never edited
either. Sefaria's own exports of Etz Chaim, Pri Etz Chaim and Shaar HaKavanot
came from the same site.

Addresses are page.paragraph: "48a.3" is the third paragraph on דף מ"ח ע"א of
the edition the site transcribed. The site breaks paragraphs at the page, so a
sentence can run from the last paragraph of one page into the first of the
next: quote it with both addresses ("48a.9,48b.1").
"""
from __future__ import annotations

import html
import json
import re
import sys

import sourcelib as S

PAGE = re.compile(r"<b>\s*(?:[^<]*?-\s*)?דף\s+([א-ת]+)\s+עמוד\s+([אב])\s*</b>")


def heb_label(n: int, side: str) -> str:
    ones = ["", "א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט"]
    tens = ["", "י", "כ", "ל", "מ", "נ", "ס", "ע", "פ", "צ"]
    hund = ["", "ק", "ר", "ש", "ת"]
    h, t, o = n // 100, (n % 100) // 10, n % 10
    s = hund[h] + ("טו" if (t, o) == (1, 5) else "טז" if (t, o) == (1, 6) else tens[t] + ones[o])
    s = s + "'" if len(s) == 1 else s[:-1] + '"' + s[-1]
    return f'דף {s} ע"{side}'


def paragraphs_of(chunk: str) -> list[str]:
    out = []
    for p in re.split(r"(?i)<p[^>]*>|<br\s*/?>", chunk):
        t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", p)).replace("\xa0", " ")).strip()
        if t:
            out.append(t)
    return out


HEADING_TAGS = re.compile(r"(?is)<(b|h\d|u|big)\b[^>]*>.*?</\1>")
AUTHOR_LINE = "רבי אברהם אבולעפיא"


def flat(chunk: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", chunk)).replace("\xa0", " ")).strip()


def build_headings(work: str, entry: dict, raw: str) -> dict:
    """A work the site does not mark by printed page (Abulafia's books): split at its
    headings, a block of the page that is all bold. Address = section.paragraph,
    section N being the Nth heading ("4.12" = the twelfth paragraph after the fourth
    heading). Headings with nothing between them are one heading; the author's
    line and the book's own title are dropped from it."""
    sections: list[tuple[str, list[str]]] = []
    pending: list[str] = []
    for chunk in re.split(r"(?i)<p[^>]*>|<br\s*/?>", raw):
        text = flat(chunk)
        if not text:
            continue
        if not flat(HEADING_TAGS.sub(" ", chunk)):            # nothing outside bold: a heading
            pending.append(text)
            continue
        if pending or not sections:
            head = " — ".join(pending)
            head = head.replace(AUTHOR_LINE, "").strip(" —")
            for t in (entry["title"], "ספר " + entry["title"]):
                if head.startswith(t):
                    head = head[len(t):].strip(" —")
            sections.append((head.rstrip(":") or entry["title"], []))
            pending = []
        sections[-1][1].append(text)
    return {
        "title": entry.get("en_title", work),
        "heTitle": entry["title"],
        "language": "he",
        "versionTitle": entry.get("version", ""),
        "versionSource": entry.get("from", ""),
        "generated_by": "scripts/grimoar-import.py (do not edit; rerun the script)",
        "generated_from": entry["raw"],
        "schema": {"nodes": [{"enTitle": str(i), "heTitle": h} for i, (h, _) in enumerate(sections, 1)]},
        "text": {str(i): paras for i, (_, paras) in enumerate(sections, 1)},
    }


def build(work: str) -> dict:
    entry = S.catalog()[work]
    raw = (S.ROOT / entry["raw"]).read_bytes().decode(entry.get("encoding", "windows-1255"))
    raw = re.split(r"(?i)</body>", raw)[0]
    if entry.get("layout") == "headings":
        return build_headings(work, entry, raw)
    marks = list(PAGE.finditer(raw))
    if not marks:
        raise SystemExit(f"{work}: no page marks found in {entry['raw']}")
    text: dict[str, list[str]] = {}
    nodes = []
    for i, m in enumerate(marks):
        n = S.numeral(m.group(1))
        side = m.group(2)
        key = f"{n}{'a' if side == 'א' else 'b'}"
        if key in text:
            raise SystemExit(f"{work}: page {key} appears twice")
        end = marks[i + 1].start() if i + 1 < len(marks) else len(raw)
        text[key] = paragraphs_of(raw[m.end():end])
        nodes.append({"enTitle": key, "heTitle": heb_label(n, side)})
    return {
        "title": entry.get("en_title", work),
        "heTitle": entry["title"],
        "language": "he",
        "versionTitle": entry.get("version", ""),
        "versionSource": entry.get("from", ""),
        "generated_by": "scripts/grimoar-import.py (do not edit; rerun the script)",
        "generated_from": entry["raw"],
        "schema": {"nodes": nodes},
        "text": text,
    }


def main(argv: list[str]) -> int:
    check = "--check" in argv
    works = [a for a in argv if not a.startswith("--")] or [
        w for w, e in S.catalog().items() if e.get("raw", "").endswith(".htm")]
    bad = 0
    for work in works:
        data = build(work)
        path = S.ROOT / S.catalog()[work]["file"]
        out = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != out:
                print(f"stale or missing: {path.relative_to(S.ROOT)}")
                bad += 1
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(out, encoding="utf-8")
        paras = sum(len(v) for v in data["text"].values())
        unit = "sections" if S.catalog()[work].get("layout") == "headings" else "pages"
        print(f"{work}: {len(data['text'])} {unit}, {paras} paragraphs → {path.relative_to(S.ROOT)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
