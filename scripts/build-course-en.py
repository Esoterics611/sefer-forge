#!/usr/bin/env python3
"""The English edition of a volume built by scripts/build-course-he.py: the work's whole text in English, piece by piece, with its
explanation (Ronnie, 2026-12-25, חיי הנפש: "this one I need in English and Hebrew"). A4, left to right.

Its folder has a `book.yaml` with `lang: en` and `base:` the Hebrew volume's folder; each chapter has the Hebrew chapter's file name
and **the same shape**, block for block, or the build refuses it:

    # Title / ## Heading                    the same headings, in English
    @nefesh 3.2 עד: <Hebrew last words>     the same pieces of the text (@| and @. as in the Hebrew chapter), and on the lines
    The English of that piece.              right under it, up to the next empty line, the whole piece in English
    > The Rambam's words … {{moreh 1.1.5}}  the same quotations at the same addresses (their Hebrew is checked letter by letter)
    “the text's words” {{nefesh 3.3}}       words of the work quoted in the explanation: they must stand in this edition's own English there
    [“…”]{he="…" at="moreh 1.2.5"}          words of another work quoted in a line: the Hebrew they rest on, checked at its address
    ::: {.heshbon} …                        a reckoning: Hebrew phrases, the English of each in parentheses
    ![caption](figures/x.svg)               the figure of the same name in this folder

Hebrew letters inside English lines are set right to left by the build. So every word of the source has its English, nothing is added
that the Hebrew edition has not, and a change in one edition shows in the other.

**Pamphlets of two works woven together** (`also:` in book.yaml, discourses/011-sodot-hamoreh/kuntresim-en): `@- …` lines (passed over in
the Hebrew) are copied as they stand; each run of the text carries its work's name; `::: {.biur}` blocks explain wordings in bold, which
must stand in this edition's English of the section above them; `english_of:` a folder whose English of a work is quoted where these
pamphlets have none; `@none <why>` where the English itself says what a Hebrew box explains; `::: {.biur .en}` a word the Hebrew reader
knows and the English reader does not (both counted by --boxes); `covers:` and `backs:` as in the Hebrew, per chapter; `css:` over course-en.css.

    python scripts/build-course-en.py --book discourses/012-chayei-hanefesh/en [--chapter NN] [--check | --html]
"""
from __future__ import annotations

import html
import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import sourcelib as S  # noqa: E402
import tanakh  # noqa: E402

OUT = ROOT / "output" / "course"
_spec = importlib.util.spec_from_file_location("bch", ROOT / "scripts" / "build-course-he.py")
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

ROMAN = {1: "I", 2: "II", 3: "III"}
WORD = {1: "One", 2: "Two", 3: "Three"}
WOVEN = [False]                # two works in one chapter: each named, and its places in full
TITLES = {"sitrei": "Sitrei Torah", "chayei": "Chayei HaOlam HaBa", "tz": "Sefer HaTzeruf", "or": "Or HaSechel", "otzar": "Otzar Eden Ganuz",
          "maf": "Mafteach HaShemot", "sulam": "Sulam HaAliyah", "st": "Shaarei Tzedek", "pardes": "Pardes Rimonim",
          "higayon": "The Rambam, Words of Logic", "prakim": "The Rambam, Eight Chapters", "efodi": "Efodi", "shemtov": "Shem Tov", "crescas": "Crescas",
          "maf_sefirot": "Mafteach HaSefirot"}
BAVLI = {k: B.BAVLI_NAMES.get(k, k.capitalize()).replace("_", " ") for k in B.BAVLI}
KIND = re.compile(r"^@(?:- )?(\w+) ([\d.]+)(?P<to>-[\d.]+)?(?: (שיר|טורים))?(?: עד: (.+?))?\s*$")
RATIO = (1.15, 3.1)            # English words to a Hebrew word: outside it a piece of twelve words or more is looked at


def place(a: str) -> str:
    """A place in חיי הנפש, as the reader finds it: Part Two, Secret 5, §2."""
    s, _, p = a.partition(".")
    s = int(s)
    if s == B.HERE[0] and p:                           # inside its own chapter the paragraph is enough
        return f"§{p}"
    part = 1 if s < 17 else 2 if s < 30 else 3
    first = {1: 2, 2: 17, 3: 30}[part]
    where = "the Author's Introduction" if s == 1 else f"the opening of Part {WORD[part]}" if s == first else f"Part {WORD[part]}, Secret {s - first}"
    return where + (f", §{p}" if p else "")


