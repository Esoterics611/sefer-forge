#!/usr/bin/env python3
"""A קיצור: one work brought down to a short folded booklet, in the work's own words, its figures drawn by
code, every page pointing to its place in the full edition. Set on 2026-12-14 with חיי העולם הבא (discourse
009): "a condensed summary ... under 20 pages, capture the coolest parts, bring out the main points ... no AI
slop, don't introduce your words, you are the editor, and direct to the details in the big book. Use many
graphics ... a nice first page with the warning to keep the kedusha of the pamphlet ... and the entire
pamphlet also in English."

    python scripts/build-kitzur.py <file.md> [--check] [--png]
        → output/kitzur/<name>.pdf   (A5, Chrome; --png: every page as an image beside it, to look at)

The source (front matter: lang, work, name, edition, cover, back; then the pages):

    ## heading                 a new page (`## heading {.cont}`: no new page)
    @ed 340-342                where the page is in the full edition (its printed page numbers)
    > the work's words {1.34}  a quotation, checked against the work at that paragraph (several lines join;
                               … between pieces; [an insertion] is not checked). English: the address only.
    “words”{1.19}              the same, inside a sentence
    @fig name key=value ...    a figure of scripts/kitzur-figures.py; a following line `^ caption`
    @acrostic 1.6-1.17         the first letters of a poem's lines, as the work sets them
    @readings                  the readings of 1.203 (computed; English: their glosses from `readings:`)
    ⟨12 × 26 = 312⟩            a reckoning, set left to right; every side that can be computed is computed,
                               and the build stops if they differ
    > … {pardes 21.16.1}       another work, by a key of the front matter's `works:` (key: {work, cite, chapters})
    ::: {.calc} / {.row}       a box of reckonings / two columns

Front matter for a booklet that rests on more than one text: `nusach:` a file of the work's text to quote in
place of the typed copy ("[1.N] …" a line), `works:` as above, `edition:` the words before @ed's pages.

The English file (`<name>-en.md`, `base:` the Hebrew) must have the Hebrew's pages, figures, pointers and
addresses in the same order (checked), so the two editions stay one booklet.
"""
from __future__ import annotations

import html
import importlib.util
import re
import shlex
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import sourcelib as S  # noqa: E402
from namelib import gematria  # noqa: E402

_spec = importlib.util.spec_from_file_location("kf", ROOT / "scripts" / "kitzur-figures.py")
KF = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(KF)

OUT = ROOT / "output" / "kitzur"
PROBLEMS: list[str] = []
WORK = "chayei-haolam-haba"
ADDR = r"(?:[a-z]+ [^{}]+|1\.\d+(?:-1\.\d+)?)"            # 1.N of the work, or `key address` of another
NUSACH: dict[str, str] = {}                               # `nusach:`: the work's text from this file
WORKS: dict[str, dict] = {}                               # `works:`


# --- checking -----------------------------------------------------------------------------------------

def span(addr: str) -> list[str]:
    a, _, b = addr.partition("-")
    keys = list(S.paragraphs(WORK))
    if a not in keys or (b and b not in keys):
        raise KeyError(addr)
    return keys[keys.index(a):keys.index(b) + 1] if b else [a]


def check(addr: str, quote: str, where: str) -> None:
    """Every piece of a quotation (pieces split at …) must stand in the work at its address."""
    try:
        if " " in addr:
            key, ref = addr.split(" ", 1)
            text = S.text(WORKS[key]["work"], ref)
        elif NUSACH:
            text = " ".join(NUSACH[k] for k in span(addr))
        else:
            text = " ".join(S.text(WORK, k) for k in span(addr))
    except (KeyError, ValueError):
        PROBLEMS.append(f"{where}: no paragraph {addr}")
        return
    for piece in re.split(r"…|\.\.\.", quote):
        piece = re.sub(r"\[[^\]]*\]", " ", piece).replace("**", "")
        if not S.letters(piece)[0].split():
            continue
        if S.locate(text, piece) is None:
            PROBLEMS.append(f"{where}: not at {addr}: {piece.strip()[:90]}")


