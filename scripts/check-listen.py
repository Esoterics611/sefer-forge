#!/usr/bin/env python3
"""Will a listener stay? A narration written for the ear, measured (skill `hold-the-listener`).

    python scripts/check-listen.py <narration.md>            # errors, notes, and the minutes of each chapter; exit 1 on an error
    python scripts/check-listen.py <narration.md> --listener # and: has one who did not write it heard it, and is every place he left answered?

Ronnie, 2026-12-31: "make sure the narration gets to the point and captures attention ... not optimized for AI academic completeness".
It counts what can be counted. Whether the thing grips is the listener's to say (the skill, step 5). The hook refuses a recording that fails here.

The file:
    ---
    title: ...
    minutes: 42
    ---
    # A chapter
    [picture: name | what it shows that the words cannot]        up from here; [dark] takes it away
    A 3.3: Abulafia's words, with their paragraph          R 0.10: the Rambam's, with their place in the Guide
    A line with no letter before it is ours.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BARE = 4           # minutes with no picture, from where the check says so
WPM = 163          # am_michael at 0.95, pauses in: 167 and 170 on two passages of this book (2026-12-31), 156 on the 2:25 of פדה בשלום with its notes
OPEN, OURS, LONG_OURS, LONG, SHARE, CHAPTER, START = 45, 45, 26, 40, 0.30, 5.5, 45       # the numbers: skill, "What the script holds"
SMALL = set("the a an and or of to in on at is are was were be been it its he his him she her they them their this that these those with as by for from not no who whom which what when".split())


def words(s: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9’'-]+", s)


def sentences(s: str) -> list[str]:
    return [x for x in re.split(r"(?<=[.!?:;])[”’\"']?\s+", s) if words(x)]


def read(path: Path) -> tuple[dict, list[dict]]:
    """The front matter, and the pieces: {kind: chapter | A | R | ours | picture | dark, at, text, line}."""
    raw = path.read_text(encoding="utf-8")
    head, body, shift = {}, raw, 0
    if raw.startswith("---"):
        _, h, body = raw.split("---", 2)
        head, shift = yaml.safe_load(h) or {}, h.count("\n")
    out, line = [], shift + 1
    for para in re.split(r"(\n\s*\n)", body):
        p = " ".join(re.sub(r"<!--.*?-->", "", para, flags=re.S).split())
        if p:
            m = re.match(r"([A-Z]) ([\d.]+): (.*)", p)      # A Abulafia, R the Rambam; other letters are named in the plan's `speakers:`
            kind, at, text = (m[1], m[2], m[3]) if m else ("ours", "", p)
            if p.startswith("#"):
                kind, text = "chapter", p.lstrip("# ")
            elif p.startswith("[picture:"):
                kind, text = "picture", p[9:].rstrip("]").strip()
            elif p == "[dark]":
                kind, text = "dark", ""
            elif not m and re.match(r"[A-Z]\b[^a-z]{0,8}:", p):
                kind = "bad"
            out.append({"kind": kind, "at": at, "text": text, "line": line})
        line += para.count("\n")
    return head, out


def talks(p: dict) -> bool:
    """Is it said aloud? ours, or a speaker's: one capital letter."""
    return p["kind"] == "ours" or (len(p["kind"]) == 1 and p["kind"].isupper())