def cite(key: str, a: str, b: str | None = None) -> str:
    if WOVEN[0] and key in ("nefesh", "sitrei"):       # both works count alike: the introduction, three openings, 36 secrets
        s, _, p = a.partition(".")
        part = 1 if int(s) < 17 else 2 if int(s) < 30 else 3
        n = int(s) - {1: 2, 2: 17, 3: 30}[part]
        return ("Chayei HaNefesh " if key == "nefesh" else "Sitrei Torah ") + (f"{ROMAN[part]}:{n}" if n > 0 else "Introduction" if n < 0 else f"{ROMAN[part]}, opening") + (f", §{p}" if p else "")
    if key == "nefesh":
        return place(a)
    if key in ("efodi", "shemtov", "crescas"):
        g, c = a.split(".")[:2]
        return f"{TITLES[key]} on Guide {ROMAN[int(g)]}:{c}"
    if key in ("higayon", "prakim"):
        return f"{TITLES[key]}, ch. {a.split('.')[0]}"
    if key == "moreh":
        g, c = a.split(".")[:2]
        return "Guide, Introduction" if g == "0" else f"Guide {ROMAN[int(g)]}, Introduction" if c == "0" else f"Guide {ROMAN[int(g)]}:{c}"
    if key in BAVLI:
        return f"{BAVLI[key]} {a.split('.')[0]}{'ab'[int(a.split('.')[1]) - 1]}"
    if key == "sy":
        return f"Sefer Yetzirah {':'.join(a.split('.')[:2])}"
    return f"{TITLES.get(key, B.WORKS[key])}, §{a.split('.')[1] if key == 'chayei' else a}"      # חיי העולם הבא is one run of paragraphs


LIST = re.compile(r"(?<![א-ת״׳(] )(?<![א-ת״׳(])([א-ת][א-ת״׳]{0,4})((?:, (?!ו[א-ת]{2})[א-ת][א-ת״׳]{0,4})+)(?![א-ת״׳]| [א-ת])")


def in_order(text: str) -> str:
    """A list of Hebrew letters or words in an English line reads left to right, each word in itself right to left."""
    return LIST.sub(lambda m: m[1] + m[2].replace(", ", "\u200e, "), text)


def small(place: str) -> str:
    """A place may break after a comma and nowhere else, so that a line before a long one is not pulled apart."""
    return re.sub(r"(?<!,) ", "\u00a0", place)


def blocks(md: str) -> list[dict]:
    """A chapter as its blocks, in order: heading, piece of the text, quotation, box, figure, table, list, paragraph."""
    md = re.sub(r"\A---\n.*?\n---\n", "", md, flags=re.S)
    md = re.sub(r"<!--.*?-->|<style>.*?</style>", "", md, flags=re.S)
    lines, out, i, last = md.split("\n"), [], 0, None
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("@- "):                       # passed over in the Hebrew, and so here
            m = KIND.match(ln)
            out.append({"k": "passed", "key": m[1], "at": m[2], "to": (m["to"] or "").lstrip("-") or None, "upto": S.letters(m[5])[0].strip() if m[5] else None} if m else {"k": "bad", "t": ln})
            i += 1
        elif ln.startswith("@none"):
            out.append({"k": "box", "cls": "biur", "raw": "", "none": ln[5:].strip()})
            i += 1
        elif ln.startswith("@"):
            if ln.startswith("@| "):
                key, addr, mode, upto = last[0], last[1], None, ln[3:].strip()
            elif ln.strip() == "@.":
                key, addr, mode, upto = last[0], last[1], None, None
            else:
                m = KIND.match(ln)
                if not m:
                    out.append({"k": "bad", "t": ln})
                    i += 1
                    continue
                key, addr, mode, upto, to = m[1], m[2], m[4], m[5], (m["to"] or "").lstrip("-") or None
            last = (key, addr)
            to = to if ln.startswith(f"@{key} ") else None
            i, body = i + 1, []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("@", "#", ":::")):
                body.append(lines[i])
                i += 1
            out.append({"k": "piece", "key": key, "at": addr, "to": to, "mode": mode, "upto": S.letters(upto)[0].strip() if upto else None,
                        "body": "\n".join(body)})
        elif ln.startswith("#"):
            out.append({"k": "head", "n": len(ln) - len(ln.lstrip("#")), "t": ln.lstrip("# ").strip(), "raw": ln})
            i += 1
        elif ln.startswith(">"):
            body = []
            while i < len(lines) and lines[i].startswith(">"):
                body.append(lines[i])
                i += 1
            refs = [f"{r[1]} {r[2]}" + (f"-{r[3]}" if r[3] else "") for r in B.REF.finditer(" ".join(body))]
            out.append({"k": "quote", "refs": refs, "raw": "\n".join(body)})
        elif ln.startswith(":::"):
            cls, body, depth = " ".join(re.findall(r"\.(\w+)", ln)), [ln], 1
            i += 1
            while i < len(lines) and depth:
                depth += 1 if re.match(r":{3,}\s*\S", lines[i]) else -1 if re.match(r":{3,}\s*$", lines[i]) else 0
                body.append(lines[i])
                i += 1
            out.append({"k": "box", "cls": cls, "raw": "\n".join(body)})
        elif ln.startswith("!["):
            m = re.match(r"!\[(.*)\]\(([^)]+)\)", ln)
            out.append({"k": "fig", "name": Path(m[2]).stem if m else ln, "raw": ln})
            i += 1
        else:
            kind = "table" if ln.startswith("|") else "list" if re.match(r"(?:[-*]|\d+\.) ", ln) else "para"
            body = []
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("@", "#", ":::", ">", "![")):
                body.append(lines[i])
                i += 1
            rows = sum(1 for x in body if x.startswith("|")) if kind == "table" else sum(1 for x in body if re.match(r"(?:[-*]|\d+\.) ", x))
            out.append({"k": kind, "rows": rows, "raw": "\n".join(body)})
    return out


