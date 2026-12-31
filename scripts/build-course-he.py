#!/usr/bin/env python3
"""Print the Hebrew book of the course (discourse 009): one A4 PDF, right to left.

Ronnie, 2026-12-08: "a single PDF in Hebrew, spaced and formatted, that explains to me in detail, with
illustrations in Hebrew, and teaches the entire content and message of חיי העולם הבא, ספר הצירוף and סולם
העליה" (docs/name-course.md §1). The book is `course/he/book.yaml` (title, parts, the chapter files in
order); each chapter is markdown in Hebrew with these marks:

    > the source's words … {{sulam 5.2}}      a quotation from the library, set in a frame; the build
    “the source's words” {{tz 3.3}}           finds the words at that address (letters only, … between
                                              pieces) and fails if they are not there
    {{chayei 1.108}}                          a pointer to a place, rendered as a citation, not checked
    @chayei 1.19                              the work's own text, set whole (a paragraph or a range,
    @chayei 1.6-1.17 שיר                      1.37-1.90); "עד: <words>" sets a paragraph only up to those
    @chayei 1.37-1.90 טורים                   words, the next @ of it goes on from there; "שיר" sets lines
    @chayei 1.160 עד: <words>                 of a poem, its first letters bold; "טורים" sets two columns.
                                              Every paragraph of a work so set must be printed whole, once,
                                              in order (the build counts it): the text is given in full.
    ⟨4 × 6 = 24⟩                              a reckoning, set left to right
    ::: {.key} / {.practice} / {.answers} / {.compute} / {.grid}   boxes
    ![caption](../figures/x.svg)              a figure drawn by scripts/name-figures.py
    @overview ../he/s02-batim.md              another chapter set here (the edition, course/edition/): its
    @body ../he/c03-arbaah-shemot.md          title dropped, its practice and answers held back; @overview
    @practice ../he/s02-batim.md              lowers its headings one step (it opens under a ## of its own),
    @explained ../he/c05-maarachot.md         @body keeps them; @practice sets only its practice and answers;
                                              @explained (a chapter that is already the text explained, part 3)
                                              sets it from its first ## on, a step lower, without its key
                                              points box: the edition's own opening and summary stand there.
    A chart in a work's text (⟦טבלה: …⟧, ⟦שורות: …⟧) is set as a table inside the text.

Works: nefesh (חיי הנפש), sitrei (סתרי תורה), moreh (מורה נבוכים: {{moreh 1.2.5}} = part, chapter,
paragraph; part 0 = the Rambam's own introduction),
sulam (סולם העליה), tz (ספר הצירוף), chayei (חיי העולם הבא, the typed copy, by paragraph), maf
(מפתח השמות), sy (ספר יצירה), pardes (פרדס רמונים), or (אור השכל), otzar (אוצר עדן גנוז), st (שערי צדק).
A citation prints the book's chapter and Gross's page where the library has them.

    python scripts/build-course-he.py [--check]     → output/course/009-chochmat-hatzeruf.pdf
    python scripts/build-course-he.py --part K       → output/course/009-chochmat-hatzeruf-partK.pdf (one part, a draft)
    python scripts/build-course-he.py --book <folder> --chapter N   → output/course/<name>-NN.pdf (one chapter)
    python scripts/build-course-he.py --book discourses/009-chochmat-hatzeruf/course/edition [--part K]
                                                     → the edition: the three works in full, section by section,
                                                       each with its opening, overview, text explained and
                                                       summary (book.yaml `name:` names the PDF)
Layout: templates/course-he.css; proof: python scripts/proof-pdf.py <pdf> --profile course-he.
Each build reports the half-empty pages inside a chapter (a table, figure or box carried over and leaving a
gap; proof-pdf's half_empty, an error in the proof). A table of more than ten rows may break across pages.
"""
from __future__ import annotations

import html
import importlib.util
import re
import subprocess
import shutil
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import coursebook  # noqa: E402
import sourcelib as S  # noqa: E402

BOOK = ROOT / "discourses" / "009-chochmat-hatzeruf" / "course" / "he"
OUT = ROOT / "output" / "course"
NAME = "009-chochmat-hatzeruf"
_spec = importlib.util.spec_from_file_location("bcp", ROOT / "scripts" / "build-course-pdf.py")
BCP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(BCP)

WORKS = {"sulam": "sulam-haaliyah", "tz": "sefer-hatzeruf-pdf", "chayei": "chayei-haolam-haba",
         "maf": "mafteach-hashemot-pdf", "sy": "sefer-yetzirah", "pardes": "pardes-rimonim",
         "or": "or-hasechel", "otzar": "otzar-eden-haganuz-pdf", "st": "shaarei-tzedek",
         "chg": "chayei-haolam-haba-gross", "nefesh": "chayei-hanefesh-pdf", "sitrei": "sitrei-torah-pdf",
         "moreh": "moreh-nevuchim", "efodi": "efodi-moreh", "shemtov": "shem-tov-moreh", "crescas": "crescas-moreh",
         "prakim": "shmona-perakim", "higayon": "milot-hahigayon", "rashi_shabbat": "rashi", "rashi_shemot": "rashi", "maf_sefirot": "mafteach-hasefirot"}
BAVLI = {"berakhot": "ברכות", "shabbat": "שבת", "chagigah": "חגיגה", "sanhedrin": "סנהדרין", "chullin": "חולין",
         "pesachim": "פסחים", "rosh": "ראש השנה", "yevamot": "יבמות", "kiddushin": "קידושין", "yoma": "יומא", "sukkah": "סוכה",
         "menachot": "מנחות", "megillah": "מגילה", "taanit": "תענית", "nedarim": "נדרים", "bava_batra": "בבא בתרא", "makkot": "מכות",
         "avodah": "עבודה זרה", "ketubot": "כתובות", "gittin": "גיטין", "sotah": "סוטה", "shevuot": "שבועות", "eruvin": "עירובין", "niddah": "נידה"}
BAVLI_NAMES = {"rosh": "Rosh_Hashanah", "bava_batra": "Bava_Batra", "avodah": "Avodah_Zarah"}      # the name in the library, where not the key's own
WORKS.update({k: "bavli" for k in BAVLI})              # {{shabbat 49.1.7}}: daf, side, segment (scripts/bavli-passages.py)
TITLES = {"sulam": "סולם העליה", "tz": "ספר הצירוף", "chayei": "חיי העולם הבא", "maf": "מפתח השמות",
          "sy": "ספר יצירה", "pardes": "פרדס רמונים", "or": "אור השכל", "otzar": "אוצר עדן גנוז",
          "st": "שערי צדק", "chg": "חיי העולם הבא, מהדורת גרוס",
          "nefesh": "חיי הנפש", "sitrei": "סתרי תורה", "moreh": "מורה נבוכים",
          "efodi": "אפודי", "shemtov": "שם טוב", "crescas": "קרשקש", "prakim": "שמונה פרקים", "higayon": "מלות ההגיון",
          "rashi_shabbat": "רש\"י", "rashi_shemot": "רש\"י", "maf_sefirot": "מפתח הספירות"}
ON_THE_GUIDE = ("moreh", "efodi", "shemtov", "crescas")    # addressed as the Guide is: part, chapter, paragraph (or comment)
REF = re.compile(r"\{\{(\w+) (L?[\d.]+)(?:-(L?[\d.]+))?\}\}")       # L15730: a line of Gross's OCR
PAGE = re.compile(r'<i data-overlay="Pages" data-value="([^"]*)"></i>')
QUOTE = re.compile(r"“([^”]+)”(\s*)(\{\{\w+ L?[\d.]+(?:-L?[\d.]+)?\}\})")


def numeral(s: str) -> int:
    """The number a Hebrew numeral writes: נ"ד = 54."""
    return sum(dict(zip("אבגדהוזחטיכלמנסעפצקרשת", [*range(1, 11), *range(20, 100, 10), 100, 200, 300, 400])).get(c, 0) for c in s)


