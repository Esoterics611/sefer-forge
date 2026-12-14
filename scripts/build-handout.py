#!/usr/bin/env python3
"""Print a class handout: a short Hebrew text with footnotes at the foot of each page.

Usage:
    python scripts/build-handout.py discourses/004-levushei-haneshama/handouts/levushei-haneshama-mavo.md

The handout is markdown (pandoc) with front matter (`title`, `subtitle`, `pages`). A footnote is an
inline span, `[עץ חיים, שער כ"ו, פרק א'.]{.fn}`, set at the foot of its page (WeasyPrint's
`float: footnote`; `pip install weasyprint`). Layout: templates/handout.css. When `pages:` is given,
`lang: en` (or fr) prints left to right in EB Garamond (templates/handout-latin.css). The build
chooses the largest type size (14pt down to 10pt) at which the handout fits in that many
pages, so it fills them. Writes output/handouts/<name>.pdf; proof it with scripts/proof-pdf.py.

`size: A5` with `fold: true` makes a booklet of one sheet folded (`pages: 4`: the front, the inside spread, the
back cover; templates/handout-booklet.css, and handout-booklet-latin.css over it for English or French), its
type 12.5pt down to 10.5pt so that it comes to exactly `pages:`. A translation's quotations are checked by the
Hebrew they rest on: printed beside them (`[...]{.he}`) or carried unprinted (`[“...”]{he="..."}`).

`glossary:` (a list of lexicon slugs, or `{slug: …, senses: [1, 3]}` for some of an entry's meanings)
prints the entries of knowledge/lexicon/ at the end, under `glossary_title:` (default מילון המונחים):
each meaning with the words it rests on, quoted at their address. Every such quotation is found again
in sources/ before the build goes on (scripts/lexicon.py's own look-up); a meaning with none is refused.
"""
from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CSS = ROOT / "templates" / "handout.css"
CSS_LATIN = ROOT / "templates" / "handout-latin.css"      # English or French: over handout.css
CSS_BOOKLET = ROOT / "templates" / "handout-booklet.css"  # size: A5, a sheet folded: over handout.css
CSS_BOOKLET_LATIN = ROOT / "templates" / "handout-booklet-latin.css"  # an English or French booklet: last


def html_of(md: str, lang: str) -> str:
    r = subprocess.run(["pandoc", "-f", "markdown+fenced_divs+bracketed_spans" + ("-smart" if lang == "he" else "+smart"), "-t", "html5",
                        "--standalone", "--wrap=none", "--metadata", f"lang={lang}", "--metadata", f"dir={'rtl' if lang == 'he' else 'ltr'}"],
                       input=md, capture_output=True, text=True)
    if r.returncode:
        sys.exit("pandoc: " + r.stderr[-800:])
    return re.sub(r"<style>.*?</style>", "", r.stdout, flags=re.S)      # pandoc's own defaults out: the stylesheet decides


def norm(s: str) -> str:
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"(?m)^## Source:.*$", " ", s)
    s = re.sub(r"\*\*\[[^\]]*\]\*\*", " ", s)                     # **[Vayigash.1.9]** (sources/md)
    s = re.sub(r"\[/?[a-z]+(?:_[a-z0-9*_]+)?\]", "", s)             # [cup] [/cup] [ftnref_12_3] (chabadlibrary)
    s = re.sub(r"<sup>.*?</sup>", "", s, flags=re.S)                # a footnote's number (chabadlibrary, Word pages)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"SEQ tum \d+", " ", s)                             # a Word page field (chabadlibrary, תורת מנחם)
    s = html.unescape(s).replace("\u00ad", "")                    # entities; soft hyphens
    s = re.sub(r"\s+([,.:;])", r"\1", s)                          # the space a removed footnote number leaves
    return re.sub(r"\s+", " ", s).strip()