def shape(b: dict) -> tuple:
    return {"head": lambda: ("heading", b["n"]), "piece": lambda: ("text", b["key"], b["at"], b["upto"]), "passed": lambda: ("passed over", b["key"], b["at"], b["to"], b["upto"]), "quote": lambda: ("quotation", *b["refs"]),
            "box": lambda: ("box", b["cls"]), "fig": lambda: ("figure", b["name"]), "table": lambda: ("table", b["rows"]),
            "list": lambda: ("list", b["rows"]), "para": lambda: ("paragraph",), "bad": lambda: ("not read", b["t"])}[b["k"]]()


WORDS = lambda s: re.sub(r"[^a-z0-9א-ת ]", "", re.sub(r"\s+", " ", re.sub(r"[*_—–-]", " ", re.sub(r"\[[^\]]*\]\{[^}]*\}|\([^)]*\)", " ", s.lower())))).split()      # noqa: E731


def english(folder: Path) -> dict[str, str]:
    """{address: this edition's English of it}, from every chapter there is."""
    out: dict[str, str] = {}
    for f in sorted(folder.glob("[0-9]*.md")):
        for b in blocks(f.read_text(encoding="utf-8")):
            if b["k"] == "piece":
                out[f"{b['key']} {b['at']}"] = out.get(f"{b['key']} {b['at']}", "") + " " + b["body"]
            elif b["k"] == "quote" and len(b["refs"]) == 1:           # the Rambam's words, for a line of them on a cover or a back page
                out[b["refs"][0]] = out.get(b["refs"][0], "") + " " + B.REF.sub("", re.sub(r"(?m)^> ?", "", b["raw"]))
    return out


def elsewhere(book: dict, folder: Path) -> dict[str, str]:
    """The English of the same works in another edition of ours, for words quoted from places these chapters have not."""
    return english((folder / book["english_of"]).resolve()) if book.get("english_of") else {}


def setup(folder: Path) -> tuple[dict, Path]:
    book = yaml.safe_load((folder / "book.yaml").read_text(encoding="utf-8"))
    base = (folder / book["base"]).resolve()
    hb = yaml.safe_load((base / "book.yaml").read_text(encoding="utf-8"))
    B.MAIN[0], B.UNPOINTED[0] = hb.get("main"), hb.get("points") == "drop"
    WOVEN[0] = bool(hb.get("woven"))
    return book, base