def heb(n: int, marks: bool = True) -> str:
    """A number as Hebrew letters, with geresh or gershayim (9 → ט', 15 → ט"ו, 21 → כ"א)."""
    ones, tens, hund = "אבגדהוזחט", "יכלמנסעפצ", "קרשת"
    s = ""
    while n >= 400:
        s, n = s + "ת", n - 400
    if n >= 100:
        s, n = s + hund[n // 100 - 1], n % 100
    if n in (15, 16):
        s, n = s + "ט" + ("ו" if n == 15 else "ז"), 0
    if n >= 10:
        s, n = s + tens[n // 10 - 1], n % 10
    if n:
        s += ones[n - 1]
    if not marks:
        return s
    return s + "'" if len(s) == 1 else s[:-1] + '"' + s[-1]


def addresses(work: str, a: str, b: str | None) -> list[str]:
    """The paragraph addresses from a to b (same chapter), or a alone."""
    if work == WORKS["rashi_shabbat"]:                 # {{rashi_shabbat 55.2.1}}, {{rashi_shemot 18.1.1}}: the book is found by the address
        return [next((k for k in S.paragraphs(work) if k.split(".", 1)[1] == a), a)]
    if work in [WORKS[k] for k in ON_THE_GUIDE]:       # {{moreh 1.2.5}} = part I, chapter 2, paragraph 5
        # {{moreh 0.10}} = the Rambam's opening; {{moreh 2.0.22}} = the premises that open part II
        part = lambda x: "Prefatory Remarks" + x[1:] if x.startswith("0.") else "Part " + re.sub(r"^(\d)\.0\.", r"\1.Introduction.", x)      # noqa: E731
        a, b = part(a), b and (part(b) if "." in b else b)
    if not b:
        return [a]
    keys = list(S.paragraphs(work))
    if "." not in b:                                   # 1.34-35
        b = a.rsplit(".", 1)[0] + "." + b
    return keys[keys.index(a):keys.index(b) + 1]


def page_of(work: str, addr: str, phrase: str = "") -> str | None:
    """Gross's page on which a paragraph (or the first words of a phrase in it) stands."""
    paras = S.paragraphs(work)
    keys = list(paras)
    last = None
    for k in keys[:keys.index(addr)]:
        for m in PAGE.finditer(paras[k]):
            last = m.group(1)
    raw = paras[addr]
    segs = PAGE.split(raw)                              # text, page, text, page, text ...
    if phrase:
        first = re.split(r"…|\.\.\.", phrase)[0]
        texts, pages, cur = [], [], last
        for i, s in enumerate(segs):
            if i % 2:
                cur = s
            else:
                texts.append(S.clean(s))
                pages.append(cur)
        for t, p in zip(texts, pages):
            if S.locate(t, first.split()[0] if first.split() else first) is not None and S.locate(t, first) is not None:
                return p
    m = PAGE.search(raw)
    return m.group(1) if m and raw.strip().startswith("<i data-overlay") else last


HERE: list[int | None] = [None]                       # the chapter being set (by its file's number), in a volume of חיי הנפש alone


def own_place(a: str) -> str:
    """A place in חיי הנפש inside a volume of it alone: חלק ב, סוד ה, פסקה 2 (sections 1; 2-16; 17-29; 30-40)."""
    s, _, p = a.partition(".")
    s = int(s)
    if s == HERE[0] and p:                             # inside its own chapter the paragraph is enough
        return f"פסקה {p}"
    part, first = ("א", 2) if s < 17 else ("ב", 17) if s < 30 else ("ג", 30)
    where = "הקדמת המחבר" if s == 1 else f"פתיחת חלק {part}" if s == first else f"חלק {part}, סוד {heb(s - first, False)}"
    return where + (f", פסקה {p}" if p else "")


def cite(key: str, a: str, b: str | None, phrase: str = "") -> str:
    if key == "nefesh" and MAIN[0] == "nefesh" and not WOVEN[0]:
        return own_place(a)
    if key in BAVLI:
        daf, side = a.split(".")[:2]
        return f"{BAVLI[key]} {heb(int(daf), False)} ע\"{'אב'[int(side) - 1]}"
    work, title = WORKS[key], TITLES[key]
    span = a + ("-" + b if b else "")
    if key == "sulam":
        ch = int(a.split(".")[0])
        where = "הקדמה" if ch == 1 else f"פרק {heb(ch - 1)}"
        p = page_of(work, a, phrase)
        return f"{title}, {where}" + (f", עמ' {p}" if p else "")
    if key == "rashi_shabbat":
        daf, side = a.split(".")[:2]
        return f"{title}, שבת {heb(int(daf), False)} ע\"{'אב'[int(side) - 1]}"
    if key == "rashi_shemot":
        c, v = a.split(".")[:2]
        return f"{title}, שמות {heb(int(c), False)}, {heb(int(v), False)}"
    if key in ("prakim", "higayon"):
        return f"{title}, פרק {heb(int(a.split('.')[0]))}"
    if key in ON_THE_GUIDE:
        g, c = a.split(".")[:2]
        if c == "0" and g != "0":
            return f"{title}, חלק {heb(int(g))}, ההקדמות"
        return f"{title}, פתיחה" if g == "0" else f"{title}, חלק {heb(int(g))} פרק {heb(int(c))}"
    if key in ("tz", "maf", "otzar", "st", "nefesh", "sitrei"):
        p = page_of(work, a, phrase)
        return f"{title}, עמ' {p}" if p else f"{title} {span}"
    if key == "chg":                                   # Gross's OCR: no pages kept, the title alone
        return title
    if key == "chayei":
        n = a.split(".")[1]
        if MAIN[0] == key:                             # the volume is this work: its paragraph number is enough
            n += "-" + b.split(".")[-1] if b else ""
            return f"פסק{'אות' if b else 'ה'} {n}"
        n = a.split(".")[1] + ("-" + b.split(".")[-1] if b else "")
        return f"{title}, פסקה {n}"
    if key == "sy":
        c, m = a.split(".")[:2]
        return f"{title} {heb(int(c), False)}:{heb(int(m), False)}"
    if key == "pardes":
        g, c = a.split(".")[:2]
        return f"{title}, שער {heb(int(g))} פרק {heb(int(c))}"
    return f"{title} {span}"


def short(c: str) -> str:
    """A citation of the Guide inside a line: מורה א, ב."""
    c = c.replace("מורה נבוכים, פתיחה", "מורה, פתיחה")
    c = re.sub(r"^(אפודי|שם טוב|קרשקש), .*$", r"\1", c)      # inside a line the commentator's name is enough: his place is his chapter's
    c = re.sub(r"^(מלות ההגיון|שמונה פרקים), פרק (.+)$", lambda m: f"הרמב״ם, {m[1]}, " + re.sub(r"['\"]", "", m[2]), c)      # whose book it is (Ronnie stopped at it)
    c = re.sub(r"^מורה נבוכים, חלק (\S+?)', ההקדמות$", r"מורה \1, ההקדמות", c)
    return re.sub(r"^מורה נבוכים, חלק (\S+?)' פרק (.+)$", lambda m: f"מורה {m[1]}, " + re.sub(r"['\"]", "", m[2]), c)


PROBLEMS: list[str] = []
MAIN: list[str | None] = [None]                        # book.yaml `main:`, the one work the volume prints
#                                                        (`also:` more of them; `prints: {nefesh: 1-16}` the sections it prints)
COMPLETED: dict[tuple[str, str], str] = {}             # (work, address) → its text with `completions:` set in
_ORIGINAL = S.text


UNPOINTED: list[bool] = [False]                         # book.yaml `points: drop`: the edition's vowel points left out


def _text(work: str, addr: str) -> str:
    t = COMPLETED[(work, addr)] if (work, addr) in COMPLETED else _ORIGINAL(work, addr)
    if not UNPOINTED[0] or work == WORKS["moreh"]:
        return t
    t = re.sub("[\ufb1d-\ufb4f]", lambda m: unicodedata.normalize("NFKD", m[0]), t)      # a letter and its point in one sign
    return re.sub("[\u0591-\u05bd\u05bf-\u05c7]", "", t)


S.text = _text                                         # this process only: the library's files are not touched


def load_completions(path: Path | None) -> None:
    """The words of a fuller edition set into the text in square brackets, from a completions file: each entry
    `at` (paragraph), `after` (the text's words it follows; empty: at the head), `instead` (a slip or a shortened
    wording it replaces; optional), `add`. An entry whose words are not found stops the build."""
    COMPLETED.clear()
    if not path:
        return
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    work = data["work"]
    by: dict[str, list[tuple[int, int, str]]] = {}
    for e in data["completions"]:
        t = _ORIGINAL(work, e["at"])
        pos = 0
        if e.get("after"):
            hit = S.locate(t, e["after"])
            if hit is None:
                PROBLEMS.append(f"completions {e['at']}: “{e['after']}” not found")
                continue
            pos = hit[1]
        end = pos
        if e.get("instead"):
            hit = S.locate(t, e["instead"], pos)
            if hit is None or re.search("[א-ת]", t[pos:hit[0]]):
                PROBLEMS.append(f"completions {e['at']}: “{e['instead']}” does not follow “{e.get('after', '')}”")
                continue
            pos, end = hit
            if e["instead"].startswith("("):             # the brackets round what is replaced go with it
                pos = t.rindex("(", 0, pos + 1)
            if re.search(r"\)[,.]?$", e["instead"]):
                end = t.index(")", end - 1) + 1
        by.setdefault(e["at"], []).append((pos, end, e["add"]))
    for at, edits in by.items():
        t = _ORIGINAL(work, at)
        edits.sort(key=lambda x: (x[0], x[1]))
        for x, y in zip(edits, edits[1:]):
            if y[0] < x[1]:
                PROBLEMS.append(f"completions {at}: “{x[2][:30]}” and “{y[2][:30]}” overlap")
        out, last = [], 0
        for pos, end, add in edits:
            if t[end:end + 1] in (".", ",", ":"):       # the text's own stop follows
                add = add.rstrip(".")
            out += [t[last:pos].rstrip() if end == pos else t[last:pos], "" if pos != end or not pos else " ",
                    f"[{add}]", "" if pos != end or t[end:end + 1] in " .,:;" else " "]
            last = end
        done = re.sub(r"  +", " ", "".join(out) + t[last:])
        COMPLETED[(work, at)] = re.sub(r"\((\[[^\]]*\])\)", r"\1", done)   # a gloss in brackets replaced whole


def load_pointing(path: Path | None, work: str) -> None:
    """The text's stops and quotation marks from a pointing file (`[address] text` a line), after the completions:
    only marks and spaces may differ from the text; a paragraph with another letter or bracket stops the build."""
    if not path:
        return
    letters = lambda s: re.sub(r"[^א-ת\[\]()]", "", s)   # noqa: E731
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"\[([\d.]+)\] (.+)$", line)
        if not m:
            continue
        if letters(m[2]) != letters(S.text(work, m[1])):
            PROBLEMS.append(f"pointing {m[1]}: its letters are not the text's")
        else:
            COMPLETED[(work, m[1])] = m[2]


def load_nusach(path: Path | None, work: str) -> None:
    """The text a volume prints, when it is another edition's than the library's copy (`[address] text` a line, under the
    library's paragraph numbers; `-` for a paragraph that has no text of its own in it). Every paragraph has its line."""
    if not path:
        return
    lines = dict(re.findall(r"^\[([\d.]+)\] (.+)$", path.read_text(encoding="utf-8"), re.M))
    for k in S.paragraphs(work):
        if k not in lines:
            PROBLEMS.append(f"nusach: no line for {k}")
            continue
        COMPLETED[(work, k)] = "" if lines[k] == "-" else lines[k]


def load_rows(book: dict) -> None:
    """Lists and songs an import ran together (`rows:` in book.yaml), a line to a row (" / ") and a song's half-lines at " | ";
    set with the marks שיר or טורים. Their letters are the text's, or the build stops."""
    bare = lambda x: re.sub("[^א-ת]", "", re.sub(r"⟦\w+:", "", x))      # noqa: E731
    for k, v in (book.get("rows") or {}).items():
        key, a = k.split()
        if bare(v) != bare(_ORIGINAL(WORKS[key], a)):
            PROBLEMS.append(f"rows: the letters of {k} are not the text's")
        COMPLETED[(WORKS[key], a)] = v


TEXTLINE = re.compile(r"^@(\w+) ([\d.]+)(?:-([\d.]+))?(?: (שיר|טורים))?(?: עד: (.+?))?\s*$")
PRINTED: dict[tuple[str, str], int] = {}               # (work key, address) → how far its text is printed
BEGUN: list[tuple[str, str]] = []                       # the order paragraphs were begun in
PROSE: set[tuple[str, str]] = set()                    # book.yaml `prose:`, e.g. "tz 2.17"
LINES: dict[tuple[str, str], int] = {}                 # book.yaml `lines:`, e.g. "tz 7.21-7.71": its run
FIGURE_LETTER = re.compile(r"[א-ת]")                    # a cell of one bare letter: the figure beside the lines
CHARTS: dict[tuple[str, str], dict] = {}               # book.yaml `charts:`, a chart the import set short
APART: dict[tuple[str, str], list[str]] = {}           # book.yaml `apart:`, words the decode ran together
TOGETHER: dict[tuple[str, str], list[str]] = {}        # book.yaml `together:`, words the decode of pointed type broke apart
TWICE: set[tuple[str, str]] = set()                     # paragraphs the edition prints a second time, letter for letter (`twice:`)
WITHIN: set[tuple[str, str]] = set()                    # paragraphs set whole in the list of the one before (`all:`, `with:`)
ABSORBED: set[tuple[str, str]] = set()                 # paragraphs whose chart is set as rows of the one before


def mend_chart(piece: str, how: dict) -> str:
    """A chart as the page sets it: cells run together split at their spaces (`split`), the rows the
    import left as words after the chart returned to it (`more`: how many), set as lines (`rows`)."""
    m = BCP.RP.CHART.search(piece)
    if not m:
        return piece
    if how.get("all"):                                 # the whole paragraph (and the `with` after it) is a list the import tore:
        text = " ".join([re.sub(r"⟦\w+:|⟧", " ", piece)] + [re.sub(r"⟦\w+:|⟧", " ", t) for t in how["_with"]])      # its rows, letters checked
        want, i = re.sub("[^א-ת]", "", how["all"]), 0
        for j, c in enumerate(text):
            if i == len(want):
                break
            if re.match("[א-ת]", c):
                if c != want[i]:
                    PROBLEMS.append(f"charts: the letters of the list part from the text at “{text[j:j + 30]}”")
                    return piece
                i += 1
        if how.get("sort"):                             # the edition's columns run down page by page: here number after number, across
            c = re.split(r"\s+[|/]\s+", how["all"])
            pairs = sorted(zip(c[::2], c[1::2]), key=lambda p: numeral(p[0].split()[1]))
            rows = [" | ".join(x for p in pairs[i:i + 2] for x in p) for i in range(0, len(pairs), 2)]
            return "⟦טבלה: " + " / ".join(rows) + "⟧ " + text[j:].lstrip("'\"⟧ .|/")
        return f"⟦טבלה: {how['all']}⟧ " + text[j:].lstrip("'\"⟧ .|/")
    if how.get("set"):                                 # the rows as the page has them (`_` an empty cell), letters checked
        if re.sub("[^א-ת]", "", how["set"]) != re.sub("[^א-ת]", "", m.group(2)):
            PROBLEMS.append(f"charts: the letters of “{how['set']}” are not the chart's")
        return piece[:m.start()] + "⟦טבלה: " + how["set"].replace("_", "\u200f") + "⟧" + piece[m.end():]
    cells = lambda body: [[c.strip() for c in r.split("|") if c.strip()] for r in re.split(r"\s+/\s+", body)]
    rows = cells(m.group(2))
    rest = piece[m.end():]
    if how.get("more"):                                # rows the import left as words after the chart
        width = max(len(r) if not how.get("split") else len(" ".join(r).split()) for r in rows)
        words = rest.split()
        take = min(len(words), width * how["more"])
        rows += [words[i:i + width] for i in range(0, take, width)]
        rest = " " + " ".join(words[take:])
    for nk in how.get("_next", []):                    # the next paragraphs' charts, rows of this one
        n = BCP.RP.CHART.search(S.text(WORKS[nk[0]], nk[1]))
        rows += cells(n.group(2))
        ABSORBED.add(nk)
    if how.get("split"):
        rows = [[w for c in r for w in c.split()] for r in rows]
    kind = "שורות" if how.get("rows") else m.group(1)
    body = " / ".join(" | ".join(r) for r in rows)
    return piece[:m.start()] + f"⟦{kind}: {body}⟧" + rest


def square_html(body: str) -> str:
    """A table in two parts, the cells after ‖ set apart (סולם העליה 5.9: the reversed gates, which the book
    prints upside down in the left triangle, here transcribed as read with the book turned)."""
    trs = []
    for row in re.split(r"\s+/\s+", body.strip()):
        right, _, left = row.partition("‖")
        cells = [f"<td>{html.escape(c.strip())}</td>" for c in right.split("|") if c.strip()]
        cells += [f'<td class="rev">{html.escape(c.strip())}</td>' for c in left.split("|") if c.strip()]
        if cells and left.strip():
            cells[len([c for c in right.split("|") if c.strip()])] = cells[len([c for c in right.split("|") if c.strip()])].replace(
                'class="rev"', 'class="rev diag"', 1)
        trs.append("<tr>" + "".join(cells) + "</tr>")
    return f'<table class="chart wide square">{"".join(trs)}</table>'


WIDE_LETTERS = 44                                      # a chart row of more letters than this is set smaller


def nusach_html(piece: str, num: str, mode: str | None) -> str:
    """A paragraph of the work as HTML: its words, and any chart in it set as a table where it stands."""
    out, pos, first = [], 0, True
    parts = []
    for m in BCP.RP.CHART.finditer(piece):
        parts += [("t", piece[pos:m.start()]), ("c", m)]
        pos = m.end()
    parts.append(("t", piece[pos:]))
    for kind, x in parts:
        if kind == "c":
            if first:
                listed = " only" if re.match(r"\s*(?:פרק|סוד)\b", x.group(2)) else ""
                out.append(f'<p class="lead{listed}">{num}</p>')
                first = False
            h = (square_html(x.group(2)) if x.group(1) == "טבלה" and "‖" in x.group(2)
                 else BCP.RP.chart_html(x.group(1), x.group(2), PROBLEMS, "text"))
            if re.match(r"\s*(?:פרק|סוד)\b", x.group(2)):               # a list of chapters or secrets, not a chart of letters
                h = h.replace('class="chart', 'class="chart list', 1)
            if len(re.split(r"\s+/\s+", x.group(2))) <= 14:              # a short chart is not torn between two pages
                h = h.replace('class="chart', 'class="chart whole', 1)
            if max(len(re.sub(r"[^א-ת]", "", r)) for r in re.split(r"\s+/\s+", x.group(2))) > WIDE_LETTERS:
                h = h.replace('class="chart', 'class="chart wide', 1).replace(" wide wide", " wide")
            out.append(h)
            continue
        x = x.strip()
        if not x:
            continue
        if mode and " / " in f" {x} " or (mode == "שיר" and " | " in x):      # a line of the list or the song to a row
            for line in filter(None, (y.strip(" /") for y in x.split(" / "))):
                halves = "".join(f"<span>{html.escape(h.strip(), quote=False)}</span>" for h in line.split(" | "))
                out.append(f'<p class="row">{num if first else ""}{halves}</p>')
                first = False
            continue
        body = html.escape(x, quote=False)
        body = re.sub(r"\(([^()]*)\)", r'<span class="paren">(\1)</span>', body)
        if COMPLETED:
            body = re.sub(r"\[([^\[\]]*)\]", r'<span class="add">[\1]</span>', body)
        if mode == "שיר":
            body = f"<b>{body[0]}</b>{body[1:]}"
        out.append(f"<p>{num}{body}</p>" if first else f'<p class="cont">{body}</p>')
        first = False
    return "\n".join(out)


# Remnants of a PDF's type that are not letters (ספר הצירוף 2.47 “ובהƒשלמות”, 2.52 and 9.9 a cantillation mark
# over a letter): not printed. What the page has there is to be read against its image (sources/scans, local).
STRAY = re.compile("[ƒ\u0591-\u05af]")


def text_block(key: str, a: str, b: str | None, mode: str | None, upto: str | None, where: str) -> str:
    """The work's own words, from where the last @ of it stopped, set as the text (not a quotation)."""
    work = WORKS[key]
    try:
        addrs = addresses(work, a, b)
    except ValueError as e:
        PROBLEMS.append(f"{where}: @{key} {a}: {e}")
        return ""
    paras = []
    for k in addrs:
        t = S.text(work, k)
        start = PRINTED.get((key, k), 0)
        if not t and (key, k) not in PRINTED:            # no text of its own (`nusach:`, a line of "-")
            BEGUN.append((key, k))
            PRINTED[(key, k)] = 0
            continue
        if start >= len(t):
            PROBLEMS.append(f"{where}: @{key} {k} is set twice")
            continue
        end = len(t)
        if upto and k == addrs[-1]:
            span = S.locate(t, upto, start)
            if span is None:
                PROBLEMS.append(f"{where}: @{key} {k}: “{upto}” not found after what is already set")
                continue
            end = span[1]
            end += len(re.match(r"[\u05b0-\u05c7]*[\])\"'.,:;?!]*", t[end:]).group(0))     # the marks that close the words
            end += len(re.match(r"(?:\s*\([א-ת]+(?: [א-ת]+)?,? [א-ת]{1,3}['\"״׳]?[א-ת]?['׳]?(?:, ?[א-ת]{1,3})?\)(?![א-ת])[.,:]?)?", t[end:]).group(0))   # its verse
            if COMPLETED or key in ("nefesh", "sitrei"):
                ref = re.match(r"\s*\((?:שם|[^()]{4,30}['.:]|[^()]{3,14}, [^()]{1,8}|[א-ת\"]+ [א-ת]{1,3}' [א-ת]{1,3})\)[.,:]*", t[end:])   # its verse, in either form
                end += len(ref.group(0)) if ref else 0
            else:
                end += len(re.match(r"(?:\s*\([א-ת]+(?: [א-ת]+)?,? [א-ת]{1,3}['\"״׳]?[א-ת]?['׳]?(?:, ?[א-ת]{1,3})?\)(?![א-ת])[.,:]?)?", t[end:]).group(0))   # its verse
            if t.rfind("⟦", 0, end) > t.rfind("⟧", 0, end):   # a cut inside a chart takes the chart whole
                end = t.index("⟧", end) + 1
        if start == 0:
            BEGUN.append((key, k))
        PRINTED[(key, k)] = end if re.search("[א-ת]", t[end:]) else len(t)
        piece = re.sub(r"(?<=[א-ת]) \.(?=\s|$)", ".", STRAY.sub("", t[start:end]).strip())      # a space the decode left before a full stop
        for glued in APART.get((key, k), []):
            piece = piece.replace(glued.replace("|", ""), glued.replace("|", " "))
        for whole in TOGETHER.get((key, k), []):         # words the pointed type broke: written as they are, met with or without spaces
            piece = re.sub(r"\s*".join(map(re.escape, whole.replace(" ", ""))), whole, piece)
        if (key, k) in WITHIN and start == 0:
            piece = ""
        if (key, k) in ABSORBED and start == 0:
            piece = BCP.RP.CHART.sub(" ", piece, count=1).strip()
        if (key, k) in CHARTS and start == 0:
            piece = mend_chart(piece, CHARTS[(key, k)])
        line = (key, k) in LINES
        if (key, k) in PROSE or line:      # words of the text the import set as rows of a chart: printed as text
            piece = BCP.RP.CHART.sub(lambda m: " " + " ".join(
                c.strip() for row in re.split(r"\s+/\s+", m.group(2)) for c in row.split("|")
                if c.strip() and not (line and FIGURE_LETTER.fullmatch(c.strip()))) + " ", piece)
            piece = re.sub(r"\s+", " ", piece).strip()
            if line and FIGURE_LETTER.fullmatch(piece):
                piece = ""                 # a line holding only a letter of the figure
        piece = piece if start == 0 else piece.lstrip(".,:; ")
        if PASSED_TO.pop((key, k), None) == start and start and not re.search(r"[.!?]\W*$", t[:start]):
            piece = "… " + piece                 # the words before it, of the same sentence, were passed over
        for o, c in ("[]", "()"):                    # an addition cut in two is closed and opened again
            inside = re.escape(o) + "[^" + re.escape(o + c) + "]*$"
            if start and re.search(inside, t[:start]):
                piece = o + piece
            if re.search(inside, t[:end]):
                piece += c
        run = LINES.get((key, k))
        if run is not None and paras and paras[-1][3] == run:  # a line runs on from the line before
            pk, pfirst, ppiece, _ = paras[-1]
            paras[-1] = (pk, pfirst, (ppiece + " " + piece).strip(), run)
        elif piece:
            paras.append((k, start == 0, piece, run))
    cls = "nusach" + {"שיר": " shir", "טורים": " cols"}.get(mode or "", "")
    out = []
    for k, first, piece, _ in paras:
        num = f'<span class="pn">{k.split(".")[-1]}</span>' if first else ("" if COMPLETED or MAIN[0] else '<span class="pn">…</span>')
        out.append(nusach_html(piece, num, mode))
    cls += " rowed" if any('<p class="row">' in x for x in out) else ""
    return f'\n<div class="{cls}">\n' + "\n".join(out) + ("\n</div><!-- rows -->\n" if "rowed" in cls else "\n</div>\n")      # what follows a song opens its own block


def coverage(key: str, complete: bool, prints: str | None = None) -> None:
    """Every paragraph of the work set whole, once, in its order; with `prints` ("1-16") only those sections of it, and
    a section begun must be whole even while other chapters are not written."""
    if not any(k == key for k, _ in PRINTED):
        return
    work = WORKS[key]
    keys = list(S.paragraphs(work))
    if prints:
        lo, _, hi = str(prints).partition("-")
        keys = [a for a in keys if int(lo) <= int(a.split(".")[0]) <= int(hi or lo) and (key, a) not in TWICE]
        if not complete:
            begun = {a.split(".")[0] for k, a in BEGUN if k == key}
            keys, complete = [a for a in keys if a.split(".")[0] in begun], True
    missing = [a for a in keys if PRINTED.get((key, a), 0) < len(S.text(work, a))]
    order = [a for k, a in BEGUN if k == key]
    if order != sorted(order, key=keys.index):
        PROBLEMS.append(f"@{key}: paragraphs set out of order")
    if missing:
        runs, prev = [], None
        for a in missing:
            i = keys.index(a)
            if prev is not None and i == prev + 1:
                runs[-1][1] = a
            else:
                runs.append([a, a])
            prev = i
        msg = f"@{key}: not yet set in full: " + ", ".join(x if x == y else f"{x}-{y}" for x, y in runs)
        if complete:
            PROBLEMS.append(msg)
        else:
            print("  " + msg, file=sys.stderr)


def check(key: str, a: str, b: str | None, quote: str, where: str) -> None:
    work = WORKS[key]
    a = f"{BAVLI_NAMES.get(key, key.capitalize())}.{a}" if key in BAVLI else a
    try:
        text = " ".join(S.text(work, k) for k in addresses(work, a, b))
        text = re.sub(r"⟦(?:טבלה|שורות|ציור):|⟧", " ", text)   # a chart's marker is not the work's words
    except (KeyError, ValueError) as e:
        PROBLEMS.append(f"{where}: {key} {a}: {e}")
        return
    for piece in re.split(r"…|\.\.\.", quote):
        piece = re.sub(r"\[[^\]]*\]", " ", piece)            # [an insertion] is not the source's
        if len(S.letters(piece)[0].split()) < 1:
            continue
        if S.locate(text, piece) is None:
            PROBLEMS.append(f"{where}: not at {key} {a}{'-' + b if b else ''}: {piece.strip()[:80]}")


INCLUDE = re.compile(r"^@(overview|body|practice|explained) (\S+)\s*$", re.M)
BOXES = re.compile(r"^::: \{\.(?:practice|answers)\}\n.*?^:::[ \t]*$\n?", re.M | re.S)
KEY = re.compile(r"^::: \{\.key\}\n.*?^:::[ \t]*$\n?", re.M | re.S)


def included(md: Path, kind: str, rel: str) -> str:
    """Another chapter's markdown, set inside this one (the edition's sections reuse the course's chapters)."""
    src = (md.parent / rel).resolve()
    if not src.exists():
        PROBLEMS.append(f"{md.name}: @{kind} {rel}: no such file")
        return ""
    t = re.sub(r"\A---\n.*?\n---\n", "", src.read_text(encoding="utf-8"), flags=re.S)
    if kind == "practice":
        return "\n".join(m.group(0) for m in BOXES.finditer(t))
    t = BOXES.sub("", t)
    t = re.sub(r"\A\s*# .*\n", "", t)
    if kind == "explained":
        t = KEY.sub("", t[t.index("\n## ") + 1:] if "\n## " in t else t)
    if kind in ("overview", "explained"):
        t = re.sub(r"^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", t, flags=re.M)
    return t


# Gross prints the drawn shape of the תרועה with Arabic letters that look like a wave (סתרי תורה 6.13): drawn here
WAVE = ('<svg width="34" height="9" viewBox="0 0 34 9" style="vertical-align:middle"><path d="M 1 4.5'
        + "".join(f" q 2 {-5 if k % 2 == 0 else 5} 4 0" for k in range(8))
        + '" fill="none" stroke="#111" stroke-width="1.4"/></svg>')


WOVEN = [False]      # `woven: true`: the works set under the Guide's words, each stretch named at its end (Ronnie, 2026-12-24)
PASSED_TO: dict[tuple[str, str], int] = {}
PASSLINE = re.compile(r"^@- (?:(nefesh|sitrei|chayei) (\d[\d.]*(?:-(\d[\d.]*))?)(?:\s+עד: .+)?\s*$|\S)")


def named(text: str) -> str:
    """The name of the work, small, under the last piece of each stretch of it (a stretch ends at a heading, at the Guide's
    words, or where the other work begins); its pieces with nothing between them stand along one rule."""
    text = re.sub(r'<span class="pn">.*?</span>', "", text)
    text = re.sub(r'\n</div>\s*<div data-work="(\w+)" class="nusach">\n', lambda m: f"\n\x01{m.group(1)}\x01\n", text)
    text = re.sub(r'(<div data-work="(\w+)" class="nusach">)((?:(?!</div>).)*)</div>', _runs, text, flags=re.S)
    parts = re.split(r'(<div data-work="\w+" class="nusach">(?:(?!</div>).)*</div>)', text, flags=re.S)
    for i in range(1, len(parts), 2):
        work = re.match(r'<div data-work="(\w+)"', parts[i]).group(1)
        after = parts[i + 1] if i + 1 < len(parts) else ""
        nxt = re.match(r'<div data-work="(\w+)"', parts[i + 2]).group(1) if i + 2 < len(parts) else None
        if nxt != work or re.search(r"^#|::: \{\.src\}", after, re.M):
            parts[i] = parts[i][:-6].rstrip() + f'\n<p class="work">{NAMES[work]}</p>\n</div>'
    return "".join(parts)


NAMES = {"nefesh": "חיי הנפש", "sitrei": "סתרי תורה"}


def _runs(m) -> str:
    """Stretches of two works that met with nothing between them, each in its own block."""
    out, work = [], m.group(2)
    for piece in re.split("(\x01\\w+\x01)", m.group(3)):
        if piece.startswith("\x01"):
            if piece.strip("\x01") != work:
                work = piece.strip("\x01")
                out.append(f'\n</div>\n\n<div data-work="{work}" class="nusach">\n')
            continue
        out.append(piece)
    return m.group(1) + "".join(out) + "</div>"


def prepare(md: Path) -> str:
    """The chapter's markdown with its quotations checked and its citations rendered."""
    text = md.read_text(encoding="utf-8")
    HERE[0] = int(md.name[:2]) if md.name[:2].isdigit() and MAIN[0] == "nefesh" and not WOVEN[0] else None
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = INCLUDE.sub(lambda m: included(md, m.group(1), m.group(2)), text)
    lines, last = [], None
    for line in text.split("\n"):
        m = TEXTLINE.match(line)
        if m:
            last = (m.group(1), m.group(3) or m.group(2))
        elif last and line.startswith("@| "):
            line = f"@{last[0]} {last[1]} עד: {line[3:].strip()}"
        elif last and line.strip() == "@.":
            line = f"@{last[0]} {last[1]}"
        elif p := PASSLINE.match(line):                  # words passed over: named, not printed (`woven:`)
            if p.group(1):
                last = (p.group(1), p.group(3) or p.group(2))
                line = "@-" + line[2:].strip()
            else:
                rest = line[2:].strip()
                line = f"@-{last[0]} {last[1]}" + ("" if rest == "." else f" עד: {rest}")
        lines.append(line)
    text = "\n".join(lines)
    out, block = [], []

    def flush():
        if not block:
            return
        body = " ".join(l[1:].strip() for l in block)
        m = REF.search(body)
        if m and body.rstrip().endswith(m.group(0)):
            quote = body[:m.start()].strip()
            check(m.group(1), m.group(2), m.group(3), quote.strip("“”"), md.name)
            c = cite(m.group(1), m.group(2), m.group(3), quote.strip("“”"))
            out.append("::: {.src}\n" + REF.sub("", "\n".join(l[1:].lstrip() for l in block)).rstrip()
                       + f"\n\n[{c}]{{.cite}}\n:::\n")
        else:
            out.extend(block)
        block.clear()
    for line in text.split("\n"):
        if line.startswith(">"):
            block.append(line)
            continue
        flush()
        passed = line.startswith("@-") and WOVEN[0]
        m = TEXTLINE.match("@" + line[2:] if passed else line)
        if m:
            block_html = text_block(*m.groups(), md.name)
            if passed:
                PASSED_TO.update({x: PRINTED[x] for x in PRINTED if x[0] == m.group(1)})
            if passed:                                   # kept in the page's source, unseen, so that the letters can be counted
                words = re.sub(r"\s+", " ", re.sub(r'<span class="pn">.*?</span>|<[^>]+>', " ", block_html)).strip()
                out.append(f'\n<div class="passed" data-work="{m.group(1)}" hidden="hidden">{words}</div>\n')
            else:
                out.append(block_html.replace('<div class="nusach', f'<div data-work="{m.group(1)}" class="nusach', 1) if WOVEN[0] else block_html)
            continue
        out.append(line)
    flush()
    text = "\n".join(out)
    # pieces of the text with nothing between them stand along one rule
    text = re.sub(r'\n</div>\s*<div class="nusach">\n', "\n", text)
    if WOVEN[0]:
        text = named(text)

    def inline(m):
        r = REF.match(m.group(3))
        check(r.group(1), r.group(2), r.group(3), m.group(1), md.name)
        if m.string[m.string.rfind("\n", 0, m.start()) + 1:].startswith("|"):
            return f"“{m.group(1)}”"      # in a table's cell: checked, its page not printed
        return f"“{m.group(1)}”{m.group(2)}[({short(cite(r.group(1), r.group(2), r.group(3), m.group(1)))})]{{.cite}}"
    text = QUOTE.sub(inline, text)
    text = REF.sub(lambda r: f"[({short(cite(r.group(1), r.group(2), r.group(3)))})]{{.cite}}", text)
    for q in re.findall(r"“([^”]+)”(?!\s*\[\()", text):
        if len(q.split()) >= 4 and re.search("[א-ת]", q):
            print(f"  note: {md.name}: a quotation with no address: {q[:60]}", file=sys.stderr)
    return text.replace("سسس", WAVE)


LONG_TABLE = 9      # rows: a table longer than this may break across pages
LONG_COMPUTE = 6    # items: a reckoning longer than this may break across pages


def _under_passed(k, under):
    """The same where words were passed over between the Guide's words and the text: those stand first."""
    cut = k.group(2).rindex('<div class="nusach"')
    hidden, head = k.group(2)[:cut], k.group(2)[cut:]

    class Part:
        def group(self, i):
            return {1: k.group(1), 2: head, 3: k.group(3), 4: k.group(4)}[i]
    return hidden + under(Part())


NB = "\u00a0"


def run_on(block: str) -> str:
    """The glosses of an explanation, one <p> each, set as one paragraph: <span class="mila"> after <span class="mila">."""
    block = re.sub(r"<p>(?=<strong>)((?:(?!</p>).)*)</p>", r'<p class="milim"><span class="mila">\1</span></p>', block, flags=re.S)
    block = re.sub(r'(<span class="mila"><strong>)([^\s<]+)', r'\1<span class="nb">\2</span>', block)      # the bullet never parts from the first word
    def whole(m):                                     # an address of up to three words stays on one line; of a longer one, the last two words
        w = m[1].split(" ")
        return '<span class="cite">' + (NB.join(w) if len(w) < 4 else " ".join(w[:-1]) + NB + w[-1]) + "</span>"
    block = re.sub(r'<span class="cite">([^<]*)</span>', whole, block)
    return re.sub(r'</p>\s*<p class="milim">', '<span class="gap">  </span>', block)      # spaces that hang at a line's end, so a bullet that opens a line stands at its edge


def chapter_html(md: Path, n: int | None, label: str | None = None) -> tuple[str, str]:
    body = subprocess.run(["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none"], input=prepare(md),
                          capture_output=True, text=True, check=True).stdout

    def src(m):
        p = (md.parent / m.group(1)).resolve()
        return f'src="file://{BCP.raster(p) if p.suffix == ".svg" else p}"'
    body = re.sub(r'src="(?!/|https?:|file:)([^"]+)"', src, body)
    body = re.sub(r"⟨(.*?)⟩", r'<span class="eq" dir="ltr">\1</span>', body)
    body = body.replace("<table>", '<table dir="rtl">')
    # the wordings explained run on in one paragraph, a bullet before each (Ronnie, 2026-12-30); a sentence that opens on no wording keeps its own line
    body = re.sub(r'<div class="biur">.*?</div>', lambda k: run_on(k[0]), body, flags=re.S)
    if MAIN[0]:                                        # a volume's tables take the width their words need
        body = re.sub(r'<colgroup>.*?</colgroup>', "", body, flags=re.S)
        body = re.sub(r'<table style="[^"]*"', '<table dir="rtl"', body)
    # a long table may run on to the next page (its header repeated), rather than leave half a page empty
    def long(t):
        if t.group(0).count("<tr") <= LONG_TABLE:
            return t.group(0)
        tag = t.group(1)
        tag = re.sub(r'class="', 'class="long ', tag, count=1) if 'class="' in tag else tag[:-1] + ' class="long">'
        return tag + t.group(0)[len(t.group(1)):]
    body = re.sub(r'(<table[^>]*>)(?:(?!</table>).)*</table>', long, body, flags=re.S)
    # so may a reckoning of many lines, item by item, its heading kept with its first lines
    body = re.sub(r'<div class="compute">((?:(?!</div>).)*)</div>',
                  lambda c: c.group(0) if c.group(1).count("<li") <= LONG_COMPUTE
                  else '<div class="compute long">' + c.group(1) + "</div>", body, flags=re.S)
    # a line that leads into a quotation, a table or a figure (it ends with a colon) stays on its page
    body = re.sub(r'(<p>(?:(?!</p>).)*:</p>)\s*(<div class="(?:src|grid|small|verses|heshbon)(?: [^"]*)?">.*?</div>|<figure>.*?</figure>|<table.*?</table>)',
                  lambda k: ('<div class="keep long">' if re.search(r'class="long[ "]', k.group(2)) else '<div class="keep">')
                  + k.group(1) + k.group(2) + "</div>", body, flags=re.S)
    if WOVEN[0]:                                       # the Guide's words stay with the first of the teaching under them
        def under(k):
            head, first, rest = k.group(2), k.group(3), k.group(4)
            more = head + rest + "</div>" if re.search(r"[א-ת]", re.sub(r"<[^>]+>", "", rest)) else ""
            if re.fullmatch(r'\s*<p class="work">.*?</p>\s*', rest, re.S):
                first, more = first + rest, ""
            return f'<div class="keep under">{k.group(1)}{head}{first}</div></div>{more}'
        body = re.sub(r'(<div class="src">(?:(?!</div>).)*</div>\s*)((?:<div class="passed"[^>]*>(?:(?!</div>).)*</div>\s*)*<div class="nusach"[^>]*>)(\s*<p>(?:(?!</p>).)*</p>)((?:(?!</div>).)*)</div>',
                      lambda k: under(k) if "passed" not in k.group(2) else _under_passed(k, under), body, flags=re.S)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    title = re.sub(r"<[^>]+>", "", m.group(1)) if m else md.stem
    if m and n is not None:
        body = body.replace(m.group(0), f'<p class="chno">{f"{label} {heb(n)}" if label else f"פרק {n}"}</p>' + m.group(0), 1)
    return title, body


def motto_cite(book: dict) -> str:
    """The cover's words from a source, checked at their address like every other quotation."""
    key, addr = book["motto_ref"].split()
    check(key, addr, None, book["motto"], "book.yaml")
    return cite(key, addr, None, book["motto"])


def cover_figure(name: str) -> str:
    """A figure of scripts/kitzur-figures.py on the cover (`cover_figure:` in book.yaml), or a drawing of the book's own (a path)."""
    if name.endswith(".svg"):
        return f'<figure class="cfig">{(BOOK / name).read_text(encoding="utf-8")}</figure>'
    spec = importlib.util.spec_from_file_location("kf", ROOT / "scripts" / "kitzur-figures.py")
    kf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kf)
    svg = kf.figure(name, "he")
    for a, b in (("#111", "#000"), ("#5a5a5a", "#4a4a4a"), ("#e9e9e9", "#efefef")):   # the volume's own palette
        svg = svg.replace(a, b)
    return f'<figure class="cfig">{svg}</figure>'


