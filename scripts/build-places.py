#!/usr/bin/env python3
"""Build an index of places in the sources (a discourse's places.yaml) into places.md:
the index, then every passage in full, copied from the source, the searched words in bold.

Usage:
    python scripts/build-places.py discourses/008-abulafia-kohanim [--check]

places.yaml lists each place by where it is:
    grimoar: "<work> <address>"  or  "<work> <a>-<b>"   a work in sources/ (sources.yaml)
    gross:   "L<from>-<to>"      lines of Gross's Abulafia OCR (scripts/abulafia-gross.py; local only)
A place of kind "work" (a work or a section of one given to the subject) is listed by its
parts, with every line in it where a term matches and a few words around it; its full text
goes to sources/scans/abulafia/full/<id>.md (local, not in git).

Each quotation in a gist (between "...") is checked against the passage, ignoring niqqud,
quote marks and punctuation; --check fails if one is not found or places.md is stale.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import yaml

import sourcelib as S

ROOT = S.ROOT
_spec = importlib.util.spec_from_file_location("abulafia_gross", ROOT / "scripts" / "abulafia-gross.py")
G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(G)

DROP = re.compile(r"[֑-ׇ\"'״׳]")
SOFT = re.compile(r"[֑-ׇ\"'״׳.,:;!?()\[\]{}|\-–—=+*/\\…]")
KINDS = {"work": "Works and sections given to the blessing", "direct": "Passages", "related": "Allusions"}


def normalize(s: str) -> tuple[str, list[int]]:
    """Text without niqqud and quote marks, spaces collapsed; and each kept char's index in s."""
    out, idx, space = [], [], False
    for i, c in enumerate(s):
        if DROP.match(c):
            continue
        if c.isspace():
            if not space and out:
                out.append(" ")
                idx.append(i)
            space = True
            continue
        space = False
        out.append(c)
        idx.append(i)
    return "".join(out), idx


def loose(s: str) -> str:
    return re.sub(r"\s+", " ", SOFT.sub(" ", s)).strip()


def word_end(s: str, i: int) -> int:
    while i < len(s) and "\u05d0" <= s[i] <= "\u05ea":
        i += 1
    return i


def bold(text: str, pats: list[re.Pattern]) -> str:
    n, idx = normalize(text)
    spans = sorted((m.start(), word_end(n, m.end())) for p in pats for m in p.finditer(n) if m.end() > m.start())
    merged: list[list[int]] = []
    for a, b in spans:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    out, last = [], 0
    for a, b in merged:
        oa, ob = idx[a], idx[b - 1] + 1
        while ob > oa and text[ob - 1].isspace():
            ob -= 1
        out += [text[last:oa], "**", text[oa:ob], "**"]
        last = ob
    out.append(text[last:])
    return "".join(out)


# --- reading the sources --------------------------------------------------------------------

def grimoar_rows(ref: str) -> list[tuple[str, str]]:
    work, addr = ref.split()
    lo, _, hi = addr.partition("-")
    hi = hi or lo
    keys = list(S.paragraphs(work))
    if lo not in keys or hi not in keys:
        raise SystemExit(f"{ref}: no such address in {work}")
    return [(f"{work} {k}", S.clean(S.paragraphs(work)[k])) for k in keys[keys.index(lo):keys.index(hi) + 1]]


def gross_range(ref: str) -> tuple[int, int]:
    lo, _, hi = ref.lstrip("L").partition("-")
    return int(lo), int(hi or lo)


_heads: set[str] | None = None
TITLE_PAGE = ("שחיבר", "המקובלי", "העברית בירושלים", "שסייעו", "הפצה ראשית", "אהרון ברזני", "ובנו",
              "רחוב העליה", "טל'", "כל הזכויות", "לעורך", "אמנון גרוס", "הקדמה", "הקדמת העורך")


def short(a: str) -> str:
    """'L4618-4618' -> 'L4618'."""
    m = re.fullmatch(r"L(\d+)-(\d+)", a)
    return f"L{m.group(1)}" if m and m.group(1) == m.group(2) else a


def running_heads() -> set[str]:
    global _heads
    if _heads is None:
        from collections import Counter
        c = Counter(l.strip() for l in G.lines() if 3 < len(l.strip()) < 45)
        _heads = {l for l, n in c.items() if n >= 8}
    return _heads


def gross_rows(ref: str) -> list[tuple[str, str]]:
    lo, hi = gross_range(ref)
    heads = running_heads()
    rows = []
    for a, b, t in G.paragraphs():
        if b < lo or a > hi:
            continue
        if t.strip() in heads or re.fullmatch(r"[א-ת]{1,3}|\d{1,3}", t.strip()):
            continue                          # a running head or a page number
        rows.append((f"L{a}-{b}", t))
    return rows


def gross_section(line: int) -> str:
    """The running head over this line (the work's part or parashah as the edition heads it)."""
    heads = running_heads()
    lines = G.lines()
    book = G.book(line)
    for i in range(line - 1, max(0, line - 400), -1):
        t = lines[i].strip()
        if t in heads and G.book(i + 1) == book and not t.startswith(TITLE_PAGE):
            rest = [w for w in t.split() if w not in book.split() and len(w) > 2]
            return t if rest else ""
    return ""


# --- building ---------------------------------------------------------------------------------

