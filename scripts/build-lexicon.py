#!/usr/bin/env python3
"""The lexicon in print: knowledge/lexicon/ as an A5 dictionary, in the order of knowledge/lexicon-order.yaml.

Each term with its meanings, and under each meaning the words it rests on, found again at their address, with the place in
Hebrew; then the abbreviations in those words, and every term by the letters with its page. The common abbreviations of a
meaning are opened (OPEN), never inside a quotation. After the terms: the words a reader of today takes otherwise (glossary/false-friends.yaml).

    python scripts/build-lexicon.py [--check]     → output/lexicon/lexicon.pdf, kept in knowledge/lexicon-print/

Layout: templates/lexicon.css over kitzur.css (its cover and back). Proof: python scripts/proof-pdf.py <pdf> --profile lexicon.
"""
import html
import importlib.util
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lexicon as LX  # noqa: E402
import sourcelib as S  # noqa: E402


def module(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "scripts" / f"{name}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


CH = module("build-course-he")
OUT, KEEP = ROOT / "output" / "lexicon", ROOT / "knowledge" / "lexicon-print"
E = lambda s: html.escape(s, quote=False)                                                            # noqa: E731
heb = CH.heb
COURSE = {w: k for k, w in CH.WORKS.items()}
BAVLI = {"Shabbat": "שבת", "Chagigah": "חגיגה"}
GATES = {"Gate of the Recitation of the Shema": "שער קריאת שמע", "First Gate, Tenth Sefirah": "השער הראשון",
         "Part I; Likkutei Amarim": "ליקוטי אמרים", "Part V; Kuntres Acharon": "קונטרס אחרון"}        # the library's names, as a reader says them
# Abbreviations of a meaning, opened for the reader (a prefix letter is kept before the word).
OPEN = {'ז"א': "זעיר אנפין", 'א"א': "אריך אנפין", 'זו"ן': "זעיר ונוקבא", 'או"א': "אבא ואימא", 'ישסו"ת': "ישראל סבא ותבונה",
        'אבי"ע': "אצילות, בריאה, יצירה ועשייה", 'בי"ע': "בריאה, יצירה ועשייה", 'נר"ן': "נפש, רוח ונשמה",
        'נרנח"י': "נפש, רוח, נשמה, חיה ויחידה", 'חו"ב': "חכמה ובינה", 'נה"י': "נצח, הוד ויסוד", 'חג"ת': "חסד, גבורה ותפארת",
        'ת"ת': "תפארת", 'ו"ק': "שש קצוות", 'ג"ר': "ג' ראשונות", 'ג"ת': "שלוש התחתונות", 'ק"ש': "קריאת שמע", "ית'": "יתברך"}
SENSE = re.compile(r'(?<![א-ת])"[^"]*(?:[א-ת]"[א-ת][^"]*)*"(?![א-ת])')          # a quotation inside a meaning
ABBR = re.compile(r"(?<![א-ת\"'])[א-ת]*[א-ת]\"[א-ת](?![א-ת\"])|(?<![א-ת\"'])[א-ת]{2,}'(?![א-ת])")
COVER = {"title": "המילון", "sub": "קבלה, חסידות וחכמת הצירוף",
         "line": ("sitrei-torah-pdf", "32.7", "האותיות מורות לנו אמיתת העניינים")}
BACK = [("lead", "moreh-nevuchim", "Part 1.7.2", "מי שלימד איש ענין אחד והועילהו דעת – כאילו הוליד האיש ההוא", ["כאילו הוליד"]),
        ("bhead", "sitrei-torah-pdf", "36.4", "והאמת חיים, והחיים אמת", ["והחיים אמת"]),
        ("gains", "shaar-hayichud", "1.1", "ג' דברים הוא שיש בכל דבר מושכל", ["עומק", "ואורך", "ורוחב"]),
        ("bq", "chayei-hanefesh-pdf", "31.2", "שמה שנקרא סתרי תורה אינו עניין נסתר אבל הוא נגלה", ["אבל הוא"]),
        ("bq", "chayei-hanefesh-pdf", "36.5", "שכר מדע, מדע, כמו ששכר מצוה, מצוה", ["כמו ששכר"])]
ARTICLE = ("האדם ", "הנבואה", "השכל ", "השבח ", "הציור", "החומר ", "העולם ", "הניסיון", "הנקודה", "השירה", "ההשגחה")      # headings with the article
PROBLEMS: list[str] = []
TITLES: dict[tuple[str, str], str] = {}


def part_title(work: str, part: str) -> str:
    if not any(w == work for w, _ in TITLES):
        for f in (ROOT / "sources" / "md" / work).glob("*.md"):
            head = f.read_text(encoding="utf-8").split("---", 2)[1]
            p, t = re.search(r'(?m)^part: "?(.*?)"?$', head), re.search(r'(?m)^part_title: "?(.*?)"?$', head)
            if p and t:
                TITLES[work, p[1]] = t[1].replace('\\"', '"')
    return GATES.get(part) or TITLES.get((work, part), part)


def cite(src: dict) -> str:
    """The place of a proof as a reader cites it."""
    w, ref = src["work"], str(src.get("ref") or "")
    title = S.catalog()[w]["title"].split(" (")[0].replace("הגנוז", "גנוז")
    p = ref.split(".")
    if src.get("page"):                                 # a printed page of the Zohar: volume, folio, side
        vol, page = str(src["page"]).split()
        return f"{title}, ח\"{heb(int(vol), False)} דף {heb(int(page[:-1]))} ע\"{'א' if page[-1] == 'a' else 'ב'}"
    if w == "bavli":
        return f"{BAVLI[p[0]]}, דף {heb(int(p[1]))} ע\"{'אב'[int(p[2]) - 1]}"
    if w == "moreh-nevuchim":
        if not p[0].startswith("Part"):
            return f"{title}, פתיחה"
        part = heb(int(p[0].split()[1]))
        return f"{title}, חלק {part}, הקדמה" if p[1] == "Introduction" else f"{title}, חלק {part} פרק {heb(int(p[1]))}"
    if w in COURSE:
        c = CH.cite(COURSE[w], ref, None, src["quote"])
        return re.sub(r"(עמ'|פסקה) (\d+)$", lambda m: f"{m[1]} {heb(int(m[2]), False)}", c)
    if m := re.fullmatch(r"(\d+)([abcd])", p[0]):       # a folio and its side, or its column
        return f"{title}, דף {heb(int(m[1]))} ע\"{'אבגד'['abcd'.index(m[2])]}"
    if S.catalog()[w].get("address") == "page":
        return f"{title}, עמ' {heb(int(p[0]), False)}"
    if w in ("etz-chaim", "pardes-rimonim"):
        return f"{title}, " + (f"שער {heb(int(p[0]))}" if p[0].isdigit() else part_title(w, p[0])) + f" פרק {heb(int(p[1]))}"
    if w == "shaar-hagilgulim":
        return f"{title}, הקדמה {heb(int(p[0]))}"
    if p[0].isdigit():
        return title if w.startswith("otzar") else f"{title}, פרק {heb(int(p[0]))}"
    name, n = part_title(w, p[0]), int(p[1]) if len(p) > 1 else 0
    if w == "tanya":
        return f"{title}, {name} " + (f"פרק {heb(n)}" if "אמרים" in name else f"סימן {heb(n)}")
    if w == "torah-or":
        return f"{title}, {name}" + (f", מאמר {heb(n)}" if n else "")
    if w == "zohar":
        return f"{title}, פרשת {name}"
    if w in ("shaar-hakavanot", "pri-etz-chaim"):
        return f"{title}, {name}" + (f", דרוש {heb(n)}" if w == "shaar-hakavanot" and len(p) > 2 else f" פרק {heb(n)}" if w == "pri-etz-chaim" else "")
    return f"{title}, {name}"


def opened(t: str) -> str:
    """The abbreviations of a meaning opened, its quotations as they are."""
    def words(s: str) -> str:
        for a in sorted(OPEN, key=len, reverse=True):
            s = re.sub(rf"(?<![א-ת\"'])([ובלמשהדכ]{{0,3}}){re.escape(a)}(?![א-ת\"])", lambda m: m[1] + OPEN[a], s)
        return s.replace("הזעיר אנפין", "זעיר אנפין").replace("האבא ואימא", "אבא ואימא")
    out, at = [], 0
    for m in SENSE.finditer(t):
        out += [words(t[at:m.start()]), m[0]]
        at = m.end()
    return "".join(out) + words(t[at:])


def name(e: dict) -> str:
    return re.sub(r"\s*\((?:המורה ו)?אבולעפיה(?: והמורה)?\)", "", e["term"]).strip()


PARTS = {"002-shaar-hayichud/sessions/000": "הקדמה", "002-shaar-hayichud/sessions/001": "אות ג'", "002-shaar-hayichud/sessions/002": "אות ג'",
         "002-shaar-hayichud/sessions/003": "אות ג'", "002-shaar-hayichud/sessions/010": "פרק א'", "002-shaar-hayichud/sessions/011": "פרק ב'",
         "002-shaar-hayichud/sessions/012": "פרק ג'", "004-levushei-haneshama/sessions/001": "הקדמה", "004-levushei-haneshama/sessions/002": "הערה א'",
         "004-levushei-haneshama/sessions/003": "הערה ב'", "004-levushei-haneshama/sessions/004": "הערה ג'",
         "004-levushei-haneshama/sessions/005": "אחר הערה ג'", "003-breishis": "", "001-lag-baomer": ""}
SERIES = {"002": "שיעורי שער היחוד", "004": "שיעורי לבושי הנשמה", "003": "שיעורי פרשת בראשית", "001": 'שיעורי ל"ג בעומר'}


def shiurim(where: list[str]) -> str:
    """The shiurim an explanation comes from, as a reader names them."""
    by: dict[str, list[str]] = {}
    keys = [next(k for k in PARTS if f"discourses/{k}" in w) for w in where]
    for k in sorted(keys, key=lambda k: (keys.index(next(x for x in keys if x[:3] == k[:3])), list(PARTS).index(k))):
        parts = by.setdefault(SERIES[k[:3]], [])
        if PARTS[k] and PARTS[k] not in parts:
            parts.append(PARTS[k])
    return "; ".join(s + ("" if not p else ", " + ", ".join(p)) for s, p in by.items())


def short(e: dict) -> str:
    """A term as another points to it: its first name, without what stands in brackets."""
    t = re.split(r"\s+/\s+|\s+—\s+|:\s", re.sub(r"\s*\([^)]*\)", "", name(e)))[0]
    return t.strip().strip('"') if t.count('"') == 2 and t.startswith('"') else t.strip()


def quoted(t: str) -> str:
    return "“" + E(t.strip(" ,;:")) + "”"


def entry(slug: str, es: dict, where: dict[str, str]) -> str:
    e = es[slug]
    out = [f'<article id="{slug}">']
    many = len(e["senses"]) > 1
    taught = "".join(f'<div class="shiur"><p><b>מן השיעורים</b> {E(opened(t["explained"]))} <span class="c">{E(shiurim(t["where"]))}</span></p></div>'
                     for t in e.get("teacher") or [] if t.get("explained"))
    for i, s in enumerate(e["senses"], 1):
        num = f'<span class="n">{heb(i, False)}</span>' if many else ""
        head = f"<h3>{E(name(e))}</h3>" if i == 1 else ""
        out.append(f'<div class="sense"><div class="keep">{head}<p class="m">{num}{E(opened(s["meaning"]))}</p>')      # a meaning never parted from its first words
        proofs = [r for r in s["rests_on"] if r.get("work") and r.get("quote")]
        places = [cite(r) for r in proofs] + [""]
        for k, (r, place, after) in enumerate(zip(proofs, places, places[1:])):
            if not LX.locate(r):
                PROBLEMS.append(f"{slug} {i}: {r['quote']}")
            out.append(f'<p class="w">{quoted(r["quote"])}' + (f' <span class="c">{E(place)}</span>' if place != after else "") + "</p>" + ("" if k else "</div>"))   # a place once, after its last words
        if taught and i == len(e["senses"]):            # under the last words of the sources, on one page with them
            last = out.pop()
            if len(proofs) > 1:
                out.append(f'<div class="keep">{last}{taught}</div>')
            else:                                       # one source only: the meaning, its source and the explanation together
                out.append(last.removesuffix("</div>") + taught + "</div>")
        out.append("</div>")
    rel = [f'<a href="#{r}">{E(short(es[r]))}</a>' for r in e.get("related") or [] if r in where]
    if rel:
        out.append(f'<p class="see">ראו: {" · ".join(rel)}</p>')
    return "".join(out) + "</article>"


def wheel() -> str:
    """The 22 letters round, and each of the 231 gates a line between its two."""
    c, r, letters = 300, 238, "אבגדהוזחטיכלמנסעפצקרשת"
    at = [(c - R * math.sin(2 * math.pi * k / 22), c - R * math.cos(2 * math.pi * k / 22)) for R in (r, r + 34) for k in range(22)]
    lines = [f'<line x1="{at[a][0]:.1f}" y1="{at[a][1]:.1f}" x2="{at[b][0]:.1f}" y2="{at[b][1]:.1f}"/>' for a in range(22) for b in range(a)]
    assert len(lines) == 231
    text = "".join(f'<text x="{x:.1f}" y="{y + 11:.1f}">{letters[k]}</text>' for k, (x, y) in enumerate(at[22:]))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600"><g stroke="#4a4a4a" stroke-width="0.55">{"".join(lines)}</g>'
            f'<circle cx="{c}" cy="{c}" r="{r}" fill="none" stroke="#000" stroke-width="1.4"/>'
            f'<g font-family="Frank Ruhl Libre" font-size="32" font-weight="bold" text-anchor="middle" fill="#000">{text}</g></svg>')


