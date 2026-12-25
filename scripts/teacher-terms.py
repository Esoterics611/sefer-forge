#!/usr/bin/env python3
"""Ronnie's meanings of the terms (knowledge/teacher/terms.yaml): check, render, sync.

    python scripts/teacher-terms.py --check     # every `said:` quote found in its file (letters only); slugs resolve
    python scripts/teacher-terms.py             # --check, then write knowledge/teacher/TERMS.md and sync the
                                                # lexicon entries' `teacher:` from it and from lexicon.yaml
    python scripts/teacher-terms.py --in <file> # which terms a text uses (by their forms)

terms.yaml keeps apart what Ronnie said (`said:`, his words, checked) and Claude's application of his frame to a
term he has not defined (`applied:`, to confirm or correct). knowledge/teacher/lexicon.yaml holds his explanation of each term the
lexicon has, written from the shiurim (`text:`), with his words it stands on (`rests_on:`): both checked here, the words the text
puts in quotation marks too. The meaning layer of an explanation (build-biur,
`::: {.meaning}`) draws on it, and prints the terms it uses with this list.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TERMS = ROOT / "knowledge" / "teacher" / "terms.yaml"
EXPLAINED = ROOT / "knowledge" / "teacher" / "lexicon.yaml"     # his explanation of each lexicon term, as the printed lexicon sets it
OUT = ROOT / "knowledge" / "teacher" / "TERMS.md"
LEX = ROOT / "knowledge" / "lexicon"


def letters(s: str) -> str:
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"[֑-ׇ]", "", s)
    return re.sub(r"[^א-ת]", "", s)


def load() -> dict:
    return yaml.safe_load(TERMS.read_text(encoding="utf-8"))


def explained() -> dict:
    return yaml.safe_load(EXPLAINED.read_text(encoding="utf-8"))


QUOTED = re.compile(r'(?<![א-ת])"([^"]*(?:[א-ת]"[א-ת][^"]*)*)"(?![א-ת])')


def spoken(where: str) -> str:
    """The letters of a session's transcript as he spoke it; an edited text (introduction, refined, teaching) proves nothing he said."""
    f = ROOT / where
    if f.name not in ("transcript.md", "commentary.md") or not f.exists():
        return ""
    t = f.read_text(encoding="utf-8")
    return letters(re.sub(r"<!--.*?-->", "", t.split("---", 2)[2] if t.startswith("---") else t, flags=re.S))


def check_explained(x: dict) -> list[str]:
    errs, cache = [], {}
    for slug, e in x.items():
        if not (LEX / f"{slug}.yaml").exists():
            errs.append(f"lexicon.yaml: {slug}: no such entry")
        for r in e["rests_on"]:
            if r["where"] not in cache:
                cache[r["where"]] = spoken(r["where"])
            if letters(r["quote"]) not in cache[r["where"]]:
                errs.append(f"lexicon.yaml: {slug}: not in the transcript {r['where']}: {r['quote'][:60]!r}")
        for q in QUOTED.findall(e["text"]):
            if not any(letters(q) in cache.get(r["where"], "") for r in e["rests_on"]):
                errs.append(f"lexicon.yaml: {slug}: in quotation marks, and not his words: {q!r}")
    return errs


def all_terms(d: dict) -> list[dict]:
    return (d.get("terms") or []) + (d.get("applied_terms") or [])


def check(d: dict) -> list[str]:
    errs = []
    terms = all_terms(d)
    slugs = {t["slug"] for t in terms}
    cache: dict[str, str] = {}

    def said_ok(items, owner):
        for s in items or []:
            if s["where"] not in cache:
                cache[s["where"]] = spoken(s["where"])
            if letters(s["quote"]) not in cache[s["where"]]:
                errs.append(f"{owner}: not in the transcript {s['where']}: {s['quote'][:60]!r}")

    p = d.get("principle") or {}
    said_ok(p.get("said"), "principle")
    said_ok(p.get("kavanah_said"), "principle")
    for t in terms:
        said_ok(t.get("said"), t["slug"])
        if "said" not in t and "applied" not in t:
            errs.append(f"{t['slug']}: neither said nor applied")
        if t.get("lexicon") and not (LEX / f"{t['lexicon']}.yaml").exists():
            errs.append(f"{t['slug']}: no lexicon entry {t['lexicon']}")
        for r in t.get("related") or []:
            if r not in slugs:
                errs.append(f"{t['slug']}: related {r!r} is not a term here")
    if len(slugs) != len(terms):
        errs.append("duplicate slugs")
    return errs


def label(where: str) -> str:
    """A reader's label for a file: the shiur it is."""
    if "002-shaar-hayichud/introduction" in where or "002-shaar-hayichud/sessions/000" in where:
        return "שער היחוד, הקדמה"
    if "004-levushei-haneshama/introduction" in where or "004-levushei-haneshama/sessions/001" in where:
        return "לבושי הנשמה, הקדמה"
    m = re.search(r"002-shaar-hayichud/sessions/(\d+)", where)
    if m:
        return f"שער היחוד, שיעור {int(m.group(1))}"
    m = re.search(r"004-levushei-haneshama/sessions/(\d+)", where)
    if m:
        return f"לבושי הנשמה, שיעור {int(m.group(1))}"
    return where