def where(p: dict) -> str:
    bits = []
    if p.get("grimoar"):
        work, addr = p["grimoar"].split()
        title = S.gate_title(work, addr)
        if len(title) > 30:
            title = title[:30].rsplit(" ", 1)[0] + "…"
        bits.append(f"`{p['grimoar']}`" + (f" ({title})" if title and title != S.catalog()[work]["title"] else ""))
    if p.get("gross"):
        lo, _ = gross_range(p["gross"])
        sec = gross_section(lo) if G.TEXT.exists() else ""
        bits.append(f"Gross {p['gross']}" + (f" ({sec})" if sec and not p.get("grimoar") else ""))
    return " · ".join(bits)


def check_quotes(p: dict, text: str) -> list[str]:
    hay = loose(DROP.sub("", text))
    bad = []
    for q in re.findall(r'"([^"]*[א-ת][^"]*)"', p.get("gist", "")):
        if loose(DROP.sub("", q)) not in hay:
            bad.append(q)
    return bad


def build(folder: Path) -> tuple[str, list[str], dict[str, str]]:
    data = yaml.safe_load((folder / "places.yaml").read_text(encoding="utf-8"))
    pats = [re.compile(t) for t in data["terms"]]
    places = data["places"]
    problems: list[str] = []
    full: dict[str, str] = {}
    counts = {k: sum(1 for p in places if p["kind"] == k) for k in KINDS}

    lines = [
        "---",
        f'title: "{data["title"]}"',
        f"generated_from: {folder.relative_to(ROOT)}/places.yaml",
        "generated_by: scripts/build-places.py (do not edit; edit places.yaml and rerun)",
        "---",
        "",
        f"# {data['title']}",
        "",
        f"{counts['work']} works or sections given to the blessing, {counts['direct']} passages that name it,"
        f" {counts['related']} allusions; {len(data.get('excluded', []))} hits of the search read and set aside"
        " (at the end). Where each text comes from: `sources/abulafia/README.md`."
        " Gross line numbers (`L…`) are lines of the OCR of his edition: `python scripts/abulafia-gross.py show <line>`.",
        "",
    ]
    n = 0
    numbered: list[tuple[int, dict]] = []
    for kind, head in KINDS.items():
        group = [p for p in places if p["kind"] == kind]
        if not group:
            continue
        lines += [f"## {head}", "", "| # | Work | Where | What it says |", "|---|---|---|---|"]
        for p in group:
            n += 1
            numbered.append((n, p))
            gist = re.sub(r"\s+", " ", p["gist"]).replace("|", "/")
            lines.append(f"| [{n}](#{n}) | {p['work']} | {where(p)} | {gist} |")
        lines.append("")

    lines += ["## The texts", ""]
    for n, p in numbered:
        lines += [f'<a id="{n}"></a>', "", f"### {n}. {p['work']} — {where(p)}", "", f"*{re.sub(r'\s+', ' ', p['gist'])}*", ""]
        if p["kind"] == "work":
            whole: list[str] = []
            for label, ref in p["parts"]:
                rows = gross_rows(ref)
                whole += [f"## {label} ({ref})", ""] + [f"[{a}] {t}\n" for a, t in rows]
                hits = []
                for a, t in rows:
                    nt, _ = normalize(t)
                    for pat in pats:
                        for m in pat.finditer(nt):
                            we = word_end(nt, m.end())
                            s, e = max(0, m.start() - 60), min(len(nt), we + 60)
                            hits.append(f"- {short(a)}: …{nt[s:m.start()]}**{nt[m.start():we]}**{nt[we:e]}…")
                            break
                        else:
                            continue
                        break
                lines += [f"**{label}** ({ref}): {len(rows)} paragraphs, {len(hits)} naming the blessing.", ""]
                lines += hits + [""]
            text = "\n".join(whole)
            full[p["id"]] = f"# {p['work']} — {p['id']}\n\nGross OCR, not proofread. {p['gross']}\n\n" + text
        else:
            rows = grimoar_rows(p["grimoar"]) if p.get("grimoar") else gross_rows(p["gross"])
            text = "\n".join(t for _, t in rows)
            src = "hebrew.grimoar.cz" if p.get("grimoar") else "Gross OCR, not proofread"
            for a, t in rows:
                lines += [f"> **[{short(a)}]** {bold(t, pats)}", ">"]
            lines[-1] = ""
            lines += [f"<sub>{src}</sub>", ""]
        for q in check_quotes(p, text):
            problems.append(f"{p['id']}: quotation not in the text: \"{q}\"")

    if data.get("excluded"):
        lines += ["## Read and set aside", "", "| Work | Where | Why |", "|---|---|---|"]
        for x in data["excluded"]:
            lines.append(f"| {x['work']} | {x.get('grimoar') or ''} {x.get('gross') or ''} | {x['why']} |")
        lines.append("")
    return "\n".join(lines), problems, full


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    folder = (ROOT / args[0]).resolve()
    text, problems, full = build(folder)
    out = folder / "places.md"
    for p in problems:
        print("✗", p)
    if "--check" in argv:
        stale = not out.exists() or out.read_text(encoding="utf-8") != text
        if stale:
            print(f"stale: {out.relative_to(ROOT)}")
        return 1 if stale or problems else 0
    out.write_text(text, encoding="utf-8")
    for pid, t in full.items():
        f = G.TEXT.parent / "full" / f"{pid}.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(t, encoding="utf-8")
    print(f"{out.relative_to(ROOT)} written; {len(full)} full text(s) in {(G.TEXT.parent / 'full').relative_to(ROOT)}/ (local)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