def outside(d: tuple) -> str:
    cls, work, ref, text, extra = d
    for t in [text] + (extra if cls == "gains" else []):
        if not LX.locate({"work": work, "ref": ref, "quote": t}):
            PROBLEMS.append(f"back page: {t}")
    t = E(text)
    if cls != "gains":
        for w in extra:
            t = t.replace(w, "<br>" + w, 1)
    ul = "<ul>" + "".join(f"<li>{E(x)}</li>" for x in extra) + "</ul>" if cls == "gains" else ""
    return f'<div class="{cls}"><p{" class=gt" if ul else ""}>{t}</p>{ul}<p class="qs">{E(cite({"work": work, "ref": ref, "quote": text}))}</p></div>'


def abbreviations(es: dict) -> list[tuple[str, str]]:
    """Those the printed words use, as `abbreviations:` of the order opens them; a prefix letter set aside."""
    known = LX.order()["abbreviations"]
    text = " ".join(LX.norm(r["quote"]) for e in es.values() for s in e["senses"] for r in s["rests_on"] if r.get("quote"))
    text += " " + " ".join(LX.norm(e["term"]) for e in es.values())
    used = set()
    for a in ABBR.findall(text):
        for k in range(4):
            if a[k:] in known and (k == 0 or set(a[:k]) <= set("ובלמשהדכ")):
                used.add(a[k:])
                break
    return sorted(((a, known[a]) for a in used), key=lambda x: re.sub("[^א-ת]", "", x[0]))