def value(side: str) -> int | float | None:
    """A side of a reckoning: Hebrew words → their gematria; numbers and signs → their value; else unknown."""
    s = side.strip()
    if re.search(r"[A-Za-z]", s):
        return None
    if re.search(r"[א-ת]", s) and not re.search(r"\d", s):
        return gematria(re.sub(r"[^א-ת]", "", s))
    e = s.replace("²", "**2").replace("×", "*").replace("÷", "/").replace("−", "-")
    if re.fullmatch(r"[\d\s+*/().\-]+", e):
        try:
            return eval(e, {"__builtins__": {}})          # digits and signs only (checked above)
        except Exception:
            return None
    return None


def check_eq(s: str, where: str) -> None:
    vals = [v for v in (value(x) for x in s.split("=")) if v is not None]
    if len(set(vals)) > 1:
        PROBLEMS.append(f"{where}: the reckoning does not hold: {s} → {vals}")


# --- the source -----------------------------------------------------------------------------------------

def read(md: Path) -> tuple[dict, str]:
    t = md.read_text(encoding="utf-8")
    m = re.match(r"\A---\n(.*?)\n---\n", t, re.S)
    return (yaml.safe_load(m.group(1)), t[m.end():]) if m else ({}, t)


def hebnum(n: int) -> str:
    out = ""
    for v, c in ((400, "ת"), (300, "ש"), (200, "ר"), (100, "ק"), (90, "צ"), (80, "פ"), (70, "ע"), (60, "ס"), (50, "נ"),
                 (40, "מ"), (30, "ל"), (20, "כ"), (10, "י"), (9, "ט"), (8, "ח"), (7, "ז"), (6, "ו"), (5, "ה"), (4, "ד"),
                 (3, "ג"), (2, "ב"), (1, "א")):
        while n >= v:
            out, n = out + c, n - v
    out = out.replace("יה", "טו").replace("יו", "טז")
    return out + "'" if len(out) == 1 else out[:-1] + '"' + out[-1]


def cite(addr: str, lang: str) -> str:
    if " " in addr:
        key, ref = addr.split(" ", 1)
        w = WORKS[key]
        if w.get("chapters"):
            a, b = ref.split(".")[:2]
            if lang == "en":
                return f"{w['cite']} {a}:{b}"
            return f"{w['cite']} {hebnum(int(a))}, {hebnum(int(b))}"
        return w["cite"]
    n = "-".join(a.split(".")[1] for a in addr.split("-"))
    return f"פסקה {n}" if lang == "he" else f"§{n}"


HEB_RUN = re.compile(r"[א-ת][א-ת\"'״׳]*(?:[ \u05be][א-ת][א-ת\"'״׳]*)*")
QUOTE_END = re.compile(r"\s*\{(" + ADDR + r")\}\s*$")
INLINE = re.compile(r"“([^”]+)”\{(" + ADDR + r")\}")
EQ = re.compile(r"⟨([^⟩]+)⟩")


def skeleton(body: str) -> list[str]:
    """What the two languages must share, in order: pages, pointers, figures, addresses."""
    out = []
    for line in body.splitlines():
        if line.startswith("## "):
            out.append("page")
        elif line.startswith("@fig "):                  # its name and what it computes; size and labels are free
            parts = shlex.split(line[5:])
            out.append(" ".join(["@fig", parts[0]] + sorted(p for p in parts[1:] if p.split("=")[0] not in ("w", "la", "lb", "glosses"))))
        elif line.startswith("@"):
            out.append(line.strip())
        for m in re.finditer(r"\{(" + ADDR + r")\}", line):
            out.append(m.group(1))
    return out