def render(d: dict) -> str:
    out = ["# המושגים כפי שרוני מבאר אותם", "",
           "<!-- Generated by scripts/teacher-terms.py from terms.yaml. Edit terms.yaml and run it again. -->", "",
           "כל מושג בשני ממדים: כמו שהוא בעולמות העליונים (המילון, `knowledge/lexicon/`), וכמו שהוא בנפש האדם "
           "ובעבודה (כאן). **בלשונו**: דבריו, מצוטטים ובדוקים מול השיעור. **יישום**: החלת המסגרת שלו על מושג "
           "שעוד לא ביאר, לאישורו או לתיקונו.", ""]
    p = d.get("principle") or {}
    out += ["## העיקרון", "", p.get("soul", "").strip(), ""]
    for s in (p.get("said") or []) + (p.get("kavanah_said") or []):
        out.append(f"> {s['quote']} — [{label(s['where'])}](../../{s['where']})")
    out += ["", p.get("kavanah", "").strip(), ""]
    out += ["## המושגים, בלשונו", ""]
    for t in d.get("terms") or []:
        out.append(f"### {t['term']}")
        out.append(f"<a id=\"{t['slug']}\"></a>")
        out.append("")
        out.append(t["soul"].strip())
        out.append("")
        for s in t.get("said") or []:
            out.append(f"> {s['quote']} — [{label(s['where'])}](../../{s['where']}) · {s.get('at', '')}")
        if t.get("applied"):
            out += ["", f"**יישום:** {t['applied'].strip()}"]
        extra = []
        if t.get("lexicon"):
            extra.append(f"במילון: [`{t['lexicon']}`](../lexicon/{t['lexicon']}.yaml)")
        if t.get("related"):
            extra.append("ראה גם: " + ", ".join(f"[{r}](#{r})" for r in t["related"]))
        if extra:
            out += ["", " · ".join(extra)]
        out.append("")
    out += ["## יישומים, לאישור", ""]
    for t in d.get("applied_terms") or []:
        out.append(f"### {t['term']}")
        out.append(f"<a id=\"{t['slug']}\"></a>")
        out.append("")
        out.append(f"**יישום:** {t['applied'].strip()}")
        extra = []
        if t.get("lexicon"):
            extra.append(f"במילון: [`{t['lexicon']}`](../lexicon/{t['lexicon']}.yaml)")
        if t.get("related"):
            extra.append("ראה גם: " + ", ".join(f"[{r}](#{r})" for r in t["related"]))
        if extra:
            out += ["", " · ".join(extra)]
        out.append("")
    return "\n".join(out)


def sync_lexicon(d: dict) -> int:
    """Write his explanation of each entry, and each term's `said:`, into the entry's `teacher:` (replacing what came from here)."""
    said: dict[str, list] = {}
    for t in d.get("terms") or []:                      # two of his terms can belong to one entry
        if t.get("lexicon") and t.get("said"):
            said.setdefault(t["lexicon"], []).extend(
                {"said": s["quote"], "where": s["where"], "from": "knowledge/teacher/terms.yaml"} for s in t["said"])
    ex = explained()
    n = 0
    for slug in dict.fromkeys([*said, *ex]):
        p = LEX / f"{slug}.yaml"
        text = p.read_text(encoding="utf-8")
        head = text.split("\n", 1)[0] + "\n" if text.startswith("#") else ""
        e = yaml.safe_load(text)
        keep = [x for x in e.get("teacher") or [] if not str(x.get("from", "")).startswith("knowledge/teacher")]
        new = [{"explained": ex[slug]["text"], "where": list(dict.fromkeys(r["where"] for r in ex[slug]["rests_on"])),
                "from": "knowledge/teacher/lexicon.yaml"}] if slug in ex else []
        if keep + new + said.get(slug, []) != (e.get("teacher") or []):
            e["teacher"] = keep + new + said.get(slug, [])
            p.write_text(head + yaml.safe_dump(e, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8")
            n += 1
    return n


def uses(d: dict, text: str) -> list[dict]:
    """The terms a text uses, by their forms (whole words, a prefix letter allowed)."""
    found = []
    for t in all_terms(d):
        for f in t.get("forms") or []:
            if re.search(rf"(?<![א-ת])[ובלכמשה]?{re.escape(f)}(?![א-ת])", text):
                found.append(t)
                break
    return found


def main(argv: list[str]) -> int:
    d = load()
    if argv and argv[0] == "--in":
        for t in uses(d, Path(argv[1]).read_text(encoding="utf-8")):
            print(f"{t['slug']}: {t['term']}")
        return 0
    x = explained()
    errs = check(d) + check_explained(x)
    for e in errs:
        print("ERROR:", e)
    n = len(all_terms(d))
    print(f"{n} terms ({len(d.get('terms') or [])} in his words, {len(d.get('applied_terms') or [])} applied): "
          f"{len(x)} lexicon entries explained, {len(errs)} error(s)")
    if errs or (argv and argv[0] == "--check"):
        return 1 if errs else 0
    OUT.write_text(render(d), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}; lexicon entries updated: {sync_lexicon(d)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