def changed() -> str:
    """The words a reader of today takes in another sense (glossary/false-friends.yaml): here, today, and the words that show it."""
    out = []
    for f in sorted(yaml.safe_load((ROOT / "glossary" / "false-friends.yaml").read_text(encoding="utf-8"))["friends"], key=lambda f: re.sub("[^א-ת ]", "", f["show"])):
        key, ref = f["proof"]["at"].split()
        src = {"work": CH.WORKS[key], "ref": ("Part " if key in CH.ON_THE_GUIDE else "") + ref, "quote": f["proof"]["quote"]}
        if not LX.locate(src):
            PROBLEMS.append(f"{f['show']}: {src['quote']}")
        out.append(f'<div class="ch"><p><b>{E(f["show"])}</b> {E(f["here"])} <span class="now">(היום: {E(f["today"])})</span></p>'
                   f'<p class="q">{E(src["quote"])} <span class="qs">({E(CH.cite(key, ref, None, src["quote"]))})</span></p></div>')
    return "".join(out)


def index_rows(es: dict, where: dict[str, str], at: dict) -> tuple[list[tuple[str, str]], dict[str, str]]:
    """Every term by the letters, the article set aside where the term is known without it, with its page or pages."""
    names = LX.order().get("index") or {}
    rows: dict[str, set] = {}
    keys = {}
    for slug in where:
        bare = {LX.norm(f) for f in LX.forms_of(es[slug])}
        for t in names.get(slug) or re.split(r"\s+/\s+|\s+—\s+", name(es[slug])):
            t = t.strip(' "') if t.count('"') == 2 and t.startswith('"') else t.strip()
            rows.setdefault(t, set()).add(at[slug])
            first = t.split(" (")[0].split(",")[0]
            keys[t] = t[1:] if t.startswith("ה") and (first[1:] in bare or first.split()[0][1:] in bare or es[slug]["term"].startswith(ARTICLE)) else t
    return [(t, ", ".join(map(str, sorted(rows[t])))) for t in sorted(rows, key=lambda t: re.sub(r"[^א-ת ]", "", keys[t]))], keys