def prepare(body: str, lang: str, meta: dict, where: str) -> tuple[str, dict[str, str]]:
    """The markdown with its quotations checked and its directives set aside as placeholders."""
    lines, out, slots = body.splitlines(), [], {}
    i, page = 0, ""

    def slot(htm: str) -> str:
        k = f"ZZSLOT{len(slots)}ZZ"
        slots[k] = htm
        return k

    def inline(s: str) -> str:
        def q(m):
            if lang == "he":
                check(m.group(2), m.group(1), f"{where} [{page}]")
            return f"“{m.group(1)}” [({cite(m.group(2), lang)})]{{.cite}}"

        def e(m):
            check_eq(m.group(1), f"{where} [{page}]")
            return f'[{m.group(1)}]{{.eq dir="ltr"}}'
        s = EQ.sub(e, INLINE.sub(q, s))
        if lang != "he":                                  # each Hebrew run isolated, so English punctuation and
            s = HEB_RUN.sub(lambda m: f"<bdi>{m.group(0)}</bdi>", s)   # the paragraph marks keep their places
        return s

    while i < len(lines):
        ln = lines[i]
        if ln.startswith("## "):
            page = ln[3:].split("{")[0].strip()
            out.append(ln)
        elif ln.startswith("@ed "):
            pages = ln[4:].strip().replace("-", "–")
            label = ("בהרחבה", meta.get("edition", "חכמת הצירוף, עמ' ")) if lang == "he" else ("Full edition", meta.get("edition", "pp. "))
            if "–" not in pages and "," not in pages and lang == "en":
                label = (label[0], re.sub(r"pp\. $", "p. ", label[1]))
            out.append(slot(f'<p class="ed"><span class="edk">{label[0]}</span> {label[1]}'
                            f'<span dir="ltr">{pages}</span></p>'))
        elif ln.startswith("@fig "):
            parts = shlex.split(ln[5:])
            name, args = parts[0], dict(a.split("=", 1) for a in parts[1:])
            args = {k: int(v) if v.isdigit() else v for k, v in args.items()}
            width = args.pop("w", None)
            cap = ""
            if i + 1 < len(lines) and lines[i + 1].startswith("^ "):
                i += 1
                cap = lines[i][2:].strip()
            try:
                svg = KF.figure(name, lang, **args)
            except AssertionError as err:
                PROBLEMS.append(f"{where} [{page}]: figure {name} does not hold: {err}")
                svg = ""
            if width is None:                             # a figure drawn on 600 units keeps its scale
                vb = re.search(r'viewBox="0 0 ([\d.]+)', svg)
                width = min(100, round(float(vb.group(1)) / 6)) if vb else 100
            capt = ""
            if cap:
                capt = html.escape(cap)
                capt = re.sub(r"⟨([^⟩]+)⟩", lambda m: (check_eq(m.group(1), f"{where} [{page}]"),
                              f'<span class="eq" dir="ltr">{m.group(1)}</span>')[1], capt)
                capt = f"<figcaption>{capt}</figcaption>"
            out.append(slot(f'<figure class="fig fig-{name}" style="width:{width}%">{svg}{capt}</figure>'))
        elif ln.startswith("@acrostic "):
            out.append(slot(acrostic(ln.split()[1], lang)))
        elif ln.strip() == "@readings":
            cap = ""
            if i + 1 < len(lines) and lines[i + 1].startswith("^ "):
                i += 1
                cap = f'<p class="rcap">{html.escape(lines[i][2:].strip())}</p>'
            out.append(slot(readings(lang, meta.get("readings", []), where) + cap))
        elif ln.startswith("> "):
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i][1:].strip())
                i += 1
            i -= 1
            text = " ".join(block)
            m = QUOTE_END.search(text)
            if not m:
                PROBLEMS.append(f"{where} [{page}]: a quotation without its address: {text[:60]}")
                out.append(text)
            else:
                addr, text = m.group(1), text[:m.start()]
                if lang == "he":
                    check(addr, text, f"{where} [{page}]")
                out += ["::: {.src}", f"{inline(text)} [({cite(addr, lang)})]{{.cite}}", ":::"]
        else:
            out.append(inline(ln))
        i += 1
    return "\n".join(out) + "\n", slots


def acrostic(rng: str, lang: str) -> str:
    """The first letter of each line of a poem, large, with the line's first word under it."""
    cells = []
    for k in span(rng):
        t = S.text(WORK, k).strip()
        first = t.split()[0]
        cells.append(f'<span class="ac"><b>{html.escape(first[0])}</b><i>{html.escape(first)}</i></span>')
    return f'<div class="acrostic" dir="rtl">{"".join(cells)}</div>'