def check(path: Path, theirs: dict[str, str] | None = None) -> list[str]:
    """What is wrong in one English chapter, against its Hebrew twin and this edition's own words."""
    book, base = setup(path.parent)
    twin, out = base / path.name, []
    if not twin.exists():
        return [f"{path.name}: no Hebrew chapter of this name in {base.name}/"]
    text = path.read_text(encoding="utf-8")
    whole, he = blocks(text), blocks(twin.read_text(encoding="utf-8"))
    en = [b for b in whole if b.get("cls") != "biur en"]
    out += [f"{path.name}: @none with no reason" for b in en if b.get("none") == ""]
    for i in range(max(len(en), len(he))):
        a, b = (shape(x[i]) if i < len(x) else ("nothing",) for x in (en, he))
        if a != b:
            near = next((x["body"] if x["k"] == "piece" else x.get("raw", "") for x in reversed(en[:i])), "")
            out.append(f"{path.name}: block {i + 1} is {a}, in the Hebrew it is {b}; it stands after “{near[-60:].strip()}”")
            break
    pos: dict[str, int] = {}
    for b in en:
        if b["k"] not in ("piece", "passed"):
            continue
        work = B.WORKS[b["key"]]
        src, start = " ".join(S.text(work, x) for x in B.addresses(work, b["at"], b["to"])), pos.get((b["key"], b["at"]), 0)
        end = len(src)
        if b["upto"]:
            hit = S.locate(src, b["upto"], start)
            if hit is None:
                out.append(f"{path.name}: {b['at']}: “{b['upto']}” not found after what is set")
                continue
            end = hit[1]
        pos[b["key"], b["at"]] = end
        if b["k"] == "passed":
            continue
        out += [f"{path.name}: {b['at']}: {x}" for x in tanakh.wrong_places(b["body"], src[start:end])]
        n, m = len(re.findall("[א-ת\"']+", re.sub(r"\([^)]*\)", " ", src[start:end]))), len(b["body"].split())
        if re.search(r"(?m)^(?:[=~#>|]|@@)|(?: |^)=\d+\.\d+:|\{\{", b["body"]):
            out.append(f"{path.name}: {b['at']}: a working mark left in the English: “{b['body'][:60]}”")
        if not b["body"].strip():
            out.append(f"{path.name}: {b['at']} … {b['upto'] or 'end'}: no English under it")
        elif n >= 12 and not RATIO[0] <= m / n <= RATIO[1]:
            out.append(f"{path.name}: {b['at']} … {b['upto'] or 'end'}: {m} English words for {n} Hebrew: is all of it there, and only it?")
    theirs = english(path.parent) if theirs is None else theirs
    other = elsewhere(book, path.parent)
    seen: list[str] = []
    for b in whole:                                    # a wording explained stands in the English of its section
        if b["k"] == "head":
            seen = []
        elif b["k"] in ("piece", "quote"):
            seen.append(b.get("body") or b["raw"])
        elif b["k"] == "box" and b["cls"].startswith("biur"):
            over = " " + " ".join(WORDS(" ".join(re.sub(r"(?m)^> ?|[()]", " ", x) for x in seen))) + " "
            for m in re.finditer(r"(?m)^\*\*(.+?)\*\*:", b["raw"]):
                for bit in re.split(r"…|\.\.\.", m[1]):
                    bit = re.sub(r"[()]", " ", bit)
                    if WORDS(bit) and f" {' '.join(WORDS(bit))} " not in over:
                        out.append(f"{path.name}: explained, but not in the English above it: “{bit.strip()}”")
    own = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    for m in B.QUOTE.finditer(re.sub(r"(?m)^>.*$", "", own)):      # (a `>` block stands on its Hebrew twin)
        r = B.REF.match(m[3])
        if r[1] not in ("nefesh", "sitrei"):
            out.append(f"{path.name}: “{m[1][:60]}” {m[3]}: words of another work carry their Hebrew: [“…”]{{he=\"…\" at=\"{r[1]} {r[2]}\"}}")
            continue
        there = " ".join(theirs.get(f"{r[1]} {x}", "") + " " + other.get(f"{r[1]} {x}", "") for x in B.addresses(B.WORKS[r[1]], r[2], r[3]))
        if WOVEN[0] and not there.strip():
            out.append(f"{path.name}: “{m[1][:60]}”: no English of ours at {r[1]} {r[2]}: give its Hebrew, [“…”]{{he=\"…\" at=\"{r[1]} {r[2]}\"}}")
            continue
        if not there.strip():
            if (path.parent / f"{int(r[2].split('.')[0]):02}").parent.glob(f"{int(r[2].split('.')[0]):02}-*.md") and any(path.parent.glob(f"{int(r[2].split('.')[0]):02}-*.md")):
                out.append(f"{path.name}: “{m[1][:60]}”: nothing at {r[1]} {r[2]}")
            continue
        for piece in re.split(r"…|\.\.\.", m[1]):
            if WORDS(piece) and f" {' '.join(WORDS(piece))} " not in f" {' '.join(WORDS(there))} ":
                out.append(f"{path.name}: not this edition's words at {r[1]} {r[2]}: “{piece.strip()[:80]}”")
    for m in re.finditer(r'\]\{he="([^"]+)"(?: at="(\w+) ([\d.]+)(?:-([\d.]+))?")?\}', own):
        if not m[2]:
            out.append(f"{path.name}: he=\"{m[1][:40]}\" has no address (at=\"moreh 1.2.5\")")
            continue
        n = len(B.PROBLEMS)
        B.check(m[2], m[3], m[4], m[1], path.name)
        out += B.PROBLEMS[n:]
        del B.PROBLEMS[n:]
    if re.search(r"\{\{|@\w+ \d", re.sub(B.REF, "", re.sub(r"(?m)^@.*$", "", own))):
        out.append(f"{path.name}: a mark that is not read: " + re.search(r"\{\{.{0,30}|@\w+ \d.{0,20}", re.sub(B.REF, "", re.sub(r"(?m)^@.*$", "", own)))[0])
    for b in en:
        if b["k"] not in ("piece", "passed"):
            out += [f"{path.name}: {x}" for x in tanakh.wrong_places(b.get("raw", ""))]
    for h in (b for b in en if b["k"] == "head"):
        if re.search("[א-ת]", h["t"]):
            out.append(f"{path.name}: Hebrew in a heading: {h['t']}")
    spec = importlib.util.spec_from_file_location("ck", ROOT / "scripts" / "check-reckonings.py")
    ck = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ck)
    return out + ck.check(path, None)[2]