def page(pages: list[int] | None = None) -> tuple[str, int]:
    es, order = LX.entries(), LX.order()
    where = {t: s["name"] for p in order["parts"] for s in p["subjects"] for t in s["terms"]}
    n = iter(pages or [])
    at: dict[str, int | str] = {}
    toc, body, css, k = [], [], [], 0
    for p in order["parts"]:
        at[p["title"]] = next(n, "")
        toc.append(f'<li class="part">{E(p["title"])}</li>')
        body.append(f'<section class="lpart"><h1>{E(p["title"]).replace(" ומורה הנבוכים", "<br>ומורה הנבוכים")}</h1><ul>' + "".join(f"<li>{E(s['name'])}</li>" for s in p["subjects"]) + "</ul></section>")
        for s in p["subjects"]:
            k += 1
            at[s["name"]] = next(n, "")
            css.append(f'@page s{k} {{ @top-center {{ content: "{s["name"].replace(chr(34), "״")}"; font-family: "Frank Ruhl Libre"; font-size: 9.5pt; color: #4a4a4a; }} }}'
                       f" .s{k} {{ page: s{k}; }}")
            toc.append(f'<li><span class="t">{E(s["name"])}</span><span class="dots"></span><span class="pg">{at[s["name"]]}</span></li>')
            body.append(f'<section class="subject s{k}"><h2>{E(s["name"])}</h2>')
            for t in s["terms"]:
                at[t] = next(n, "")
                body.append(entry(t, es, where))
            body.append("</section>")
    ab = "".join(f"<p><b>{E(a)}</b> {E(x)}</p>" for a, x in abbreviations(es))
    rows, last = [], ""
    names, keys = index_rows(es, where, at)
    for t, pg in names:
        first = re.sub("[^א-ת]", "", keys[t])[0]
        rows.append((f'<p class="let">{first}</p>' if first != last else "")
                    + f'<p class="ix"><span class="t">{E(t)}</span><span class="dots"></span><span class="pg">{pg}</span></p>')
        last = first
    tail = [("מילים שפירושן נשתנה", f'<div class="changed">{changed()}</div>'), ("ראשי תיבות", f'<div class="abbr">{ab}</div>'), ("המונחים לפי האל״ף־בי״ת", f'<div class="index">{"".join(rows)}</div>')]
    for t, h in tail:
        at[t] = next(n, "")
        toc.append(f'<li class="end"><span class="t">{t}</span><span class="dots"></span><span class="pg">{at[t]}</span></li>')
        body.append(f'<section class="tail"><h2>{t}</h2>{h}</section>')
    w, ref, line = COVER["line"]
    if not LX.locate({"work": w, "ref": ref, "quote": line}):
        PROBLEMS.append(f"cover: {line}")
    qr = (ROOT / "templates" / "qr-sefer-forge-he.svg").read_text(encoding="utf-8")
    cover = (f'<section class="cover"><div class="ctop"><span class="bsd">בס"ד</span></div><div class="chead"><h1>{COVER["title"]}</h1>'
             f'<p class="sub">{COVER["sub"]}</p></div><figure class="cfig">{wheel()}</figure><div class="cq"><p>{E(line)}</p>'
             f'<p class="qs">{E(cite({"work": w, "ref": ref, "quote": line}))}</p></div><p class="kedusha">נא לשמור על קדושת הספר</p></section>')
    back = ('<section class="back">' + "".join(outside(d) for d in BACK) + f'<div class="foot"><div class="qr">{qr}</div><div class="brand">'
            '<p class="bn">ספר פורג׳</p><p class="tg">פנימיות התורה, מבוארת בדיוק ונלמדת בחיות</p></div></div></section>')
    doc = ('<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>המילון</title>'
           '<link rel="stylesheet" href="../../templates/kitzur.css"><link rel="stylesheet" href="../../templates/lexicon.css">'
           f'<style>{"".join(css)}</style></head><body>{cover}<section class="toc"><h2>תוכן</h2><ol>{"".join(toc)}</ol></section>'
           + "".join(body) + back + "</body></html>")
    return doc, len(where)