def check_quotes(body: str, lang: str = "he") -> list[str]:
    """Every quotation, word for word, in a file the handout names (`[...]{.src from="..."}`).

    A translation (lang en, fr) is checked by the originals it rests on: the Hebrew printed beside a
    translated passage (`[...]{.he}`) and the Hebrew a translated phrase carries unprinted
    (`[“...”]{he="..."}`). In both, gershayim and geresh are written ״ and ׳ (smart quotes would turn " into ”)."""
    files = sorted(set(re.findall(r'\{\.src from="([^"]+)"\}', body)))
    if not files:
        return []                       # a handout that names no files (footnotes only) is not checked here
    texts = [norm((ROOT / f).read_text(encoding="utf-8")) for f in files]
    quotes = []
    if lang != "he":
        quotes += [q.replace("\\\n", " ") for q in re.findall(r"\[([^\[\]]+)\]\{[^}]*\.he\b[^}]*\}", body)]
        quotes += re.findall(r'\bhe="([^"]+)"', body)
        quotes = [q.replace("״", '"').replace("׳", "'") for q in quotes]   # gershayim and geresh, as the sources type them
    else:
        for block in re.findall(r"(?m)(?:^> .*\n?)+", body):
            q = re.sub(r"(?m)^> ?", "", block)
            q = re.sub(r"\[[^\[\]]*\]\{\.src[^}]*\}", "", q)
            quotes.append(q)
        quotes += [q.replace("\\\n", " ") for q in re.findall(r"“([^”]+)”", body)]   # a line broken by hand (\)
    missing = []
    for q in quotes:
        for piece in re.split(r"\s*(?:\.\.\.|…)\s*", norm(q)):
            if piece and not any(piece in t for t in texts):
                missing.append(piece)
    return missing


HEB_UNITS = ["", "א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט"]
HEB_TENS = ["", "י", "כ", "ל", "מ", "נ", "ס", "ע", "פ", "צ"]
HEB_HUNDREDS = ["", "ק", "ר", "ש", "ת", "תק", "תר", "תש", "תת", "תתק"]


def hebrew_number(n: int) -> str:
    h, t, u = n // 100, n % 100 // 10, n % 10
    s = HEB_HUNDREDS[h] + ("טו" if t * 10 + u == 15 else "טז" if t * 10 + u == 16 else HEB_TENS[t] + HEB_UNITS[u])
    return s + "'" if len(s) == 1 else s[:-1] + '"' + s[-1]


def address(src: dict, works: dict) -> str:
    """A lexicon source as a reader cites it: 'תורה אור, ויגש א, פסקה 9'; 'מאמרים מלוקטים …, עמ' 207'."""
    w = works[src["work"]]
    ref = str(src.get("ref", ""))
    if w.get("address") == "page":
        page = ref.split(".")[0]
        m = re.fullmatch(r"(\d+)([ab])", page)
        return f"{w['title']}, " + (f'דף {hebrew_number(int(m[1]))} ע"{"א" if m[2] == "a" else "ב"}' if m else f"עמ' {page}")
    parts = ref.split(".")
    if len(parts) == 3 and parts[0].isascii() and parts[0][:1].isalpha():
        names = {}
        for f in (ROOT / "sources" / "md" / src["work"]).glob("*.md"):
            fm = yaml.safe_load(f.read_text(encoding="utf-8").split("---", 2)[1]) or {}
            if fm.get("part"):
                names[fm["part"]] = fm.get("part_title", fm["part"])
        return f"{w['title']}, {names.get(parts[0], parts[0])} {hebrew_number(int(parts[1])).rstrip(chr(39))}, פסקה {parts[2]}"
    return f"{w['title']} {ref}"