HEBREW = re.compile(r"[א-ת][א-ת\"'׳״\u05b0-\u05c7]*(?:(?:[ ,־]| … )+[א-ת][א-ת\"'׳״\u05b0-\u05c7]*)*(?:['׳])?")


def hebrew_spans(body: str) -> str:
    """Runs of Hebrew inside the English set right to left, in the Hebrew face."""
    parts = re.split(r"(<[^>]+>)", body)
    for i in range(0, len(parts), 2):
        parts[i] = HEBREW.sub(lambda m: f'<span class="he" dir="rtl">{m[0]}</span>', html.unescape(parts[i]).replace("&", "&amp;").replace("<", "&lt;")
                              ) if re.search("[א-ת]", parts[i]) else parts[i]
    return "".join(parts)


def raster(svg: Path) -> Path:
    """The figure as a picture at print resolution, in the edition's own faces (kept by its content: made once)."""
    import hashlib
    text = svg.read_text(encoding="utf-8")
    m = re.search(r'width="(\d+)" height="(\d+)"', text)
    w, h = int(m[1]), int(m[2])
    out = OUT / "html" / "fig" / f"{svg.stem}-{hashlib.md5(text.encode()).hexdigest()[:10]}.png"
    if out.exists():
        return out
    out.parent.mkdir(parents=True, exist_ok=True)
    F = (ROOT / "templates" / "fonts").as_uri()
    page = out.with_suffix(".html")
    page.write_text(f"""<html><head><meta charset="utf-8"><style>
@font-face {{ font-family: "EB Garamond"; src: url("{F}/EBGaramond-Regular.ttf"); }}
@font-face {{ font-family: "EB Garamond"; font-weight: bold; src: url("{F}/EBGaramond-SemiBold.ttf"); }}
@font-face {{ font-family: "EB Garamond"; font-style: italic; src: url("{F}/EBGaramond-Italic.ttf"); }}
@font-face {{ font-family: "Frank Ruhl Libre"; src: url("{F}/FrankRuhlLibre-Regular.ttf"); }}
@font-face {{ font-family: "Frank Ruhl Libre"; font-weight: bold; src: url("{F}/FrankRuhlLibre-Bold.ttf"); }}
body {{ margin: 0; background: #fff }} svg {{ display: block }}</style></head><body>{text}</body></html>""", encoding="utf-8")
    subprocess.run([B.BCP.RP.R.chrome(), "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=3", f"--window-size={w},{h}", f"--screenshot={out.resolve()}", str(page.resolve())],
                   check=True, capture_output=True)
    page.unlink()
    return out