def main() -> int:
    doc, n = page()
    if PROBLEMS:
        print("Not found at their address:\n  " + "\n  ".join(dict.fromkeys(PROBLEMS)))
        return 1
    print(f"{n} terms, every proof found at its address")
    if "--check" in sys.argv:
        return 0
    import pymupdf
    OUT.mkdir(parents=True, exist_ok=True)
    h, pdf = OUT / "lexicon.html", OUT / "lexicon.pdf"
    for last in (False, True):
        h.write_text(doc, encoding="utf-8")
        subprocess.run([CH.BCP.RP.R.chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-sandbox",
                        "--allow-file-access-from-files", "--generate-pdf-document-outline", "--disable-background-networking",
                        "--disable-component-update", f"--print-to-pdf={pdf}", str(h)], check=True, capture_output=True)
        with pymupdf.open(pdf) as d:                    # Chrome doubles the title of a heading that opens a page
            half = lambda t: t[:len(t) // 2] if len(t) % 2 == 0 and t[:len(t) // 2] == t[len(t) // 2:] else t         # noqa: E731
            toc = [[lv, half(t), p] for lv, t, p in d.get_toc()]
            if last:
                d.set_toc(toc)
                d.saveIncr()
        if not last:                                    # the headings, in their order, give the pages of the contents and the index
            pages = [p for _, t, p in toc if p > 1 and t != "תוכן"]
            want = n + sum(1 + len(p["subjects"]) for p in LX.order()["parts"]) + 3
            if len(pages) != want:
                raise SystemExit(f"{len(pages)} headings in the outline, {want} in the book:\n" + "\n".join(f"{p} {t}" for _, t, p in toc))
            doc, _ = page(pages)
    KEEP.mkdir(exist_ok=True)
    shutil.copyfile(pdf, KEEP / pdf.name)
    print(f"→ {pdf.relative_to(ROOT)}, kept in {KEEP.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