def broken(text: str, at: list[str]) -> str:
    """A line of the text, a phrase to a line."""
    t = html.escape(text, quote=False)
    for w in at:
        t = t.replace(html.escape(w, quote=False), "<br>" + html.escape(w, quote=False), 1)
    return t


def line_of(d: dict, cls: str) -> str:
    """A line of the text set apart (`line:` of a part, `toc_line:`), checked at its address, a phrase to a line with `breaks:`."""
    key, addr = d["at"].split()
    check(key, addr, None, d["text"], "book.yaml")
    t = broken(d["text"], d.get("breaks", []))
    return f'<div class="{cls}"><p>{t}</p><p class="qs">{html.escape(cite(key, addr, None, d["text"]), quote=False)}</p></div>'


def back_page(b: dict) -> str:
    """The outside of the last page (`back:` in book.yaml; CLAUDE.md, "back page"): the text's own lines, each
    checked at its address ("chayei 1.246"), a phrase to a line with `breaks:`, and the brand under a rule."""
    def q(d: dict, cls: str) -> str:
        key, addr = d["at"].split()
        for t in d.get("items", []) + [d["text"]]:
            check(key, addr, None, t, "book.yaml [back]")
        t = html.escape(d["text"], quote=False)
        for w in d.get("breaks", []):
            t = t.replace(w, "<br>" + w, 1)
        ul = "<ul>" + "".join(f"<li>{html.escape(x, quote=False)}</li>" for x in d["items"]) + "</ul>" if d.get("items") else ""
        return f'<div class="{cls}"><p>{t}</p>{ul}<p class="qs">{html.escape(cite(key, addr, None, d["text"]), quote=False)}</p></div>'
    parts = [q(d, d.get("as", "bq")) for d in b["lines"]]
    qr = (ROOT / "templates" / b["qr"]).read_text(encoding="utf-8")
    return ('<section class="back">' + "".join(parts) + f'<div class="foot"><div class="qr">{qr}</div><div>'
            f'<p class="bn">{html.escape(b["brand"])}</p><p class="tg">{html.escape(b["tagline"])}</p></div></div></section>')