def readings(lang: str, glosses: list[str], where: str) -> str:
    found = KF.readings()
    if len(found) != 15 or found[0] != "מימינו אש דת למו":
        PROBLEMS.append(f"{where}: the readings of 1.203 are not the fifteen expected: {found}")
    if lang == "en" and len(glosses) != len(found):
        PROBLEMS.append(f"{where}: {len(found)} readings, {len(glosses)} glosses")
    cells = []
    for n, r in enumerate(found):
        g = f'<i>{html.escape(glosses[n])}</i>' if lang == "en" and n < len(glosses) else ""
        cells.append(f'<span class="rd{" verse" if n == 0 else ""}"><b>{html.escape(r)}</b>{g}</span>')
    return f'<div class="readings">{"".join(cells)}</div>'


# --- cover and back -------------------------------------------------------------------------------------

def quote_html(q: dict, lang: str, where: str, cls: str = "cq") -> str:
    if lang == "he":
        check(q["at"], q["text"], where)
    breaks = q.get("breaks", [])
    t = html.escape(q["text"])
    for b in breaks:
        t = t.replace(html.escape(b), "<br>" + html.escape(b), 1)
    src = q.get("source", "")
    return (f'<div class="{cls}"><p>{t}</p>'
            + (f'<p class="qs">{html.escape(src)}</p>' if src else "") + "</div>")


def cover(c: dict, lang: str, where: str) -> str:
    fig = KF.figure(c["figure"], lang) if c.get("figure") else ""
    if c.get("sub_at") and lang == "he":
        check(c["sub_at"], c["subheading"], where + " [cover]")
    return (f'<section class="cover"><div class="ctop"><span class="bsd">{html.escape(c.get("top", ""))}</span></div>'
            f'<div class="chead"><h1>{html.escape(c["headline"])}</h1>'
            f'<p class="sub">{html.escape(c["subheading"])}</p>'
            f'<p class="byline">{html.escape(c.get("byline", ""))}</p></div>'
            f'<figure class="cfig">{fig}'
            + (f'<figcaption>{html.escape(c["caption"])}</figcaption>' if c.get("caption") else "") + "</figure>"
            + (quote_html(c["quote"], lang, where + " [cover]") if c.get("quote") else "")
            + "".join(f'<p class="cline">{html.escape(x)}</p>' for x in c.get("lines", []))
            + f'<p class="kedusha">{html.escape(c["footer"])}</p></section>')


def back(b: dict, lang: str, where: str) -> str:
    w = where + " [back]"
    parts = ['<section class="back">']
    if b.get("lead"):
        parts.append(quote_html(b["lead"], lang, w, "lead"))
    if b.get("list"):
        L = b["list"]
        if lang == "he":
            for it in L["items"]:
                check(L["at"], it, w)
        parts.append(f'<div class="gains"><p class="gt">{html.escape(L["title"])}</p><ul>'
                     + "".join(f"<li>{html.escape(x)}</li>" for x in L["items"]) + "</ul>"
                     + f'<p class="qs">{html.escape(L["source"])}</p></div>')
    for q in b.get("quotes", []):
        parts.append(quote_html(q, lang, w, "bq"))
    if b.get("headline"):
        parts.append(quote_html(b["headline"], lang, w, "bhead"))
    qr = (ROOT / "templates" / b["qr"]).read_text(encoding="utf-8") if b.get("qr") else ""
    parts.append(f'<div class="foot"><div class="qr">{qr}</div><div class="brand">'
                 f'<p class="qrcap">{html.escape(b.get("qrcap", ""))}</p>'
                 f'<p class="bn">{html.escape(b.get("brand", ""))}</p>'
                 f'<p class="tg">{html.escape(b.get("tagline", ""))}</p></div></div></section>')
    return "".join(parts)


# --- the build --------------------------------------------------------------------------------------------

