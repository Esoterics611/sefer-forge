#!/usr/bin/env python3
"""The Tanakh in the library, and the place of a verse found in it: no verse's place is given from memory.

    python scripts/tanakh.py "נעשה אדם בצלמנו"          # every place whose words hold these, exact first, then spelled fuller or shorter
    python scripts/tanakh.py --at "Genesis 1:26" ["Hosea 6:2"]   # the verse itself, in Hebrew
    python scripts/tanakh.py --fetch                    # brings the 39 books from Sefaria (public domain) once

A quotation in a medieval work is often spelled otherwise than the verse (אלהים for the Name, a ו or י more): the second
search leaves ו and י out inside words and reads יי, ה', יהוה as one. "…" may stand between two pieces.
Text: sources/tanakh/tanakh.he.json, never edited by hand.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "sources" / "tanakh" / "tanakh.he.json"
VERSION = "Tanach with Text Only"
BOOKS = {"Genesis": "בראשית", "Exodus": "שמות", "Leviticus": "ויקרא", "Numbers": "במדבר", "Deuteronomy": "דברים", "Joshua": "יהושע",
         "Judges": "שופטים", "I Samuel": "שמואל א", "II Samuel": "שמואל ב", "I Kings": "מלכים א", "II Kings": "מלכים ב",
         "Isaiah": "ישעיה", "Jeremiah": "ירמיה", "Ezekiel": "יחזקאל", "Hosea": "הושע", "Joel": "יואל", "Amos": "עמוס",
         "Obadiah": "עובדיה", "Jonah": "יונה", "Micah": "מיכה", "Nahum": "נחום", "Habakkuk": "חבקוק", "Zephaniah": "צפניה",
         "Haggai": "חגי", "Zechariah": "זכריה", "Malachi": "מלאכי", "Psalms": "תהלים", "Proverbs": "משלי", "Job": "איוב",
         "Song of Songs": "שיר השירים", "Ruth": "רות", "Lamentations": "איכה", "Ecclesiastes": "קהלת", "Esther": "אסתר",
         "Daniel": "דניאל", "Ezra": "עזרא", "Nehemiah": "נחמיה", "I Chronicles": "דברי הימים א", "II Chronicles": "דברי הימים ב"}


def fetch() -> None:
    text = {}
    for b in BOOKS:
        url = "https://www.sefaria.org/api/v3/texts/" + urllib.parse.quote(b) + "?" + urllib.parse.urlencode({"version": f"hebrew|{VERSION}"})
        with urllib.request.urlopen(url, timeout=90) as r:
            v = json.load(r)["versions"][0]
        assert v["versionTitle"] == VERSION and isinstance(v["text"][0], list), b
        text[b] = v["text"]
        print(b, len(v["text"]), "chapters", sum(map(len, v["text"])), "verses", flush=True)
        time.sleep(0.4)
    FILE.parent.mkdir(parents=True, exist_ok=True)
    FILE.write_text(json.dumps({"title": "Tanakh", "heTitle": "תנ\"ך", "versionTitle": VERSION, "license": "Public Domain",
                                "source": "https://www.sefaria.org/api/v3/texts/<book>", "generated_by": "scripts/tanakh.py --fetch",
                                "text": text}, ensure_ascii=False, indent=0), encoding="utf-8")


def plain(s: str) -> str:
    s = re.sub(r"<[^>]+>|\{[^}]*\}|\([^)]*\)|\[[^\]]*\]", " ", s)
    s = re.sub("[\u0591-\u05c7\"'׳״]", "", s.replace("־", " "))
    return re.sub(r"\s+", " ", re.sub("[^א-ת ]", " ", s)).strip()


def short(s: str) -> str:
    out = []
    for w in plain(s.replace("ה'", "יהוה")).split():
        w = "יהוה" if w in ("יי", "ייי", "יהוה") else w
        pre = re.match("^([ובכלמש]?)(יי|יהוה)$", w)
        out.append(pre[1] + "יהוה" if pre else (w[0] + re.sub("[וי]", "", w[1:]) if len(w) > 1 else w))
    return " ".join(out)


def verses():
    for b, chs in json.loads(FILE.read_text(encoding="utf-8"))["text"].items():
        for i, ch in enumerate(chs, 1):
            for j, v in enumerate(ch, 1):
                yield b, i, j, v


def find(q: str) -> list[tuple[str, str, str]]:
    allv = list(verses())
    pieces = [x for x in re.split(r"…|\.\.\.", q) if plain(x)]
    out = []
    for name, f in (("exact", plain), ("spelled otherwise", short)):
        want = [f" {f(p)} " for p in pieces]
        for k, (b, i, j, v) in enumerate(allv):
            t = f" {f(v)} "
            two = t.rstrip() + f" {f(allv[k + 1][3])} " if k + 1 < len(allv) and allv[k + 1][0] == b else t
            if all(w in t for w in want):
                out.append((f"{b} {i}:{j}", f"{BOOKS[b]} {i}, {j}", v))
            elif all(w in two for w in want) and not all(w in f" {f(allv[k + 1][3])} " for w in want):
                out.append((f"{b} {i}:{j}-{allv[k + 1][2]}", BOOKS[b], v + " | " + allv[k + 1][3]))
        if out:
            return [(a, h, f"[{name}] {v}") for a, h, v in out]
    return out


_TEXT: dict = {}


def at(book: str, c: int, v: int) -> str | None:
    """The verse at a place (the book by its English or its Hebrew name), or None if there is none."""
    if not _TEXT:
        _TEXT.update(json.loads(FILE.read_text(encoding="utf-8"))["text"])
    same = lambda f: next((k for k, h in BOOKS.items() if f(plain(h)) == f(plain(book))), None)      # noqa: E731
    b = book if book in _TEXT else same(str) or same(lambda x: x[:1] + re.sub("(?<=ה)ו$", "", x[1:]).replace("י", ""))      # as written; then with a י more or less (never the first letter: הושע, יהושע)
    try:
        return _TEXT[b][c - 1][v - 1] if b and c > 0 and v > 0 else None
    except IndexError:
        return None


def shares(verse: str, words: str) -> bool:
    """Whether two words in a row of the verse stand in these words (spelled fuller or shorter), or all of a shorter quotation."""
    v, w = short(verse).split(), f" {short(words)} "
    return (any(f" {a} {b} " in w for a, b in zip(v, v[1:]))
            or any(re.search(rf" {a} \S+ {b} ", w) for a, b in zip(v, v[2:])))          # one word between them said otherwise than the verse


def number(s: str) -> int:
    return sum(dict(zip("אבגדהוזחטיכלמנסעפצקרשת", [*range(1, 11), *range(20, 100, 10), 100, 200, 300, 400])).get(c, 0) for c in s)


HE_REF = re.compile(r"([א-ת]+(?: [א-ת]+)?(?: [אב]['׳]?)?) ([א-ת]{1,3}(?:[\"״'׳][א-ת]?)?), ([א-ת]{1,3}(?:[\"״'׳][א-ת]?)?)(?:-([א-ת]{1,3}(?:[\"״'׳][א-ת]?)?))?")
EN_REF = re.compile(r"((?:(?:I{1,2}|[12]) )?(?:Song of Songs|[A-Z][a-z]+)) (\d+):(\d+)(?:[-–](\d+))?")


def wrong_places(line: str, hebrew: str | None = None) -> list[str]:
    """References in a line that are no verse, or whose verse has no two words in a row in the Hebrew they stand on
    (`hebrew`; without it, the quotation before the reference in a Hebrew line)."""
    out = []
    for m in EN_REF.finditer(line):
        book = re.sub("^1 ", "I ", re.sub("^2 ", "II ", {"Psalm": "Psalms"}.get(m[1], m[1])))
        if book not in BOOKS:
            if m[1] not in ("Guide", "Yetzirah") and re.match(r"(?:\\d |I+ )?[A-Z]", m[1]):
                out.append(f"no such book in the Tanakh: {m[0]}")
            continue
        vs = [at(book, int(m[2]), n) for n in range(int(m[3]), int(m[4] or m[3]) + 1)]
        if None in vs:
            out.append(f"no such verse: {m[0]}")
        elif hebrew is not None and not shares(" ".join(vs), hebrew):
            out.append(f"{m[0]} is “{vs[0][:60]}”: its words are not in the Hebrew here")
    for m in re.finditer(r"[\"״”]\s*\(([^()]+)\)", line):
        for r in HE_REF.finditer(m[1]):
            if m[1].startswith(('רש"י', "רש״י")):       # Rashi's words on a verse, not the verse's
                continue
            vs = [at(r[1], number(r[2]), n) for n in range(number(r[3]), number(r[4] or r[3]) + 1)]
            v = None if None in vs else " ".join(vs)
            quote = re.split(r"[\"״“]", line[:m.start()])[-1]
            if v is None:
                out.append(f"no such verse: {r[0]}")
            elif len(plain(quote).split()) > 1 and not shares(v, quote) and plain(quote).replace(" ", "") not in plain(v).replace(" ", "") and ";" not in m[1]:
                out.append(f"{r[0]} is “{v[:60]}”, not “{quote[:50]}”")
    return out


def main(a: list[str]) -> int:
    if a[:1] == ["--fetch"]:
        fetch()
        return 0
    if a[:1] == ["--at"]:
        d = json.loads(FILE.read_text(encoding="utf-8"))["text"]
        for r in a[1:]:
            b, c, v, w = re.fullmatch(r"(.+) (\d+):(\d+)(?:-(\d+))?", r).groups()
            for n in range(int(v), int(w or v) + 1):
                print(f"{b} {c}:{n}  {d[b][int(c) - 1][n - 1]}")
        return 0
    bad = 0
    for q in a:
        hits = find(q)
        bad += not hits
        print(f"{q}:" + ("" if hits else " NOT FOUND (try fewer words)"))
        for ref, he, v in hits[:12]:
            print(f"  {ref}  ({he})  {v}")
        if len(hits) > 12:
            print(f"  … and {len(hits) - 12} more")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