def chapter_html(md: Path, over: str | None, pictures: bool = True) -> tuple[str, str]:
    """One chapter's page: the pieces along their rule, the rest through pandoc."""
    out, begun, named = [], set(), set()             # named: the first time a work stands in a pamphlet its name is opened
    B.HERE[0] = int(md.name[:2])
    for b in blocks(md.read_text(encoding="utf-8")):
        if b["k"] == "piece":
            num = "" if WOVEN[0] or b["at"] in begun else f"[{b['at'].split('.')[-1]}]{{.pn}} "
            begun.add(b["at"])
            head = f"::: {{.nusach{' .shir' if b['mode'] == 'שיר' else ''}{" data-work=" + b["key"] if WOVEN[0] else ""}{" data-first=y" if WOVEN[0] and b["key"] not in named else ""}}}\n"
            named.add(b["key"])
            if out and out[-1].startswith((head, head.replace("}\n", " data-first=y}\n"))):         # pieces with nothing between them stand along one rule
                out[-1] = out[-1][:-4] + f"\n\n{num}{b['body']}\n:::"
            else:
                out.append(f"{head}{num}{b['body']}\n:::")
        elif b["k"] == "passed" or b.get("none"):
            continue
        elif b["k"] == "quote":
            r = B.REF.search(b["raw"])
            body = B.REF.sub("", "\n".join(x[1:].lstrip() for x in b["raw"].split("\n"))).rstrip()
            out.append(f"::: {{.src}}\n{body}\n\n[{cite(*r.groups())}]{{.cite}}\n:::" if r else b["raw"])
        elif b["k"] == "box" and b["cls"].startswith("biur") and out and out[-1].startswith("::: {.biur}"):      # two notes in a row stand along one rule
            out[-1] = out[-1][:-4] + "\n\n" + "\n".join(b["raw"].split("\n")[1:])
        else:
            out.append(re.sub(r"^::: \{\.biur \.en\}", "::: {.biur}", b["raw"]))
    text = "\n\n".join(out)
    text = re.sub(r"(?<=[א-ת])\"(?=[א-ת])", "״", re.sub(r"(?<=[א-ת])'(?![a-z])", "׳", text))      # gershayim and geresh inside Hebrew words, never curled
    text = in_order(text)
    text = text.replace("سسس", B.WAVE)                 # the trembling blast of the shofar, as he draws it
    text = B.REF.sub(lambda r: f"[({small(cite(r[1], r[2], r[3]))})]{{.cite}}", text)
    text = re.sub(r'\[(“[^”]*”)\]\{he="[^"]*" at="(\w+) ([\d.]+)(?:-[\d.]+)?"\}', lambda m: f"{m[1]} [({small(cite(m[2], m[3]))})]{{.cite}}", text)
    body = subprocess.run(["pandoc", "-f", "markdown-implicit_header_references", "-t", "html5", "--wrap=none"], input=text, capture_output=True, text=True, check=True).stdout
    body = re.sub(r" (…|\.\.\.)(?=[\s<.,”])", "\u00a0\\1", body)       # the mark of words left out never opens a line by itself
    body = re.sub(r"⟨(.*?)⟩", r'<span class="eq">\1</span>', body)
    body = re.sub(r"<colgroup>.*?</colgroup>", "", body, flags=re.S)
    body = re.sub(r'<table style="[^"]*"', "<table", body)
    body = re.sub(r'(<p>(?:(?!</p>).)*:</p>)\s*(<div class="(?:src|heshbon)">.*?</div>|<figure>.*?</figure>|<table.*?</table>)',
                  r'<div class="keep">\1\2</div>', body, flags=re.S)
    body = re.sub(r'<div class="biur(?: en)?">.*?</div>', lambda k: B.run_on(re.sub(r"(<p><strong>)(?=[א-ת])", "\\1\u2060<i></i>", k[0])), body, flags=re.S)      # (a wording that opens in Hebrew keeps its words in one run)
    body = hebrew_spans(body)

    def src(m):
        p = (md.parent / m.group(1)).resolve()
        if not p.exists():
            B.PROBLEMS.append(f"{md.name}: no figure {m.group(1)}")
            return m.group(0)
        return f'src="file://{raster(p) if pictures else p}"'
    body = re.sub(r'src="(?!/|https?:|file:)([^"]+)"', src, body)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    title = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))) if m else md.stem
    if m and over:
        body = body.replace(m.group(0), f'<p class="chno">{over}</p>' + m.group(0), 1)
    return title, body


def words_of(d: dict, theirs: dict[str, str], where: str) -> str:
    """The place of a line set apart (cover, part, back page), after its words are found in this edition's English there."""
    key, addr = d["at"].split()
    for t in [d["text"], *d.get("items", [])]:
        for piece in re.split(r"…|\.\.\.", t):
            if WORDS(piece) and f" {' '.join(WORDS(piece))} " not in f" {' '.join(WORDS(theirs.get(d['at'], '')))} ":
                B.PROBLEMS.append(f"book.yaml [{where}]: not this edition's words at {d['at']}: “{piece.strip()[:70]}”")
    return cite(key, addr)


def lined(text: str, at: list[str]) -> str:
    t = html.escape(text, quote=False)
    for w in at or []:
        t = t.replace(html.escape(w, quote=False), "<br>" + html.escape(w, quote=False), 1)
    return hebrew_spans(t)


