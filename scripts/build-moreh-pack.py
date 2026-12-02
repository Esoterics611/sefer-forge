#!/usr/bin/env python3
"""The working edition of R. Abraham Abulafia's three commentaries on the Guide of the Perplexed,
secret by secret: for each of the 36 secrets of the Guide as he counts them, the Guide's
passages, the words the commentaries take up marked (with the sigla of the commentaries that
take them up), then each commentary (ספר הגאולה 1273, חיי הנפש 1279, סתרי תורה 1280) cut into
pieces, each with an English note and links to the Guide paragraphs it explains; the key terms
(the Guide's sense, Abulafia's reading); numbers and letters, each claim computed; the three
together. Before the secrets: the map of all 36 and the Guide chapter by chapter.

Usage:
    python scripts/build-moreh-pack.py discourses/009-abulafia-moreh          # md + PDF
    python scripts/build-moreh-pack.py <discourse> --check                    # checks only
    python scripts/build-moreh-pack.py <discourse> --png                      # also page images

Reads <discourse>/secrets.yaml (the 36 secrets, the chapters each commentary lists) and
<discourse>/moreh-pack.yaml (the secrets worked so far). In moreh-pack.yaml, each worked secret:

  id        "1.1" (as in secrets.yaml)
  lead      English: the secret in brief
  range     per work (G, C, S), the stretch the secret occupies: {at, to, from, until}; every word
            of it must be printed in one piece or another (the build fails otherwise)
  guide     the Guide's passages: {at: "Part 1.1.5", from, until, marks: [{t: phrase, by: GCS}],
            en: false to leave out Friedlander's English}
  pieces    per work, in order: {at, to, from, until, guide: [addresses], marks: [phrases quoted
            from the Guide], terms: [words set in bold], en: English note}
  terms     {he, en, guide, abulafia}: the key terms
  numbers   {say, eq: [expressions equal in gematria]} or {say, letters: [two expressions with
            the same letters]}: each claim computed; a claim that does not hold fails the build
  together  English: the three commentaries compared on this secret

Addresses: Gross's edition by its OCR line, as corrected (L90224; sources/abulafia/gross/); ספר
הגאולה by page.line (7.3; sources/abulafia/geulah/); the Guide by Sefaria's address (Part 1.1.5).
`from` / `until` are words of the first / last paragraph or line (loose match: letters only)
where the piece starts / before which it ends.

Writes <discourse>/moreh-pack.md and output/reading/<discourse>.pdf (HTML in
output/reading/html/). Rendering: Chrome headless, templates/moreh-pack.css. Proof:
python scripts/proof-pdf.py output/reading/<discourse>.pdf --profile moreh.
"""
from __future__ import annotations

import html
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sourcelib as S  # noqa: E402

ROOT = S.ROOT
OUT = ROOT / "output" / "reading"


def _load(name: str, file: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


G = _load("abulafia_gross", "abulafia-gross.py")
R = _load("build_references", "build-references.py")

WORKS = {
    "G": {"id": "sefer-hageulah", "he": "ספר הגאולה", "en": "Sefer HaGeulah", "year": "1273", "sig": "G"},
    "C": {"id": "chayei-hanefesh", "he": "חיי הנפש", "en": "Chayei HaNefesh", "year": "1279", "sig": "C"},
    "S": {"id": "sitrei-torah", "he": "סתרי תורה", "en": "Sitrei Torah", "year": "1280", "sig": "S"},
}
ORDER = "GCS"
ROMAN = {"1": "I", "2": "II", "3": "III"}
GEM = {**{c: v for c, v in zip("אבגדהוזחטיכלמנסעפצקרשת",
                                 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400])},
       "ך": 20, "ם": 40, "ן": 50, "ף": 80, "ץ": 90}
