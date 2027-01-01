#!/usr/bin/env python3
"""An English pamphlet read aloud word for word (Ronnie, 2026-12-31: "1 video per each of the English pamphlets ... word for word"): its narration, and the pictures its own letters, sums and tables make.

    python scripts/pamphlet-narration.py <video folder>/<name>.yaml           # writes <name>.md, the ready pictures in pictures/, and prints what still needs a word
    python scripts/pamphlet-narration.py <video folder>/<name>.yaml --check   # the narration is the pamphlet, word for word (check-listen.py asks this for `mode: pamphlet`)

The yaml: `of:` the pamphlet; `as:` pairs [its words, how they are said] where Hebrew letters stand with no English beside them; `gloss:` {Hebrew: what is written under it};
`pictures:` [{at: words with which its first sentence begins, to: words of its last sentence, name:, shows:}], drawn by hand in pictures/, before the ready ones.
What is left out in speech: the Hebrew letters (they are seen), and the addresses in brackets (they go to the details of the video, `sources:`).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
H = r"[א-ת](?:[א-ת\"'״׳ ,־]*[א-ת׳'])?"
KIND = {"nefesh": "A", "sitrei": "S", "maf": "K", "chayei": "C"}
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()


def say_number(n: int) -> str:
    if n >= 1000:
        return f"{say_number(n // 1000)} thousand" + (f" {'and ' if n % 1000 < 100 else ''}{say_number(n % 1000)}" if n % 1000 else "")
    if n >= 100:
        return f"{ONES[n // 100]} hundred" + (f" and {say_number(n % 100)}" if n % 100 else "")
    return ONES[n] if n < 20 else TENS[n // 10] + (f"-{ONES[n % 10]}" if n % 10 else "")


def slug(name):
    return re.sub(r"\W+", "_", name.lower()).strip("_")


def blocks(path: Path):
    """(kind, address, raw text) in order; kinds: chapter, a speaker's letter, ours, sums, table."""
    body = re.sub(r"<style>.*?</style>|<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    out, div, who = [], None, None
    for para in re.split(r"\n\s*\n", body):
        lines = [x for x in para.strip().split("\n") if x.strip()]
        while lines:
            x = lines[0]
            if x.startswith(":::"):
                m = re.search(r"\.(\w+)", x)
                div = m[1] if m else None
                lines.pop(0)
            elif x.startswith("# "):
                lines.pop(0)
            elif x.startswith("##"):
                out.append(("chapter", "", x.lstrip("# ")))
                lines.pop(0)
            elif x.startswith("!["):
                lines.pop(0)
            elif re.match(r"@", x):
                m = re.match(r"@(\w+) ([\d.]+)", x)
                who = (KIND[m[1]], m[2]) if m else who if not x.startswith("@-") else who
                lines.pop(0)
                if m or x.startswith(("@|", "@.")):
                    text = []
                    while lines and not lines[0].startswith((":::", "@")):
                        text.append(lines.pop(0))
                    if text:
                        out.append((*who, " ".join(text)))
            elif x.startswith(">"):
                text = []
                while lines and lines[0].startswith(">"):
                    text.append(lines.pop(0).lstrip("> "))
                for part in re.split(r"  +", " ".join(t or "  " for t in text)):
                    if part.strip():
                        out.append(("quote", "", part.strip()))
            elif x.startswith("|") and div == "grid":                 # a square of Hebrew letters: it is seen, not said
                lines.pop(0)
            elif x.startswith("|"):
                rows = []
                while lines and lines[0].startswith("|"):
                    rows.append([c.strip() for c in lines.pop(0).strip().strip("|").split("|")])
                out.append(("table", "", [r for r in rows if not all(re.fullmatch(r"[:\s-]*", c) for c in r)]))
            elif div == "heshbon":
                m = re.match(r"- \*\*([\d,]+)\*\* = (.*)", x)
                if not m:
                    out.append(("ours", "", x.lstrip("- ")))
                else:
                    out.append(("sums", m[1], [y.strip() for y in m[2].split(" · ")]))
                lines.pop(0)
            else:
                text = [lines.pop(0)]
                while lines and not lines[0].startswith((":::", "@", ">", "|", "!", "#", "- ")):
                    text.append(lines.pop(0))
                out.append(("ours", "", " ".join(text)))
    # a quotation of several paragraphs carries its address at its end
    at = None
    for i in range(len(out) - 1, -1, -1):
        k, a, t = out[i]
        if k == "quote":
            m = re.findall(r"\{\{(\w+) ([\d.]+)(?:-[\d.]+)?\}\}", t)
            at = m[-1] if m else at
            out[i] = ("R" if at and at[0] == "moreh" else {"moreh": "R", **KIND}.get(at[0], "Q") if at else "Q", at[1] if at else "", t)
        else:
            at = None
    return out


class Pamphlet:
    def __init__(self, conf: Path):
        self.conf, self.c = conf, yaml.safe_load(conf.read_text(encoding="utf-8"))
        self.left, self.used, self.refs, self.chapter = [], set(), {}, None

    def clean(self, t: str) -> str:
        """The words as they are said; each Hebrew word is kept as ⟦Hebrew|its English⟧ before the word of its English."""
        for i, (a, b) in enumerate(self.c.get("as") or []):
            if a in t:
                self.used.add(i)
                t = t.replace(a, b)
        t = re.sub(r"\]\{he=\"[^\"]*(?:\"[^\"}]*)*?\"(?: at=\"[^\"]*\")?\}", "", t)
        t = re.sub(r"\[(?=“)", "", t)
        for w, a in re.findall(r"\{\{(\w+) ([\d.]+)(?:-[\d.]+)?\}\}", t):
            self.ref(w, a)
        t = re.sub(r"\s*\{\{[^}]*\}\}", "", t)
        def paren(m):
            if re.search(r"\d", m[1]) and not re.search("[א-ת]", m[1]):
                self.ref("verse", m[1])
                return ""
            return m[0]
        t = re.sub(r"\s*\(([^()]*)\)", paren, t)
        t = re.sub(r"\*\*(.+?)\*\*", lambda m: m[1][:1].upper() + m[1][1:], t).replace("*", "")
        g = self.c.get("gloss") or {}
        def mark(h, e):
            return f"⟦{h.strip(' ,')}|{g.get(h.strip(' ,'), e).strip(' ,.;:“”‘’')}⟧"
        t = re.sub(rf"({H})\s*\(([^()א-ת]+)\)", lambda m: mark(m[1], m[2]) + m[2], t)
        t = re.sub(rf"({H}), (“[^”]+”)", lambda m: mark(m[1], m[2]) + m[2], t)
        t = re.sub(rf"(“[^“”]+”|[\w’-]+)([,.]?)\s*\(({H})\)", lambda m: mark(m[3], m[1]) + m[1] + m[2], t)
        t = re.sub(r"(⟧“[^”]+),”", r"\1”", t)                                   # “image,” in apposition to its Hebrew: the comma goes with it
        bare = re.sub(r"⟦[^⟧]*⟧", "", t)
        if re.search("[א-ת⟨⟩×÷=]", bare):
            self.left.append(re.sub(r"\s+", " ", t))
        t = re.sub(r"^…\s*|\s*…$", "", t.strip())
        t = re.sub(r"\s+([,.;:?!])", r"\1", re.sub(r"\s+", " ", t)).replace(" …", "…")
        t = re.sub(r"\(([^()]*)\)", r"\1", t)
        return re.sub(r"^(“?)([a-z])", lambda m: m[1] + m[2].upper(), t)

    def ref(self, w, a):
        r = self.refs.setdefault(self.chapter, [])
        if w == "verse":
            x = a
        else:
            n = a.split(".")
            x = {"moreh": "introduction to the Guide" if n[0] == "0" else f"Guide {n[0]}:{n[1] if len(n) > 1 else ''}".replace(":0", ", introduction"), "nefesh": f"Life of the Soul, secret {n[0]}", "sitrei": f"Secrets of the Torah {n[0]}"}.get(w)
        if x and x not in r:
            r.append(x)

    def pieces(self):
        out = []
        for k, at, raw in blocks(ROOT / self.c["of"]):
            if k == "chapter":
                self.chapter = re.sub(r"⟦[^⟧]*⟧", "", self.clean(raw)).strip()
                self.refs.setdefault(self.chapter, [])
                out.append(("chapter", "", self.chapter))
            elif k == "sums":
                rows = []
                for y in raw:
                    m = re.match(rf"({H})\s*\((.+)\)(: the same letters)?$", y)
                    if not m:
                        self.left.append(f"sum: {y}")
                        continue
                    rows.append((m[1], (m[2] if not re.search(r"\d", m[2]) else (self.c.get("gloss") or {}).get(m[1], m[2])) + (", the same letters" if m[3] else "")))
                n = int(at.replace(",", ""))
                out.append(("sums", n, rows))
            elif k == "table":
                out.append(("table", "", [[re.sub(r"⟦[^⟧]*⟧", "", self.clean(c)) for c in r] for r in raw]))
            else:
                if k in KIND.values() and at:
                    self.ref({v: a for a, v in KIND.items()}[k], at)
                if k == "R":
                    self.ref("moreh", at)
                out.append((k, at, self.clean(raw)))
        return out


SENT = re.compile(r"(?<=[.?!])(?=[”’]?\s)[”’]?\s+|(?<=[;:])\s+(?=⟦|\S)")


def sents(t, semis=False):
    """Sentences, a mark staying with what it stands before."""
    parts, last = [], 0
    for m in re.finditer(r"[.?!][”’]*\s+|;\s+" if semis else r"[.?!][”’]*\s+", t):
        parts.append(t[last:m.end()].strip())
        last = m.end()
    parts.append(t[last:].strip())
    return [p for p in parts if p]


bare = lambda s: re.sub(r"⟦[^⟧]*⟧", "", s)                                      # noqa: E731
wc = lambda s: len(re.findall(r"[\w’'-]+", bare(s)))                            # noqa: E731
norm = lambda s: re.findall(r"[a-z0-9]+", bare(s).lower().replace("’", ""))     # noqa: E731


def cue(s):
    """The words as the picture hears them (narration_ear.Said.at): parted at spaces, a hyphen or an apostrophe within."""
    return [w for w in (re.sub(r"[^\w’]", "", w).lower() for w in bare(s).split()) if w]


def count_before(hay, needle):
    """How many times the words stand in hay."""
    a, b = cue(hay), cue(needle)
    return sum(a[i:i + len(b)] == b for i in range(len(a) - len(b) + 1))


def build(conf: Path):
    p = Pamphlet(conf)
    ps = p.pieces()
    hand = list(p.c.get("pictures") or [])
    said = p.c.get("tables") or {}                                              # {its first words: how the table is said}: one of letters and hours
    for i, (k, at, t) in enumerate(ps):
        if k == "table":
            for a, b in said.items():
                if a in str(t):
                    ps[i] = ("ours", "", p.clean(b))
                    p.left[:] = [x for x in p.left if x not in [y for r in t for y in r]]
    # one list of sentences, each with its piece
    S = []
    for i, (k, at, t) in enumerate(ps):
        if k in ("chapter", "sums", "table"):
            S.append(dict(k=k, at=at, t=t, i=i, pic=None))
        else:
            S += [dict(k=k, at=at, t=s, i=i, pic=None) for s in sents(t, p.c.get("semicolons", False))]
    start = 0
    for h in hand:
        a = next((n for n in range(start, len(S)) if isinstance(S[n]["t"], str) and S[n]["k"] != "chapter" and " ".join(norm(h["at"])) in " ".join(norm(S[n]["t"]))), None)
        if a is None:
            p.left.append(f"picture {h['name']}: no sentence after the one before it has “{h['at']}”")
            continue
        to = h.get("to", h["at"])
        z = next((n for n in range(a, len(S)) if isinstance(S[n]["t"], str) and " ".join(norm(to)) in " ".join(norm(S[n]["t"]))), None)
        if z is None:
            p.left.append(f"picture {h['name']}: no “{to}”")
            continue
        for n in range(a, z + 1):
            S[n]["pic"] = ("hand", h["name"], h["shows"])
        start = z + 1
    # the ready ones: the Hebrew words of a piece, where no hand picture stands
    n = 0
    auto = {}
    while n < len(S):
        s = S[n]
        if s["k"] == "sums":                                                    # said in any case, also where a hand picture stands over it (2027-01-01: three sums were lost under one, and "sums 462" was said)
            s["text"], s["k2"] = f"{say_number(s['at']).capitalize()}: {'; '.join(e for _, e in s['t'])}.", "ours"
        elif s["k"] == "table":
            s["text"], s["k2"] = " ".join("; ".join(f"{h}: {c}" if h else c for h, c in zip(s["t"][0], r) if c) + "." for r in s["t"][1:]), "ours"
        if s["pic"] or s["k"] in ("chapter",):
            n += 1
            continue
        if s["k"] == "sums":
            name = "sum " + str(s["at"]) + " " + " ".join(norm(s["t"][0][1])[:4])
            while name in auto:
                name += " again"
            s["pic"], auto[name] = ("auto", name, f"the letters of {len(s['t'])} phrases are counted, and each comes to {s['at']}"), ("sums", s)
        elif s["k"] == "table":
            head, rows = s["t"][0], s["t"][1:]
            name = "table " + " ".join(norm(" ".join(head))[:7])
            while name in auto:
                name += " again"
            s["pic"], auto[name] = ("auto", name, "the table of the pamphlet, each line as it is said"), ("table", s)
        elif "⟦" in s["t"]:
            z = n
            while z + 1 < len(S) and S[z + 1]["i"] == s["i"] and not S[z + 1]["pic"] and ("⟦" in S[z + 1]["t"] or (z + 2 < len(S) and S[z + 2]["i"] == s["i"] and "⟦" in S[z + 2]["t"])):
                z += 1
            ms = [m for q in S[n:z + 1] for m in re.findall(r"⟦([^|]*)\|([^⟧]*)⟧", q["t"])]
            name = "the letters of " + " ".join(norm(ms[0][1])[:6])
            while name in auto:
                name += " again"
            for q in S[n:z + 1]:
                q["pic"] = ("auto", name, f"{len(ms)} Hebrew word(s) of the line stand as they are named; letters they share are lit")
            auto[name] = ("words", S[n:z + 1])
            n = z
        n += 1
    # the narration
    out, now, last = [], None, None
    for s in S:
        if s["k"] == "chapter":
            if now:
                out.append("[dark]")
                now = None
            out.append("# " + s["t"])
            last = None
            continue
        if s["pic"] != now:
            if now and not s["pic"]:
                out.append("[dark]")
            if s["pic"]:
                out.append(f"[picture: {s['pic'][1]} | {s['pic'][2]}]")
            now, last = s["pic"], None
        text = bare(s.get("text", s["t"] if isinstance(s["t"], str) else ""))
        k = s.get("k2", s["k"])
        if last == (s["i"], k):
            out[-1] += " " + text
        else:
            out.append((f"{k} {s['at']}: " if k != "ours" else "") + text)
        last = (s["i"], k)
    if now:
        out.append("[dark]")
    for x in out:                                                               # nothing of the script's own is ever said, and no piece is empty
        if re.match(r"(?:sums|table|quote)\b", x) or not wc(re.sub(r"^[A-Z] [\d.]*: ", "", x)) and x != "[dark]":
            p.left.append(f"not words of the pamphlet: {x[:60]}")
    words = sum(wc(x) for x in out if not x.startswith(("#", "[")))
    head = f"---\ntitle: {p.c['title']}\nmode: pamphlet      # word for word from {p.c['of']}; written by scripts/pamphlet-narration.py {conf.relative_to(ROOT)}, never by hand\n---\n\n"
    for i, (a, _) in enumerate(p.c.get("as") or []):
        if i not in p.used:
            p.left.append(f"as: not in the pamphlet: {a}")
    return p, head + "\n\n".join(out) + "\n", auto, words, sum(x.startswith("[picture") for x in out)


def module(kind, data):
    """The file of a ready picture: a class of animation/parts.py with its data."""
    top = '"""Written by scripts/pamphlet-narration.py; never by hand."""\nimport sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parents[4]))\n'
    if kind == "sums":
        said = data["text"].split(": ", 1)[1]
        rows, seen = [], ""
        for (h, e), part in zip(data["t"], [x for x in re.split(r"; ", said.rstrip("."))]):
            rows.append((h, e, part, count_before(seen, part) + 1))
            seen += " " + part
        assert len(rows) == len(data["t"])
        return top + f"from animation.parts import Sums\n\n\nclass Picture(Sums):\n    N = {data['at']}\n    ROWS = {rows!r}\n"
    if kind == "table":
        rows, seen, cues = data["t"], "", []
        for r in rows[1:]:
            line = []
            for h, c in zip(rows[0], r):
                if not c:
                    line.append(None)
                    continue
                at = f"{h} {c}".strip()
                line.append((at, count_before(seen, at) + 1))
                seen += " " + at
            cues.append(line)
        return top + f"from animation.parts import Table\n\n\nclass Picture(Table):\n    ROWS = {rows!r}\n    CUES = {cues!r}\n"
    rows, seen = [], ""
    for s in data:
        for x in re.split(r"(⟦[^⟧]*⟧)", s["t"]):
            m = re.match(r"⟦([^|]*)\|([^⟧]*)⟧", x)
            if not m:
                seen += " " + x
                if rows and rows[-1][2] is None:
                    said = " ".join(cue(x)[:3])
                    if said:
                        rows[-1][2] = said
                        rows[-1][3] = count_before(seen, said) if count_before(x, said) == 1 else count_before(seen, said) - count_before(x, said) + 1
            else:
                if rows and rows[-1][2] is None:
                    rows[-1][2] = "?"
                rows.append([m[1], m[2], None, 1])
    return top + f"from animation.parts import Words\n\n\nclass Picture(Words):\n    ROWS = {[tuple(r) for r in rows]!r}\n"


def main():
    conf = Path(sys.argv[1]).resolve()
    p, text, auto, words, pics = build(conf)
    md = conf.with_suffix(".md")
    if "--check" in sys.argv:
        bad = p.left + ([] if md.exists() and md.read_text(encoding="utf-8") == text else [f"{md.name} is not the pamphlet as it stands: run the script again"])
        print("\n".join(f"ERROR {x}" for x in bad) or f"{md.name}: word for word, {words} words, {pics} pictures")
        sys.exit(bool(bad))
    md.write_text(text, encoding="utf-8")
    folder = conf.parent / p.c.get("folder", conf.stem)
    folder.mkdir(exist_ok=True)
    for f in folder.glob("*.py"):
        if "never by hand" in f.read_text()[:400]:
            f.unlink()
    for name, (kind, data) in auto.items():
        (folder / f"{slug(name)}.py").write_text(module(kind, data), encoding="utf-8")
    for h in p.c.get("pictures") or []:                      # `class:` of hand.py beside this yaml's folder, or `again:` [file, class, cues, labels] of another video
        top = f'"""{h["name"]}. Written by scripts/pamphlet-narration.py from {conf.name}; never by hand."""\n'
        if h.get("again"):
            f, c, *rest = h["again"]
            top += f"import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parents[4]))\nfrom animation.parts import again\n\nPicture = again({f!r}, {c!r}, {', '.join(repr(r) for r in rest) or '{}'})\n"
        else:
            top += f"import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).resolve().parents[1]))\nfrom {h.get('from', 'hand')} import {h['class']} as Picture  # noqa: E402,F401\n"
        (folder / f"{slug(h['name'])}.py").write_text(top, encoding="utf-8")
    (conf.with_suffix(".sources.yaml")).write_text(yaml.safe_dump(p.refs, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print("\n".join(f"LEFT {x[:300]}" for x in p.left))
    print(f"{md.relative_to(ROOT)}: {words} words, {pics} pictures ({len(auto)} ready ones), {len(p.left)} left to say")


if __name__ == "__main__":
    main()