def glossary_md(items: list, title: str) -> tuple[str, list[str]]:
    """The lexicon entries named, as markdown; and the proofs not found again in sources/."""
    import importlib.util
    sys.path.insert(0, str(ROOT / "scripts"))
    spec = importlib.util.spec_from_file_location("lexicon", ROOT / "scripts" / "lexicon.py")
    lx = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lx)
    works = lx.S.catalog()
    out, errors = ["", "::: {.glossary}", "", f"## {title}", ""], []
    for it in items:
        slug, which = (it, None) if isinstance(it, str) else (it["slug"], it.get("senses"))
        f = ROOT / "knowledge" / "lexicon" / f"{slug}.yaml"
        if not f.exists():
            errors.append(f"{slug}: no such lexicon entry")
            continue
        e = yaml.safe_load(f.read_text(encoding="utf-8"))
        out += [f"### {e['term']}", ""]
        for n, sense in enumerate(e.get("senses") or [], 1):
            if which and n not in which:
                continue
            proofs = [r for r in sense.get("rests_on") or [] if isinstance(r, dict) and r.get("work") and r.get("quote")]
            if not proofs:
                errors.append(f"{slug} sense {n}: no proof")
            out += [" ".join(str(sense["meaning"]).split()), ""]
            for r in proofs:
                if not lx.locate(r):
                    errors.append(f"{slug} sense {n}: not found at {r['work']} {r.get('ref') or r.get('page')}: {r['quote']}")
                out += [f"[“{r['quote']}” — {address(r, works)}]{{.proof}}", ""]
    out += [":::", ""]
    return "\n".join(out), errors


def render(html: str, base: float, lang: str = "he", booklet: bool = False):
    from weasyprint import CSS as WCSS, HTML
    from weasyprint.text.fonts import FontConfiguration
    fc = FontConfiguration()            # without it the stylesheets' @font-face (templates/fonts/) is not loaded
    sheets = [CSS] + ([] if lang == "he" else [CSS_LATIN]) + ([CSS_BOOKLET] if booklet else [])
    sheets += [CSS_BOOKLET_LATIN] if booklet and lang != "he" else []
    doc = HTML(string=html, base_url=str(CSS.parent)).render(
        stylesheets=[WCSS(filename=str(f), font_config=fc) for f in sheets]
        + [WCSS(string=f"body {{ font-size: {base}pt; }}", font_config=fc)], font_config=fc)
    return doc


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    md = Path(argv[0])
    text = md.read_text(encoding="utf-8")
    meta = yaml.safe_load(text.split("---", 2)[1]) if text.startswith("---") else {}
    lang = meta.get("lang", "he")
    body = text.split("---", 2)[2] if text.startswith("---") else text
    missing = check_quotes(body, lang)
    if missing:
        print("quotation not found in the files it names:\n  " + "\n  ".join(missing))
        return 1
    if meta.get("open_abbreviations"):
        import importlib.util
        spec = importlib.util.spec_from_file_location("build_biur", ROOT / "scripts" / "build-biur.py")
        bb = importlib.util.module_from_spec(spec)
        sys.path.insert(0, str(ROOT / "scripts"))
        spec.loader.exec_module(bb)
        try:
            lines, n_open = bb.open_abbreviations(body.split("\n"), md.parent / meta["open_abbreviations"])
        except bb.BuildError as e:
            print(e)
            return 1
        text = text[: len(text) - len(body)] + "\n".join(lines)
        print(f"{n_open} abbreviation(s) printed in full words")
    if meta.get("glossary"):
        gmd, gerr = glossary_md(meta["glossary"], meta.get("glossary_title", "מילון המונחים"))
        if gerr:
            print("glossary:\n  " + "\n  ".join(gerr))
            return 1
        text += gmd
        print(f"glossary: {len(meta['glossary'])} term(s), every proof found again in sources/")
    html = html_of(text, lang)
    target = meta.get("pages")
    booklet = meta.get("size") == "A5"
    fold = bool(meta.get("fold"))
    if booklet:
        sizes = [12.5 - 0.25 * i for i in range(9)]
    else:
        sizes = [14.0 - 0.25 * i for i in range(17)] if target else [12.0]
    chosen = None
    for base in sizes:
        doc = render(html, base, lang, booklet)
        if not target or (len(doc.pages) == target if fold else len(doc.pages) <= target):
            chosen = (base, doc)
            break
    if chosen is None:
        print(f"does not fit in {target} pages even at {sizes[-1]}pt: shorten it")
        chosen = (sizes[-1], render(html, sizes[-1], lang, booklet))
    base, doc = chosen
    out = ROOT / "output" / "handouts" / f"{md.stem}.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.write_pdf(out)
    print(f"wrote {out.relative_to(ROOT)}: {len(doc.pages)} page(s) at {base}pt")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