NUMS: list[int] = []                                   # the number of each numbered chapter printed, in order
DRAFT: set[int] = set()                                # --draft 3,8,10: a draft of these chapters alone (by their file numbers), the rest left out


def drafted(f: str) -> bool:
    return not DRAFT or int(Path(f).name[:2]) in DRAFT


def build(pages: list[int | None] | None = None, only: int | None = None, chapter: int | None = None) -> tuple[Path, list[tuple[str, str]]]:
    """The whole book, or with `only` = K one titled part (its chapters keep their numbers in the book; the
    opening goes with the first part, the closing tables with the last) as a draft of its own; with `chapter` = N
    that chapter alone, behind the cover, without a contents page."""
    book = coursebook.load(BOOK)
    MAIN[0] = book.get("main")
    UNPOINTED[0] = book.get("points") == "drop"
    load_completions(BOOK / book["completions"] if book.get("completions") else None)
    load_nusach(BOOK / book["nusach"] if book.get("nusach") else None, WORKS[book["main"]] if book.get("main") else "")
    load_pointing(BOOK / book["pointing"] if book.get("pointing") else None, WORKS[book["main"]] if book.get("main") else "")
    load_rows(book)
    PROSE.clear()
    PROSE.update(tuple(x.split()) for x in book.get("prose") or [])
    CHARTS.clear()
    CHARTS.update({tuple(x.split()): how for x, how in (book.get("charts") or {}).items()})
    TOGETHER.clear()
    TOGETHER.update({tuple(x.split()): ws for x, ws in (book.get("together") or {}).items()})
    APART.clear()
    APART.update({tuple(x.split()): ws for x, ws in (book.get("apart") or {}).items()})
    LINES.clear()
    for i, x in enumerate(book.get("lines") or []):
        key, span = x.split()
        a, _, b = span.partition("-")
        LINES.update({(key, k): i for k in addresses(WORKS[key], a, b or None)})
    WOVEN[0] = bool(book.get("woven"))
    TWICE.clear()
    for again, before in (book.get("twice") or {}).items():       # printed once, and only if the two are one text
        key, a = again.split()
        one, two = (re.sub("[^א-ת]", "", S.text(WORKS[key], x)) for x in (str(before), a))
        assert one == two, f"twice: {key} {a} is not {before}"
        TWICE.add((key, a))
    ABSORBED.clear()
    WITHIN.clear()
    for (key, k), how in CHARTS.items():
        if how.get("all"):
            keys = list(S.paragraphs(WORKS[key]))
            after = [keys[keys.index(k) + j] for j in range(1, how.get("with", 0) + 1)]
            how["_with"] = [S.text(WORKS[key], x) for x in after]
            WITHIN.update((key, x) for x in after)
        if how.get("next"):
            keys = list(S.paragraphs(WORKS[key]))
            how["_next"] = [(key, keys[keys.index(k) + j]) for j in range(1, how["next"] + 1)]
    PRINTED.clear()
    BEGUN.clear()
    NUMS.clear()
    unwritten = False
    one = ""
    secs, toc, n = [], [], 0
    titled = [i for i, p in enumerate(book["parts"]) if p.get("title")]
    for i, part in enumerate(book["parts"]):
        files = part.get("files", [])
        if only is not None:
            k = titled.index(i) + 1 if i in titled else (1 if i < titled[0] else len(titled))
            if k != only:
                n += sum(1 for f in files if part.get("numbered", True))
                continue
        HERE[0] = None
        if part.get("restart"):                        # a book of several (`joins:`): each part counts its chapters from the first
            n = 0
        near = files + (book["parts"][i + 1]["files"] if i + 1 < len(book["parts"]) and book["parts"][i + 1].get("restart") else [])
        if part.get("title") and not (chapter is not None and book.get("by_file")) and any(drafted(f) for f in near):
            toc.append(("part", part["title"]))
            intro = "".join(f"<p>{html.escape(p)}</p>" for p in part.get("intro", []))
            if part.get("names"):                      # the part's names in the works, each with the work it is from
                intro = "".join(f'<p class="nm{" more" if j else ""}">{html.escape(t) if j else ""}<span>{html.escape(w)}</span></p>'
                                for j, (t, w) in enumerate(part["names"])) + intro
            secs.append(f'<section class="parttitle"><p class="pn">{html.escape(part.get("label", ""))}</p>'
                        f'<h1>{html.escape(part["title"])}</h1>{intro}{line_of(part["line"], "pline") if part.get("line") else ""}</section>')
        for f in files:
            if chapter is not None and (int(Path(f).name[:2]) != chapter if book.get("by_file") else         # NN = the chapter's file number
                                        chapter != 0 if not part.get("numbered", True) else n + 1 != chapter):
                n += 1 if part.get("numbered", True) else 0
                unwritten = True
                continue
            if not (BOOK / f).exists() or not drafted(f):
                if not DRAFT:
                    print(f"  not written yet: {f}", file=sys.stderr)
                n += 1 if part.get("numbered", True) and book.get("by_file") else 0       # a secret keeps its number
                unwritten = True
                continue
            numbered = part.get("numbered", True)
            if numbered:
                n += 1
            if numbered:
                NUMS.append(n)
            t, b = chapter_html(BOOK / f, n if numbered else None, book.get("label"))
            if chapter is not None:
                one = t
            toc.append(("ch" if numbered else "un", t))
            secs.append(f'<section class="chapter{" tight" if int(Path(f).name[:2]) in book.get("tight", []) else ""}">{b}</section>')      # `tight:` chapters set a hair closer, that would end on a page of two lines
    HERE[0] = None                                     # the cover and the back page name their places in full
    for key in WORKS:
        if key != "moreh":                             # the Guide is quoted, not printed whole
            coverage(key, complete=not unwritten, prints=(book.get("prints") or {}).get(key))
    rows = []
    k = 0
    nums = iter(NUMS)
    counted = book.get("joins") or any(p.get("restart") for p in book["parts"])      # the parts count their chapters each from the first
    labels = iter([(p["label"], p.get("names")) for i, p in enumerate(book["parts"]) if p.get("title") and any(drafted(f) for q in book["parts"][i:i + 2] for f in q.get("files", []))] if counted else [])
    for j, (kind, t) in enumerate(toc):
        pg = (pages[j] or "") if pages else ""
        if kind == "ch":
            k = next(nums)
        if kind == "part" and counted:
            k = 0
            t = f"{next(labels)[0]}: {t}"
        label = f'<span class="n">{heb(k, False) if book.get("label") == "סוד" else k}</span>' if kind == "ch" else ""
        rows.append(f'<li class="{kind}">{label}<span class="t">{html.escape(t)}</span>'
                    f'<span class="dots"></span><span class="pg">{pg}</span></li>')
    own = (book.get("covers") or {}).get(chapter) or {}      # `covers:` a chapter that is a pamphlet of its own: its picture (`figure:`) and its line
    fig = cover_figure(own.get("figure") or book["cover_figure"]) if own.get("figure") or book.get("cover_figure") else ""
    cover = (f'<section class="cover{" pic" if fig else ""}{" joined" if book.get("joins") else ""}"><p class="bs">בס"ד</p><p class="t">{html.escape(book["title"])}</p>'
             f'<p class="s">{html.escape(book["subtitle"])}</p>' + (f'<p class="dr">{html.escape(book["draft_label"])}</p>' if DRAFT else "")
             + fig + "".join(f'<p class="w">{html.escape(w)}</p>' for w in book.get("works", []))
             + (f'<p class="w">{html.escape((book.get("label", "פרק") + " " + heb(chapter) + ": " if chapter and not book.get("by_file") else "") + one)}</p>' if chapter is not None else "")
             + (line_of(own["line"], "cline") if own.get("line") else "")
             + (f'<p class="m">{broken(book["motto"], book.get("motto_breaks", []))}</p>' if book.get("motto") else "")
             + (f'<p class="mc">{html.escape(motto_cite(book))}</p>' if book.get("motto_ref") else "")
             + f'<p class="d">{html.escape(book.get("draft", ""))}</p></section>')
    doc = (f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8">'
           f'<title>{html.escape(book["title"])}</title>'
           f'<link rel="stylesheet" href="../../../templates/course-he.css">{"".join(f"<link rel=stylesheet href=../../../{c}>" for c in book.get("css", []))}</head><body{' class="volume woven"' if WOVEN[0] else ' class="volume"' if COMPLETED or MAIN[0] else ""}>'
           + cover + ("" if chapter is not None else
                      f'<section class="toc{" many" if book.get("by_file") and len(rows) > 30 else ""}"><h1 class="tt">תוכן העניינים</h1>{line_of(book["toc_line"], "tline") if book.get("toc_line") else ""}<ol>{"".join(rows)}</ol></section>')
           + "".join(secs)
           + (back_page(book["back"]) if book.get("back") and only is None and chapter is None else
              back_page(book["backs"][chapter]) if (book.get("backs") or {}).get(chapter) else "") + "</body></html>")      # `backs:` a chapter that is a pamphlet of its own
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    base = book.get("name", NAME) + ("-draft" if DRAFT else "")
    name = f"{base}-{chapter:02}" if chapter is not None else base if only is None else f"{base}-part{only}"
    left = re.findall(r"\{\{[^{}]*\}\}", re.sub(r"<(style|script)\b.*?</\1>|<!--.*?-->", "", doc, flags=re.S))
    if left:                                       # an address the works above do not know went into print as it was written (סוד ו, 2026-12-31)
        sys.exit(f"{name}: a working mark in what would be printed: " + " · ".join(sorted(set(left))[:6]))
    h = OUT / "html" / f"{name}.html"
    h.write_text(doc, encoding="utf-8")
    pdf = OUT / f"{name}.pdf"
    if HTML_ONLY:
        return pdf, toc
    subprocess.run([BCP.RP.R.chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox",
                    "--allow-file-access-from-files", "--generate-pdf-document-outline",
                    "--disable-background-networking", "--disable-component-update",
                    f"--print-to-pdf={pdf.resolve()}", str(h.resolve())], check=True, capture_output=True)
    return pdf, toc