def build(md: Path, png: bool = False) -> Path:
    meta, body = read(md)
    lang = meta.get("lang", "he")
    where = md.name
    NUSACH.clear()
    WORKS.clear()
    WORKS.update(meta.get("works") or {})
    if meta.get("nusach"):
        for ln in (md.parent / meta["nusach"]).read_text(encoding="utf-8").splitlines():
            m = re.match(r"\[(1\.\d+)\] (.*)", ln)
            if m:
                NUSACH[m.group(1)] = m.group(2)
    if meta.get("base"):
        bmeta, bbody = read((md.parent / meta["base"]).resolve())
        a, b = skeleton(bbody), skeleton(body)
        if a != b:
            for n, (x, y) in enumerate(zip(a, b)):
                if x != y:
                    PROBLEMS.append(f"{where}: differs from {meta['base']} at item {n}: {x!r} ≠ {y!r}")
                    break
            else:
                PROBLEMS.append(f"{where}: {len(b)} items, {meta['base']} {len(a)}")
        for part in ("cover", "back"):                    # the same addresses on the outside too
            ad = lambda d: re.findall(r"'at': '([\d.\-]+)'", str(d))  # noqa: E731
            if ad(bmeta.get(part)) != ad(meta.get(part)):
                PROBLEMS.append(f"{where}: the {part}'s addresses differ from {meta['base']}")
    src, slots = prepare(body, lang, meta, where)
    htm = subprocess.run(["pandoc", "-f", "markdown-smart", "-t", "html5", "--wrap=none"], input=src,
                         capture_output=True, text=True, check=True).stdout
    for k, v in slots.items():
        htm = htm.replace(f"<p>{k}</p>", v).replace(k, v)
    css = "kitzur.css"
    doc = (f'<!DOCTYPE html><html lang="{lang}" dir="{"rtl" if lang == "he" else "ltr"}"><head><meta charset="utf-8">'
           f'<title>{html.escape(meta["title"])}</title><link rel="stylesheet" href="../../../templates/{css}">'
           f'</head><body>{cover(meta["cover"], lang, where)}<main>{htm}</main>{back(meta["back"], lang, where)}'
           f'</body></html>')
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    name = meta["name"]
    h = OUT / "html" / f"{name}.html"
    h.write_text(doc, encoding="utf-8")
    pdf = OUT / f"{name}.pdf"
    chrome = next(c for c in ("google-chrome", "chromium", "chromium-browser")
                  if subprocess.run(["which", c], capture_output=True).returncode == 0)
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox",
                    "--allow-file-access-from-files", f"--print-to-pdf={pdf.resolve()}", str(h.resolve())],
                   check=True, capture_output=True)
    report(pdf, body, png)
    return pdf


def report(pdf: Path, body: str, png: bool) -> None:
    """Where each page of the source fell in the print, and the pages that overflowed."""
    import pymupdf
    doc = pymupdf.open(pdf)
    heads = [re.sub(r"\s*\{.*\}\s*$", "", h).strip() for h in re.findall(r"^## (.+)$", body, re.M)]
    print(f"{pdf.relative_to(ROOT)}: {doc.page_count} pages")
    starts = {}
    for n, page in enumerate(doc):
        t = re.sub(r"\s+", " ", page.get_text())
        for h in heads:
            if h not in starts and re.sub(r"\s+", " ", h)[:24] in t:
                starts[h] = n + 1
    for h in heads:
        print(f"  {starts.get(h, '?'):>3}  {h}")
    if doc.page_count % 4:
        print(f"  (not a multiple of four: {doc.page_count})")
    if png:
        d = pdf.with_suffix("")
        d.mkdir(exist_ok=True)
        for stale in d.glob("p*.png"):                     # no page left over from a longer build
            stale.unlink()
        for n, page in enumerate(doc):
            page.get_pixmap(dpi=110).save(d / f"p{n + 1:02d}.png")


def main(argv: list[str]) -> int:
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    for f in files:
        pdf = build(f.resolve(), png="--png" in argv)
    if PROBLEMS:
        print("Problems:")
        for p in dict.fromkeys(PROBLEMS):
            print("  " + p)
        return 1
    print("every quotation found at its address, every reckoning holds")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