def check(path: Path) -> tuple[list[str], list[str]]:
    head, pieces = read(path)
    if head.get("mode") == "pamphlet":           # read word for word (Ronnie, 2026-12-31): nothing in it is ours to turn; what is asked is that it is the pamphlet, exactly
        import subprocess
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "pamphlet-narration.py"), str(path.with_suffix(".yaml")), "--check"], capture_output=True, text=True)
        lines = (r.stdout + r.stderr).strip().splitlines()
        return ([x.removeprefix("ERROR ") for x in lines] or ["the pamphlet was not compared"]) if r.returncode else [], [] if r.returncode else lines
    explain = head.get("mode") == "explain"      # an explanation of what is on the screen (Ronnie, 2026-12-31: "a clear detailed English explanation ... matching the visual"): ours carries it; the lengths and the forms still hold
    forms = yaml.safe_load((ROOT / "prompts" / "listen-academic.yaml").read_text(encoding="utf-8"))
    err, note = [], []
    e = lambda p, s: err.append(f"line {p['line']}: {s}")      # noqa: E731
    spoken = [p for p in pieces if talks(p)]
    if not spoken:
        return ["nothing is said in it"], []
    first = spoken[0]
    if first["kind"] == "ours" or len(words(first["text"])) > OPEN:
        e(first, f"the opening: the text's own words, at most {OPEN} of them, before a word of ours")
    said, chapter_words, last = 0, {}, None
    name, fresh = "(before the first chapter)", False
    for p in pieces:
        k, t = p["kind"], p["text"]
        if k == "bad":
            e(p, "words with no address: A 3.3: ...")
        elif k == "chapter":
            name, fresh, last = t, True, None
        elif k == "picture":
            shows = t.partition("|")[2].strip()
            if len(words(shows)) < 6:
                e(p, "a picture with no reason: what does it show that the words cannot? if nothing, it goes")
            if re.search(r"\b(?:background|decorat\w+|stock|scene of)\b", t, re.I):         # the book's diagrams are welcome (Ronnie, 2026-12-31)
                e(p, "a decoration: it shows nothing; a picture shows the thing itself")
        if not talks(p):
            continue
        n = len(words(t))
        said += n
        chapter_words[name] = chapter_words.get(name, 0) + n
        if fresh and n > START:
            e(p, f"a chapter opens on {n} words; its first piece is at most {START}")
        fresh = False
        if re.search(r"[\u0590-\u05ff{}]|\([^)]*\d[^)]*\)|\(", t):
            e(p, "an address, a bracket or Hebrew letters in what is said aloud")
        for s in sentences(t):
            if len(words(s)) > (LONG_OURS if k == "ours" else LONG):
                e(p, f"a sentence of {len(words(s))} words: {' '.join(s.split()[:8])} ...")
        if k == "ours":
            if n > OURS:
                e(p, f"{n} words of ours in one piece (at most {OURS})")
            if last and last["kind"] == "ours" and not explain:
                e(p, "ours after ours: the text is waiting")
            for why, regs in forms.items():
                if explain and why.startswith("where it is written"):
                    continue
                for r in regs:
                    m = re.search(r, t, re.I)
                    if m:
                        e(p, f"{why.split(',')[0]}: “{m[0].strip()}”")
            if last:
                own, there = {w.lower() for w in words(t)} - SMALL, {w.lower() for w in words(last["text"])}
                if len(own) > 3 and len(own & there) / len(own) >= 0.6:
                    e(p, "says again what was just said")
        last = p
    ours = sum(len(words(p["text"])) for p in spoken if p["kind"] == "ours")
    share = head.get("ours", SHARE * 100) / 100                # `ours: 35` in the front matter, with its reason: a listener asked for words to be explained
    if ours / said > share + .005 and not explain:
        err.append(f"ours is {ours / said:.0%} of what is said (at most {share:.0%})")
    for c, n in chapter_words.items():
        note.append(f"{n / head.get('wpm', WPM):5.1f} min  {n:5} words  {c}")
        if n / head.get('wpm', WPM) > CHAPTER:
            err.append(f"“{c}” runs {n / head.get('wpm', WPM):.1f} minutes; past {CHAPTER} it is two")
    note.append(f"{said / head.get('wpm', WPM):5.1f} min  {said:5} words in all, ours {ours / said:.0%}, {sum(p['kind'] == 'picture' for p in pieces)} pictures")
    run, since = 0, None                 # the stretches with no picture: told, not refused (Ronnie, 2026-12-31: "I don't see so many illustrations")
    for p in [*pieces, {"kind": "picture", "text": ""}]:
        if p["kind"] == "chapter":
            name = p["text"]
        elif p["kind"] == "picture":
            if run / head.get("wpm", WPM) > BARE:
                note.append(f"{run / head.get('wpm', WPM):5.1f} min  with no picture, from “{since}”: is there a figure of the book for it?")
            run, since = 0, None
        elif talks(p):
            since = since or name
            run += len(words(p["text"]))
    pace = head.get("wpm", WPM)          # a reading with longer silences is slower: `wpm:` in the front matter, measured on its own recording (narration_ear.py prints it)
    if head.get("minutes") and abs(said / pace - head["minutes"] + 1) > 1.5:      # a minute for the title, the end and the pictures left alone
        err.append(f"{said / pace:.1f} minutes of speech for a video of {head['minutes']}: aim at {round((head['minutes'] - 1) * pace, -1):.0f} words")
    return err, note


def listener(path: Path) -> list[str]:
    """The reading by one who did not write it (<name>.listener.md): there, after the last change, every place answered."""
    f = path.with_name(path.stem + ".listener.md")
    if not f.exists():
        return [f"no one who did not write it has heard it ({f.name}; skill hold-the-listener, step 5)"]
    rows = [r for r in f.read_text(encoding="utf-8").splitlines() if r.startswith("|") and not re.match(r"\|[\s|:-]+$|\|\s*(?:place|minute|where)", r, re.I)]
    if not rows:
        return [f"{f.name}: nothing in it"]
    left = [r for r in rows if not r.rstrip().rstrip("|").split("|")[-1].strip()]
    return [f"{f.name}: {len(left)} place(s) where he left, unanswered"] if left else []


def main(argv: list[str]) -> int:
    path = Path(next(a for a in argv if not a.startswith("--")))
    err, note = check(path)
    err += listener(path) if "--listener" in argv and read(path)[0].get("mode") != "pamphlet" else []
    print("\n".join(note + [f"ERROR {x}" for x in err]))
    print(f"{path.name}: {len(err)} error(s)")
    return bool(err)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