HTML_ONLY = False          # --html: the pages written and checked, not printed


def main(argv: list[str]) -> int:
    global BOOK, HTML_ONLY
    HTML_ONLY = "--html" in argv or "--check" in argv
    only = int(argv[argv.index("--part") + 1]) if "--part" in argv else None
    DRAFT.update(int(x) for x in (argv[argv.index("--draft") + 1].split(",") if "--draft" in argv else []))
    if "--book" in argv:
        BOOK = (Path.cwd() / argv[argv.index("--book") + 1]).resolve()
    chapter = int(argv[argv.index("--chapter") + 1]) if "--chapter" in argv else None
    pdf, toc = build(only=only, chapter=chapter)
    if PROBLEMS:
        print("Quotations not found at their address:")
        for p in dict.fromkeys(PROBLEMS):
            print("  " + p)
        return 1
    if HTML_ONLY:
        print("every quotation found at its address")
        return 0
    if chapter is not None:                            # no contents page to number
        return report(pdf)
    import pymupdf
    with pymupdf.open(pdf) as d:
        outline = d.get_toc()
    # A chapter's title can stand again as a heading inside another (חיי הנפש, 2026-12-24): only the titles, in their order.
    bare = lambda t: re.sub(r"\s+", "", t)               # Chrome's outline can drop a space at a line break
    titles = iter([(bare(t), p) for lv, t, p in outline if lv == 1])
    want = [next((p for x, p in titles if x == bare(t)), None) for _, t in toc]
    missing = [t for (_, t), p in zip(toc, want) if not p]
    PROBLEMS.clear()
    pdf, _ = build(want, only)
    if missing:
        print("not found in the outline (no page in the contents): " + "; ".join(missing))
    return report(pdf)