def build(folder: Path, chapter: int | None, pages: list | None, html_only: bool) -> tuple[Path, list]:
    book, base = setup(folder)
    theirs = english(folder)
    B.HERE[0] = None
    secs, toc, n, one = [], [], 0, ""
    for i, part in enumerate(book["parts"]):
        files = part.get("files", [])
        near = files + (book["parts"][i + 1]["files"] if i + 1 < len(book["parts"]) and book["parts"][i + 1].get("restart") else [])
        B.HERE[0] = None
        if part.get("restart"):
            n = 0
        if part.get("title") and chapter is None and any(B.drafted(f) for f in near):
            toc.append(("part", f"{part['label']}: {part['title']}"))
            line = part.get("line")
            pl = f'<div class="pline"><p>{lined(line["text"], line.get("breaks"))}</p><p class="qs">{words_of(line, theirs, "part")}</p></div>' if line else ""
            secs.append(f'<section class="parttitle"><p class="pn">{part["label"]}</p><h1>{html.escape(part["title"])}</h1>{pl}</section>')
        for f in files:
            numbered = part.get("numbered", True)
            n += numbered
            if chapter is not None and int(f[:2]) != chapter:
                continue
            if not B.drafted(f):
                continue
            if not (folder / f).exists():
                print(f"  not written yet: {f}", file=sys.stderr)
                continue
            B.PROBLEMS.extend(check(folder / f, theirs))
            t, b = chapter_html(folder / f, f"Secret {n}" if numbered else None, pictures=not html_only)
            one = (f"Secret {n}: " if numbered else "") + t
            toc.append((f"ch{n}" if numbered else "un", t))
            secs.append(f'<section class="chapter{" tight" if int(f[:2]) in book.get("tight", []) else ""}">{b}</section>')
    B.HERE[0] = None                                   # the cover and the back page name their places in full
    rows = "".join(f'<li class="{re.sub("[0-9]", "", k)}">' + (f'<span class="n">{k[2:]}</span>' if k.startswith("ch") else "")
                   + f'<span class="t">{html.escape(t)}</span><span class="dots"></span><span class="pg">{(pages[j] or "") if pages else ""}</span></li>'
                   for j, (k, t) in enumerate(toc))
    own = (book.get("covers") or {}).get(chapter) or {}      # a chapter that is a pamphlet of its own: its picture and its line
    if own.get("figure"):
        book["cover_figure"] = own["figure"]
    fig = f'<figure class="cfig">{(folder / book["cover_figure"]).read_text(encoding="utf-8")}</figure>' if book.get("cover_figure") and (
        folder / book["cover_figure"]).exists() else ""
    for x, y in (("#111", "#000"), ("#444", "#4a4a4a"), ("#e8e8e8", "#efefef")):       # the volume's own palette
        fig = fig.replace(x, y)
    m = book.get("motto")
    cover = (f'<section class="cover{" pic" if fig else ""}"><p class="bs"><span class="he" dir="rtl">בס"ד</span></p><p class="t">{lined(book["title"], book.get("title_breaks"))}</p>'
             + (f'<p class="ht"><span class="he" dir="rtl">{html.escape(book["hebrew_title"])}</span></p>' if book.get("hebrew_title") else "")
             + f'<p class="s">{html.escape(book["subtitle"])}</p>' + (f'<p class="dr">{html.escape(book["draft_label"])}</p>' if B.DRAFT else "") + fig
             + (f'<p class="w">{html.escape(one)}</p>' + (f'<div class="cline"><p>{lined(own["line"]["text"], own["line"].get("breaks"))}</p><p class="qs">{words_of(own["line"], theirs, "cover")}</p></div>'
                if own.get("line") else "") if chapter is not None else
                f'<p class="m">{lined(m["text"], m.get("breaks"))}</p><p class="mc">{words_of(m, theirs, "cover")}</p>' if m else "") + "</section>")
    toc_html = "" if chapter is not None else f'<section class="toc{" many" if len(toc) > 30 else ""}"><h1 class="tt">Contents</h1><ol>{rows}</ol></section>'
    back = ""
    if book.get("back") and chapter is None or (book.get("backs") or {}).get(chapter):
        def q(d):
            c = words_of(d, theirs, "back")
            ul = "<ul>" + "".join(f"<li>{lined(x, None)}</li>" for x in d["items"]) + "</ul>" if d.get("items") else ""
            return f'<div class="{d.get("as", "bq")}"><p>{lined(d["text"], d.get("breaks"))}</p>{ul}<p class="qs">{c}</p></div>'
        b = book["back"] if chapter is None else book["backs"][chapter]
        qr = (ROOT / "templates" / b["qr"]).read_text(encoding="utf-8")
        back = ('<section class="back">' + "".join(q(d) for d in b["lines"]) + f'<div class="foot"><div class="qr">{qr}</div><div>'
                f'<p class="bn">{html.escape(b["brand"])}</p><p class="tg">{html.escape(b["tagline"])}</p></div></div></section>')
    style = "".join(re.findall(r"<style>.*?</style>", " ".join((folder / f).read_text(encoding="utf-8") for p in book["parts"] for f in p.get("files", [])
                                                               if chapter is not None and int(f[:2]) == chapter and (folder / f).exists()), re.S))      # a pamphlet's own fitting
    doc = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(book["title"])}</title>'
           f'<link rel="stylesheet" href="../../../templates/course-en.css">{"".join(f"<link rel=stylesheet href=../../../{c}>" for c in book.get("css", []))}</head><body>{style}{cover}{toc_html}{"".join(secs)}{back}</body></html>')
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    name = book["name"] + ("-draft" if B.DRAFT else "") + (f"-{chapter:02}" if chapter is not None else "")
    h, pdf = OUT / "html" / f"{name}.html", OUT / f"{name}.pdf"
    h.write_text(doc, encoding="utf-8")
    if not html_only:
        subprocess.run([B.BCP.RP.R.chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox", "--allow-file-access-from-files",
                        "--generate-pdf-document-outline", "--disable-background-networking", "--disable-component-update",
                        f"--print-to-pdf={pdf.resolve()}", str(h.resolve())], check=True, capture_output=True)
    return pdf, toc