FINAL = str.maketrans("ךםןףץ", "כמנפצ")
HEB_W = r"[\u05d0-\u05ea\u05b0-\u05c7]+(?:[\"'׳״][\u05d0-\u05ea]+)*['׳]?"
HEB_RUN = re.compile(HEB_W + r"(?:[\s\-־]+" + HEB_W + r")*")
# Friedländer's transliteration marks letters with dots the house fonts lack: printed plain.
PLAIN = str.maketrans("ḤḥẒẓṬṭḲḳḄḅḍṃŝ", "HhZzTtKkBbdms")


def heb_num(n: int) -> str:
    ones, tens, hund = ["", *"אבגדהוזחט"], ["", *"יכלמנסעפצ"], ["", *"קרשת"]
    s = "ת" * (n // 400)
    n %= 400
    s += hund[n // 100]
    t, o = (n % 100) // 10, n % 10
    s += "טו" if (t, o) == (1, 5) else "טז" if (t, o) == (1, 6) else tens[t] + ones[o]
    return s


def mixed(text: str) -> str:
    """English with Hebrew in it: each Hebrew run isolated right to left; *x* italic."""
    out, last = [], 0
    for m in HEB_RUN.finditer(text):
        heb = re.sub(r'(?<=[\u05d0-\u05ea])"(?=[\u05d0-\u05ea])', "״", m.group(0))   # gershayim, a strong RTL mark
        heb = re.sub(r"(?<=[\u05d0-\u05ea])'", "׳", heb)                                  # geresh
        out += [html.escape(text[last:m.start()]), f'<bdi dir="rtl">{html.escape(heb)}</bdi>']
        last = m.end()
    out.append(html.escape(text[last:]))
    return re.sub(r"\*([^*]+)\*", r"<i>\1</i>", "".join(out))


def paras(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]


# --- the Guide's chapter numbers --------------------------------------------------------

def std_ref(ref: str, work: str) -> str:
    """A chapter as a commentary lists it ("I:30") in the standard count. Abulafia's Part I has
    75 chapters ('אונקלוס הגר', standard I:27, is part of his I:26): in חיי הנפש and סתרי תורה his
    I:N for N > 26 is standard I:N+1. ספר הגאולה uses the standard count."""
    m = re.fullmatch(r"(I{1,3}):(\d+)", ref)
    if not m:
        return ref.replace(":p", " premise ")
    part, n = m.group(1), int(m.group(2))
    if work in ("S", "C") and part == "I" and n > 26:
        n += 1
    return f"{part}:{n}"


def guide_label(addr: str) -> str:
    """'Part 1.1.5' → 'I:1 ¶5'; 'Part 2.Introduction.3' → 'II intro ¶3'."""
    m = re.fullmatch(r"Part (\d)\.(\d+)\.(\d+)", addr)
    if m:
        return f"{ROMAN[m.group(1)]}:{m.group(2)} ¶{m.group(3)}"
    m = re.fullmatch(r"Part (\d)\.Introduction\.(\d+)", addr)
    if m:
        return f"{ROMAN[m.group(1)]} intro ¶{m.group(2)}"
    return addr


def guide_he_label(addr: str) -> str:
    m = re.fullmatch(r"Part (\d)\.(\d+)\.(\d+)", addr)
    if m:
        return f"חלק {heb_num(int(m.group(1)))}' פרק {heb_num(int(m.group(2)))}"
    return addr


def anchor(addr: str) -> str:
    return "g-" + re.sub(r"[^A-Za-z0-9]+", "-", addr)


# --- texts -------------------------------------------------------------------------------

_rows_cache: dict[str, list[tuple[str, str]]] = {}


def rows(work: str) -> list[tuple[str, str]]:
    """[(address, text)] of a commentary in order: Gross's works as corrected, ספר הגאולה by line."""
    if work in _rows_cache:
        return _rows_cache[work]
    if work == "G":
        data = S.load("sefer-hageulah")["text"]
        out = [(f"{p}.{i}", line) for p, lines in data.items() for i, line in enumerate(lines, 1)]
    else:
        lo, hi = next((lo, hi) for lo, hi, wid, _ in G.ranges() if wid == WORKS[work]["id"])
        out = G.stream(lo, hi)
    _rows_cache[work] = out
    return out


def span(work: str, at: str, to: str | None, frm: str | None, until: str | None) -> tuple[str, list[str]]:
    """The text from `at` through `to`, started at `from` and ended before `until`."""
    rs = rows(work)
    idx = {a: i for i, (a, _) in enumerate(rs)}
    if at not in idx:
        raise KeyError(f"{work}: no {at} (is it a paragraph's first line, as corrected?)")
    j = idx[to] if to else idx[at]
    chunk = rs[idx[at]:j + 1]
    text = " ".join(t for _, t in chunk)
    if frm:
        loc = S.locate(text, frm)
        if not loc:
            raise ValueError(f"{work} {at}: 'from' not found: {frm}")
        text = text[loc[0]:]
    if until:
        loc = S.locate(text, until, 1)
        if not loc:
            raise ValueError(f"{work} {at}-{to}: 'until' not found: {until}")
        text = text[:loc[0]]
    return text.strip(), [a for a, _ in chunk]


def letters_only(s: str) -> str:
    return " ".join(re.sub(r"[^א-ת]", "", w).translate(FINAL) for w in s.split() if re.search(r"[א-ת]", w))


def guide_text(addr: str, frm: str | None = None, until: str | None = None) -> tuple[str, bool, bool]:
    t = S.text("moreh-nevuchim", addr)
    cut_a = cut_b = False
    if frm:
        loc = S.locate(t, frm)
        if not loc:
            raise ValueError(f"{addr}: 'from' not found: {frm}")
        t, cut_a = t[loc[0]:], loc[0] > 0
    if until:
        loc = S.locate(t, until, 1)
        if not loc:
            raise ValueError(f"{addr}: 'until' not found: {until}")
        t, cut_b = t[:loc[0]].rstrip(" –,;"), True
    return t, cut_a, cut_b


def marked(text: str, marks: list[tuple[str, str]], bold: list[str] = ()) -> str:
    """Hebrew text with phrases marked (each with its sigla) and terms in bold; escaped."""
    spans: list[tuple[int, int, str, str]] = []
    for phrase, sig in marks:
        loc = S.locate(text, phrase)
        if loc:
            spans.append((loc[0], loc[1], "mark", sig))
    for term in bold:
        pos = 0
        while True:
            loc = S.locate(text, term, pos)
            if not loc:
                break
            if not any(a < loc[1] and loc[0] < b for a, b, _, _ in spans):
                spans.append((loc[0], loc[1], "b", ""))
            pos = loc[1]
    spans.sort()
    out, last = [], 0
    for a, b, kind, sig in spans:
        if a < last:
            continue
        out.append(html.escape(text[last:a]))
        inner = html.escape(text[a:b])
        if kind == "mark":
            out.append(f"<mark>{inner}</mark>" + (f'<sup class="sig">{sig}</sup>' if sig else ""))
        else:
            out.append(f"<b>{inner}</b>")
        last = b
    out.append(html.escape(text[last:]))
    return "".join(out)


def missing_marks(text: str, phrases: list[str]) -> list[str]:
    return [p for p in phrases if not S.locate(text, p)]


# --- numbers and letters -------------------------------------------------------------------

def gem(expr: str) -> int:
    return sum(GEM.get(c, 0) for c in expr)


def check_number(n: dict) -> tuple[str, bool]:
    if "eq" in n:
        vals = [(e, gem(e)) for e in n["eq"]]
        ok = len({v for _, v in vals}) == 1
        calc = " = ".join(f"{e} ({v})" for e, v in vals)
        return calc, ok
    if "letters" in n:
        a, b = n["letters"]
        la, lb = sorted(re.sub(r"[^א-ת]", "", a).translate(FINAL)), sorted(re.sub(r"[^א-ת]", "", b).translate(FINAL))
        return f"{a} = {b}", la == lb
    return "", True


# --- the plan ----------------------------------------------------------------------------

def load(folder: Path) -> tuple[dict, dict]:
    secrets = yaml.safe_load((folder / "secrets.yaml").read_text(encoding="utf-8"))
    pack = yaml.safe_load((folder / "moreh-pack.yaml").read_text(encoding="utf-8"))
    return secrets, pack


def check_secret(sec: dict, problems: list[str]) -> None:
    """Every word of each work's range is printed in one piece or another, in order."""
    sid = sec["id"]
    for w, rng in (sec.get("range") or {}).items():
        try:
            whole, _ = span(w, rng["at"], rng.get("to"), rng.get("from"), rng.get("until"))
        except (KeyError, ValueError) as e:
            problems.append(f"secret {sid} range {w}: {e}")
            continue
        got = []
        for p in sec.get("pieces", {}).get(w, []):
            try:
                t, _ = span(w, p["at"], p.get("to"), p.get("from"), p.get("until"))
            except (KeyError, ValueError) as e:
                problems.append(f"secret {sid} piece {w} {p.get('at')}: {e}")
                continue
            got.append(t)
        a, b = letters_only(whole), letters_only(" ".join(got))
        if a != b:
            aw, bw = a.split(), b.split()
            k = next((i for i, (x, y) in enumerate(zip(aw, bw)) if x != y), min(len(aw), len(bw)))
            problems.append(f"secret {sid} {WORKS[w]['en']}: the pieces do not print the stretch word for word "
                            f"(first difference at word {k}: range '{' '.join(aw[k:k + 6])}' / pieces "
                            f"'{' '.join(bw[k:k + 6])}')")
    for w, ps in sec.get("pieces", {}).items():
        for p in ps:
            try:
                t, _ = span(w, p["at"], p.get("to"), p.get("from"), p.get("until"))
            except (KeyError, ValueError):
                continue
            for m in missing_marks(t, p.get("marks", [])):
                problems.append(f"secret {sid} {w} {p['at']}: mark not found: {m}")
            for g in p.get("guide", []):
                try:
                    S.text("moreh-nevuchim", g)
                except KeyError:
                    problems.append(f"secret {sid} {w} {p['at']}: no Guide paragraph {g}")
    for g in sec.get("guide", []):
        try:
            t, _, _ = guide_text(g["at"], g.get("from"), g.get("until"))
        except (KeyError, ValueError) as e:
            problems.append(f"secret {sid} guide: {e}")
            continue
        for m in missing_marks(t, [x["t"] for x in g.get("marks", [])]):
            problems.append(f"secret {sid} guide {g['at']}: mark not found: {m}")
    for n in sec.get("numbers", []):
        calc, ok = check_number(n)
        if not ok:
            problems.append(f"secret {sid} numbers: does not hold: {calc}")


# --- rendering ---------------------------------------------------------------------------

def secret_meta(secrets: dict) -> dict[str, dict]:
    return {s["id"]: s for s in secrets["secrets"]}


def secret_title(sid: str, s: dict) -> tuple[str, str]:
    part, n = sid.split(".")
    return f"סוד {heb_num(int(n))}' · {s['he']}", f"Part {ROMAN[part]}, secret {n} · {s['en']}"


def map_html(secrets: dict, worked: set[str]) -> tuple[list[str], list[str]]:
    h = ['<section class="map" id="map"><h2>ל"ו סודות המורה</h2>',
         '<p class="msub en">The 36 secrets of the Guide as Abulafia counts them, and the chapters each commentary '
         'says a secret is known from (standard chapter numbers; ◆ = worked in this edition)</p>',
         '<table class="secrets"><thead><tr><th>#</th><th>סוד</th><th class="en">secret</th>'
         '<th class="en refs">Sitrei Torah</th><th class="en refs">Chayei HaNefesh</th></tr></thead><tbody>']
    md = ["## The 36 secrets", "", "| # | סוד | secret | Sitrei Torah | Chayei HaNefesh |", "|---|---|---|---|---|"]
    part_names = secrets["parts"]
    cur = None
    for s in secrets["secrets"]:
        part = s["id"].split(".")[0]
        if part != cur:
            pn = part_names[int(part)]
            h.append(f'<tr class="part"><td colspan="5">{pn["he"]} · סתרי תורה: {pn["st"]} · חיי הנפש: {pn["ch"]}</td></tr>')
            cur = part

        def refs(w: str) -> str:
            d = s.get({"S": "st", "C": "chn"}[w]) or {}
            chs = ", ".join(std_ref(c, w) for c in d.get("ch", []))
            also = d.get("also", "")
            return (chs + ("; " if chs and also else "") + also).strip()
        cls = ' class="worked"' if s["id"] in worked else ""
        link = f'<a href="#s{s["id"]}">{html.escape(s["he"])}</a>' if s["id"] in worked else html.escape(s["he"])
        h.append(f'<tr{cls}><td class="n en">{s["id"]}</td><td class="he">{link}</td><td class="en">{html.escape(s["en"])}</td>'
                 f'<td class="refs">{mixed(refs("S"))}</td><td class="refs">{mixed(refs("C"))}</td></tr>')
        md.append(f"| {s['id']} | {s['he']} | {s['en']} | {refs('S')} | {refs('C')} |")
    h.append("</tbody></table></section>")
    md.append("")

    # the Guide chapter by chapter
    by_ch: dict[str, dict[str, list[str]]] = {}
    for s in secrets["secrets"]:
        for w, key in (("S", "st"), ("C", "chn")):
            for c in (s.get(key) or {}).get("ch", []):
                by_ch.setdefault(std_ref(c, w), {}).setdefault(w, []).append(s["id"])
    for ch, pages in (secrets.get("geulah") or {}).items():
        by_ch.setdefault(ch, {}).setdefault("G", []).extend(f"p.{p + 1}" for p in pages)

    def key(c: str):
        m = re.fullmatch(r"(I{1,3}):(\d+)", c)
        if m:
            return (len(m.group(1)), int(m.group(2)), 0)
        m = re.fullmatch(r"(I{1,3}) premise (\d+)", c)
        return (len(m.group(1)), 0, int(m.group(2))) if m else (9, 0, 0)
    h += ['<section class="map" id="chapters"><h2>המורה פרק אחר פרק</h2>',
          '<p class="msub en">The Guide chapter by chapter: the secrets Sitrei Torah (S) and Chayei HaNefesh (C) '
          'draw from each chapter, and the pages of Sefer HaGeulah (G) that quote it</p><div class="cols2">',
          '<table class="chapters en"><thead><tr><th>chapter</th><th>S</th><th>C</th><th>G</th></tr></thead><tbody>']
    md += ["## The Guide chapter by chapter", "", "| chapter | S | C | G |", "|---|---|---|---|"]
    for ch in sorted(by_ch, key=key):
        d = by_ch[ch]
        cells = [", ".join(dict.fromkeys(d.get(w, []))) for w in "SCG"]
        h.append(f'<tr><td class="ch">{ch}</td>' + "".join(f'<td class="refs">{c}</td>' for c in cells) + "</tr>")
        md.append(f"| {ch} | " + " | ".join(cells) + " |")
    h.append("</tbody></table></div></section>")
    md.append("")
    return h, md


def lists_html(sid: str, s: dict, sec: dict) -> list[str]:
    h = ['<table class="lists">']
    for w, key in (("G", None), ("C", "chn"), ("S", "st")):
        if w == "G":
            chs = sec.get("geulah_chapters", [])
            where = sec.get("range", {}).get("G", {})
            text = ", ".join(chs)
            at = f' · <span class="en">{where.get("at", "")}–{where.get("to", "")}</span>' if where else ""
        else:
            d = s.get(key) or {}
            chs = [std_ref(c, w) for c in d.get("ch", [])]
            text = ", ".join(chs) + (("; " + d["also"]) if d.get("also") else "")
            at = f' · <span class="en">{d.get("at", "")}</span>'
        h.append(f'<tr><td class="w">{WORKS[w]["he"]}{at}</td><td class="refs">{mixed(text)}</td></tr>')
    h.append("</table>")
    return h


def render(folder: Path, secrets: dict, pack: dict, pages: dict | None) -> tuple[str, str]:
    meta = secret_meta(secrets)
    worked = [sec["id"] for sec in pack["secrets"]]
    css = Path("../../../templates/moreh-pack.css")
    h = ['<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">',
         f'<title>{html.escape(pack["title"])}</title><link rel="stylesheet" href="{css}"></head><body>',
         '<section class="cover">', f'<h1>{html.escape(pack["title"])}</h1>',
         f'<p class="sub">{html.escape(pack["subtitle"])}</p>',
         f'<p class="en-title">{html.escape(pack["en_title"])}</p>', '<div class="about en">']
    h += [f"<p>{mixed(p)}</p>" for p in paras(pack["about"])]
    h += [f'<p class="state">{mixed(pack["state"])}</p>', "</div></section>"]
    md = ["---", f'title: "{pack["title"]}"',
          "generated_by: scripts/build-moreh-pack.py (do not edit; edit moreh-pack.yaml or secrets.yaml and rerun)",
          "---", "", f"# {pack['title']}", "", pack["subtitle"], "", pack["en_title"], "", pack["about"].strip(), ""]

    def pg(key: str) -> str:
        return str(pages[key]) if pages and key in pages else ""
    h += ['<section class="contents"><h2>תוכן</h2><ol>',
          f'<li><a href="#map">ל"ו סודות המורה <span class="en">· the 36 secrets</span></a><span class="pg">{pg("map")}</span></li>',
          f'<li><a href="#chapters">המורה פרק אחר פרק <span class="en">· the Guide chapter by chapter</span></a><span class="pg">{pg("chapters")}</span></li>']
    for sid in worked:
        he, en = secret_title(sid, meta[sid])
        h.append(f'<li><a href="#s{sid}">{html.escape(he)} <span class="en">· {html.escape(en)}</span></a><span class="pg">{pg("s" + sid)}</span></li>')
    h.append("</ol></section>")
    mh, mmd = map_html(secrets, set(worked))
    h += mh
    md += mmd

    for sec in pack["secrets"]:
        sid = sec["id"]
        s = meta[sid]
        he, en = secret_title(sid, s)
        h += [f'<section class="secret" id="s{sid}">', f'<h2 class="st">{html.escape(he)}</h2>',
              f'<p class="st-en">{html.escape(en)}</p>', '<div class="lead en">']
        h += [f"<p>{mixed(p)}</p>" for p in paras(sec["lead"])]
        h.append("</div>")
        md += [f"## {he} — {en}", "", sec["lead"].strip(), ""]

        # where the Guide teaches it
        h.append('<h3 class="sec">היכן במורה <span class="en">where the Guide teaches it</span></h3>')
        h += lists_html(sid, s, sec)

        # which pieces explain which Guide paragraph
        backlinks: dict[str, list[tuple[str, str]]] = {}
        for w in ORDER:
            for k, p in enumerate(sec.get("pieces", {}).get(w, []), 1):
                pid = f"s{sid}-{w}{k}"
                for g in p.get("guide", []):
                    backlinks.setdefault(g, []).append((pid, f"{w}{k}"))

        # the Guide
        h.append('<h3 class="sec">דברי הרב <span class="en">the Guide</span></h3>')
        if sec.get("guide_note"):
            h.append(f'<p class="sec-note en">{mixed(sec["guide_note"])}</p>')
        md += ["### The Guide", ""]
        last_ch = None
        for g in sec.get("guide", []):
            addr = g["at"]
            ch = addr.rsplit(".", 1)[0]
            if ch != last_ch:
                lbl = guide_label(addr).split(" ")[0]
                h.append(f'<p class="g-ch">{guide_he_label(addr)} <span class="en">Guide {lbl}'
                         f'{" · " + html.escape(g["chapter_en"]) if g.get("chapter_en") else ""}</span></p>')
                md += [f"#### {guide_he_label(addr)} (Guide {lbl})", ""]
                last_ch = ch
            t, cut_a, cut_b = guide_text(addr, g.get("from"), g.get("until"))
            marks = [(m["t"], " ".join(WORKS[c]["sig"] for c in m.get("by", ""))) for m in g.get("marks", [])]
            body = ("… " if cut_a else "") + marked(t, marks) + (" …" if cut_b else "")
            num = guide_label(addr).split(" ")[-1]
            h.append(f'<div class="gp" id="{anchor(addr)}"><p class="he"><span class="num">{num}</span>{body}</p>')
            md.append(f"<sub>{guide_label(addr)}</sub> " + ("… " if cut_a else "") + t + (" …" if cut_b else ""))
            bl = backlinks.get(addr, [])
            if bl:
                h.append('<p class="by en">explained in: ' + " · ".join(f'<a href="#{pid}">{html.escape(lbl)}</a>' for pid, lbl in bl) + "</p>")
                md.append("")
                md.append("explained in: " + " · ".join(lbl for _, lbl in bl))
            if g.get("en", True):
                fr = S.text("moreh-nevuchim-en", addr).translate(PLAIN)
                if g.get("en_from") or g.get("en_until"):
                    if g.get("en_from"):
                        i = fr.find(g["en_from"])
                        fr = ("… " if i > 0 else "") + fr[max(i, 0):]
                    if g.get("en_until"):
                        i = fr.find(g["en_until"])
                        fr = fr[:i].rstrip() + " …" if i > 0 else fr
                h.append(f'<p class="fr en">{mixed(fr)}</p>')
                md += ["", f"> *{fr}*"]
            h.append("</div>")
            md.append("")

        # Abulafia
        h.append('<h3 class="sec">דברי אבולעפיה <span class="en">Abulafia</span></h3>')
        md += ["### Abulafia", ""]
        for w in ORDER:
            ps = sec.get("pieces", {}).get(w, [])
            if not ps:
                continue
            wk = WORKS[w]
            h.append(f'<h4 class="wk">{wk["he"]} <span class="en">{wk["en"]}, {wk["year"]}</span></h4>')
            md += [f"#### {wk['he']} ({wk['en']}, {wk['year']})", ""]
            for k, p in enumerate(ps, 1):
                pid = f"s{sid}-{w}{k}"
                t, addrs = span(w, p["at"], p.get("to"), p.get("from"), p.get("until"))
                marks = [(m, "") for m in p.get("marks", [])]
                ad = p["at"] + (f"–{p['to']}" if p.get("to") and p["to"] != p["at"] else "")
                h.append(f'<div class="piece" id="{pid}"><p class="he"><span class="ad" dir="ltr"><b>{w}{k}</b> · {ad}</span>'
                         f'{marked(t, marks, p.get("terms", []))}</p>')
                h.append('<div class="note en">' + "".join(f"<p>{mixed(x)}</p>" for x in paras(p["en"])) + "</div>")
                if p.get("guide"):
                    h.append('<p class="links en">Guide ' + " · ".join(
                        f'<a href="#{anchor(g)}">{guide_label(g)}</a>' for g in p["guide"]) + "</p>")
                h.append("</div>")
                md += [f"<sub>{w}{k} · {ad}</sub> {t}", "", *[f"> {x}" for x in paras(p["en"])], ""]
                if p.get("guide"):
                    md += ["Guide " + " · ".join(guide_label(g) for g in p["guide"]), ""]

        # key terms
        if sec.get("terms"):
            h += ['<h3 class="sec">מונחים <span class="en">key terms: the Guide\'s sense, Abulafia\'s reading</span></h3>',
                  '<table class="terms en"><thead><tr><th>term</th><th>in the Guide</th><th>in Abulafia</th></tr></thead><tbody>']
            md += ["### Key terms", "", "| term | in the Guide | in Abulafia |", "|---|---|---|"]
            for t in sec["terms"]:
                h.append(f'<tr><td class="t">{html.escape(t["he"])}<span class="en">{html.escape(t.get("en", ""))}</span></td>'
                         f'<td>{mixed(t["guide"])}</td><td>{mixed(t["abulafia"])}</td></tr>')
                md.append(f"| {t['he']} ({t.get('en', '')}) | {t['guide']} | {t['abulafia']} |")
            h.append("</tbody></table>")
            md.append("")

        # numbers and letters
        if sec.get("numbers"):
            h += ['<h3 class="sec">מספרים ואותיות <span class="en">numbers and letters, computed</span></h3>', '<ul class="numbers en">']
            md += ["### Numbers and letters", ""]
            for n in sec["numbers"]:
                calc, ok = check_number(n)
                kind = "gematria" if "eq" in n else f"the same {len(re.sub(r'[^א-ת]', '', n['letters'][0]))} letters"
                h.append(f'<li><span class="calc">{html.escape(calc)}</span> <span class="kind">({kind}){"" if ok else " ✗ does not hold"}</span><br>{mixed(n["say"])}</li>')
                md.append(f"- {calc}{'' if ok else ' ✗'}: {n['say']}")
            h.append("</ul>")
            md.append("")

        # the three together
        if sec.get("together"):
            h += ['<h3 class="sec">שלשתם יחד <span class="en">the three together</span></h3>', '<div class="together en">']
            h += [f"<p>{mixed(p)}</p>" for p in paras(sec["together"])]
            h.append("</div>")
            md += ["### The three together", "", sec["together"].strip(), ""]
        h.append("</section>")
    h.append("</body></html>")
    return "\n".join(h), "\n".join(md) + "\n"


def find_pages(pdf: Path, pack: dict) -> dict[str, int]:
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    pgs = txt.split("\f")
    found: dict[str, int] = {}
    keys = [("map", "The 36 secrets of the Guide"), ("chapters", "The Guide chapter by chapter")]
    keys += [("s" + sec["id"], f"secret {sec['id'].split('.')[1]} ·") for sec in pack["secrets"]]
    for key, needle in keys:
        for i, pg in enumerate(pgs, 1):
            if i > 2 and needle in pg:
                found[key] = i
                break
    return found


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    folder = (ROOT / args[0]).resolve()
    secrets, pack = load(folder)
    problems: list[str] = []
    for sec in pack["secrets"]:
        check_secret(sec, problems)
    for p in problems:
        print("✗", p)
    if "--check" in argv:
        print("checks: " + ("ok" if not problems else f"{len(problems)} problem(s)"))
        return 1 if problems else 0
    name = folder.name
    (OUT / "html").mkdir(parents=True, exist_ok=True)
    html_path, pdf_path = OUT / "html" / f"{name}.html", OUT / f"{name}.pdf"
    page_html, md = render(folder, secrets, pack, None)
    html_path.write_text(page_html, encoding="utf-8")
    R.print_pdf(html_path, pdf_path)
    pages = find_pages(pdf_path, pack)
    for _ in range(3):
        page_html, md = render(folder, secrets, pack, pages)
        html_path.write_text(page_html, encoding="utf-8")
        R.print_pdf(html_path, pdf_path)
        found = find_pages(pdf_path, pack)
        if found == pages:
            break
        pages = found
    (folder / "moreh-pack.md").write_text(md, encoding="utf-8")
    info = subprocess.run(["pdfinfo", str(pdf_path)], capture_output=True, text=True).stdout
    print(f"{pdf_path.relative_to(ROOT)}: {re.search(r'Pages:\s+(\d+)', info).group(1)} pages; "
          f"{(folder / 'moreh-pack.md').relative_to(ROOT)}")
    if "--png" in argv:
        png = OUT / "png" / name
        png.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", "60", "-png", str(pdf_path), str(png / "p")], check=True)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