def report(pdf: Path) -> int:
    print(f"→ {pdf.relative_to(ROOT)}")
    # output/ is not in git: a book whose book.yaml says `keep_pdf: true` keeps its printed PDFs in the repo, in pdf/
    # beside its chapters (Ronnie, 2026-12-24: "i hope you saving these pdf to the repo").
    bk = coursebook.load(BOOK)
    if bk.get("keep_pdf") and not (bk.get("by_file") and pdf.stem != bk["name"]):      # `by_file`: the whole book is kept, not its chapters
        (BOOK / "pdf").mkdir(exist_ok=True)
        shutil.copyfile(pdf, BOOK / "pdf" / pdf.name)
        print(f"  kept: {(BOOK / 'pdf' / pdf.name).relative_to(ROOT)}")
    # Every build reports the pages cut short inside a chapter (Ronnie, 2026-12-11); the proof refuses them.
    spec = importlib.util.spec_from_file_location("proof_pdf", ROOT / "scripts" / "proof-pdf.py")
    proof = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(proof)
    gaps = proof.half_empty(pdf, "course-he")
    for pno, reach, first in gaps:
        print(f"  half-empty: p.{pno} ({reach:.0%}), the next page opens “{first[:50]}”")
    if not gaps:
        print("  no half-empty page inside a chapter")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