def main(argv: list[str]) -> int:
    folder = (Path.cwd() / argv[argv.index("--book") + 1]).resolve()
    chapter = int(argv[argv.index("--chapter") + 1]) if "--chapter" in argv else None
    html_only = "--check" in argv or "--html" in argv
    B.DRAFT.update(int(x) for x in (argv[argv.index("--draft") + 1].split(",") if "--draft" in argv else []))      # these chapters alone, a draft
    pdf, toc = build(folder, chapter, None, html_only)
    if B.PROBLEMS:
        print("\n".join(dict.fromkeys(B.PROBLEMS)))
        return 1
    if html_only:
        print("every piece has its English, and every quotation its words")
        return 0
    if chapter is None:
        import pymupdf
        with pymupdf.open(pdf) as d:
            outline = d.get_toc()
        bare = lambda t: re.sub(r"\W+", "", t).lower()      # noqa: E731
        tops, want, at = [(bare(t), p) for lv, t, p in outline if lv == 1], [], 0      # Chrome writes a title that runs to two lines twice
        for k, t in toc:
            name = bare(re.sub(r"^Part \w+: ", "", t) if k == "part" else t)
            j = next((j for j in range(at, len(tops)) if tops[j][0] in (name, name * 2)), None)
            want.append(tops[j][1] if j is not None else None)
            at = j + 1 if j is not None else at
        if None in want:
            print("no page found for: " + "; ".join(t for (_, t), p in zip(toc, want) if not p))
        pdf, _ = build(folder, None, want, False)
    print(f"→ {pdf.relative_to(ROOT)}")
    if chapter is not None:                            # nothing of the cover runs over, and nothing of it is cut off
        import pymupdf
        with pymupdf.open(pdf) as d:
            first, second = d[0].get_text().split(), [w for w in d[1].get_text().split() if not w.isdigit()]
        own = (yaml.safe_load((folder / "book.yaml").read_text(encoding="utf-8")).get("covers") or {}).get(chapter, {}).get("line")
        if second[:1] not in (["Secret"], ["The"]) and WOVEN[0] or own and cite(*own["at"].split()).split()[-1] not in first:
            print(f"  the cover runs over its page: page 2 opens “{' '.join(second[:6])}”")
            return 1
    if yaml.safe_load((folder / "book.yaml").read_text(encoding="utf-8")).get("keep_pdf") and (chapter is None or WOVEN[0]) and not B.DRAFT:
        (folder / "pdf").mkdir(exist_ok=True)
        shutil.copyfile(pdf, folder / "pdf" / pdf.name)
        print(f"  kept: {(folder / 'pdf' / pdf.name).relative_to(ROOT)}")
    spec = importlib.util.spec_from_file_location("proof_pdf", ROOT / "scripts" / "proof-pdf.py")
    proof = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(proof)
    for pno, reach, first in proof.half_empty(pdf, "moreh-pamphlet-en" if WOVEN[0] else "course-en"):
        print(f"  half-empty: p.{pno} ({reach:.0%}), the next page opens “{first[:50]}”")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
