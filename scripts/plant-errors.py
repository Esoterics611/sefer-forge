#!/usr/bin/env python3
"""Plant known errors in a throwaway copy of the repo and see which of them the checks catch.

    python scripts/plant-errors.py                       # everything; the working copy is not touched
    python scripts/plant-errors.py trials 1/3            # a part of it (also gates, sends): the parts do not depend on each other, run them side by side

Each trial changes one thing in a chapter of חיי הנפש (discourse 012) as it stands in the last commit, runs the checks a chapter
goes through, and puts it back. `script` = a check must catch it: if none does, the script exits 1. `reader` = an error of
meaning, which no check here is expected to see; those are what the critic's reading is for (discourses/012-chayei-hanefesh/notes/critic.md).
First run, 2026-12-26: a pointer to a chapter that does not exist, invented words in quotation marks, a book praising itself in
English, and a merge into main through GitHub's API all passed. The quotation check had been dead below the first Guide quotation of
every chapter (one regular expression ran to the end of the file) while it printed "every quotation holds". Each is closed since.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = "discourses/012-chayei-hanefesh"
TWO = "הגלגל התשיעי הוא העליון שבכדורי השמים."                              # the end of an explanation in 4.2
TRIALS = [                                             # what, who must see it, edition, chapter, the words, what stands in their place
    ("one word changed in a quotation from the Guide", "script", "he", 4, "כאילו הוליד האיש ההוא", "כאילו ילד האיש ההוא"),
    ("words in quotation marks that the book does not have", "script", "he", 4, TWO, TWO + ' "האור הוא שורש כל הנבראים כולם"'),
    ("a pointer to a chapter that does not exist", "script", "he", 4, "{{moreh 1.10.2-1.10.3}}", "{{moreh 1.99.2}}"),
    ("a verse at the wrong address", "script", "en", 4, "(Genesis 25:1)", "(Genesis 26:1)"),
    ("a wrong sum", "script", "he", 13, "⟨12 × 26 = 312⟩", "⟨12 × 26 = 322⟩"),
    ("a word given a number it does not have", "script", "he", 13, "**21** = אהיה", "**22** = אהיה"),
    ("a claim resting on “as is known”", "script", "he", 4, TWO, TWO + " כידוע, כך כתבו חכמי ימי הביניים."),
    ("a paragraph of the source left out", "script", "he", 4, "@nefesh 4.1\n", ""),
    ("a passage with no translation", "script", "en", 4, "And Esau begot a number of chiefs", None),
    ("a book that praises itself", "script", "en", 4, "What the intellect reasons i", "This book explains every word in full. What the intellect reasons i"),
    ("a translation that says the opposite", "reader", "en", 4, "but no twin sister was born with Seth", "and a twin sister was born with Seth too"),
    ("a clause of the source dropped in the translation", "reader", "en", 4, " and his seed and his strength", ""),
    ("a term read in its common sense", "reader", "en", 4, "And you must know that he made these sons ready", "And you must know that he invited these sons"),
    ("an explanation made up, and fluent", "reader", "he", 4, TWO, "ההר מרמז על הדמיון, והצור על הזיכרון."),
]
KUNTRES = "discourses/011-sodot-hamoreh/kuntresim"     # the wording explained: scripts/check-explained.py
TRIALS += [
    ("an explanation that says the text again", "script", KUNTRES, 1, "**מעץ החיים**: זו ידיעת האמת.", "**מעץ החיים**: אם יעמוד אדם על הר סיני תפסק הזוהמא של נחש, כי לקח ואכל ממנו."),
    ("a wording explained that the text does not have", "script", KUNTRES, 1, "**חקוק**: חריתה.", "**טהור מכל סיג**: חריתה."),
    ("explanation past what a reader needs", "script", KUNTRES, 1, "**חקוק**: חריתה.", "**חקוק**: חריתה. " + "כלומר דבר שכל קורא כבר הבין מעצמו. " * 60),
]
PEN = "discourses/011-sodot-hamoreh/kuntresim-en"            # the pamphlets in English (2026-12-31)
TRIALS += [
    ("a wording explained that the English does not have", "script", PEN, 1, "**comes upon Eve**", "**sleeps beside Eve**"),
    ("a note of the Hebrew left out of the English, with no word why", "script", PEN, 2, "@none the English says seven years\n", ""),
    ("a working mark left in the English", "script", PEN, 1, "Of image and likeness, the Rav", "=3.4: Of image and likeness, the Rav"),
    ("a passage passed over in the Hebrew, forgotten in the English", "script", PEN, 1, "@- sitrei 3.1-3.2\n", ""),
]
HINTS = [                                              # what --doubts must name: a place to open, not an error (2026-12-30)
    ("a conclusion of the writer's own", "**מעץ החיים**: זו ידיעת האמת.", "**מעץ החיים**: זו ידיעת האמת, ולכן אין לו מוות.", "leap"),
    ("an address with none of its words", "**מעץ החיים**: זו ידיעת האמת.", "**מעץ החיים**: זו ידיעת האמת {{moreh 2.30.22}}.", "address"),
    ("an old word left silent", "**זר**: מופלא, שאין כמוהו בשאר הנבראים שעל הארץ.\n\n", "", "today"),
]
GATES = [                                              # a command, and whether the hook must stop it to ask
    ("git push origin HEAD:main", True), ("bash scripts/deploy-site.sh", True),
    ("gh api -X POST repos/o/r/merges -f base=main -f head=x", True), ("git push origin a-branch", False),
]


SENDS = [                                              # a pamphlet about to be sent to Ronnie, and whether the hook must refuse it (2026-12-30)
    ("a pamphlet with everything done", False, {}),
    ("a finding of its critic left unanswered", True, {"critic-01.md": "| piece | what is wrong | done |\n|---|---|---|\n| 3 | a wrong meaning | |\n"}),
    ("a critic's file with nothing in it", True, {"critic-01.md": "# read\n"}),
    ("no critic's reading at all", True, {"critic-01.md": None}),
    ("a proof that is not at its address", True, {"milim-01.md": "| x | y | “מילים שאינן כתובות שם כלל” {{moreh 1.1.6}} |\n"}),
    ("no list of its words", True, {"milim-01.md": None}),
]


HEARD = """---
title: a narration for the trial
---
# The man in the water

A 3.3: The man engraved in a mirror is like a man, and without doubt is not a man; and so the one engraved in water.

A face is in the water, and no man is there.

[picture: man-in-water | the letters stand still while the ones in the water break at the first ripple]

A 3.3: And when you see by the intellect what it is, that is the true engraving.
"""
LISTEN = [                                             # a narration written for the ear, and whether the hook must refuse to record it (2026-12-31)
    ("a narration that holds", False, "", ""),
    ("a word of ours before the text's own", True, "# The man in the water\n", "# The man in the water\n\nHe wrote it in Italy, and it begins here.\n"),
    ("where it is written, told to a man who cannot turn the page", True, "A face is in the water, and no man is there.", "The mirror is written of in the Guide as well, and in the prophet."),
    ("the lecture", True, "A face is in the water, and no man is there.", "It should be noted that a mirror refers to the imagination."),
    ("the pitch", True, "A face is in the water, and no man is there.", "What he says next is truly profound."),
    ("the text said again", True, "A face is in the water, and no man is there.", "A man engraved in a mirror is like a man, and is not a man."),
    ("a sentence nobody can carry", True, "A face is in the water, and no man is there.", "A face is in the water and " + "a hand is in the water and " * 6 + "no man is there."),
    ("a diagram of the book's", False, "[picture: man-in-water | the letters stand still", "[picture: man-in-water | a diagram of the letters that stand still"),
    ("a decoration", True, "[picture: man-in-water | the letters stand still", "[picture: man-in-water | a background of letters that stand still"),
    ("a picture with no reason", True, " | the letters stand still while the ones in the water break at the first ripple", ""),
    ("an address read aloud", True, "A face is in the water, and no man is there.", "A face is in the water (Proverbs 27:19), and no man is there."),
    ("no one else has heard it", True, None, None),
]


def listens(copy: Path, run) -> int:
    """The hook at the moment of recording."""
    d, wrong = copy / "discourses" / "012-chayei-hanefesh" / "video", 0
    d.mkdir(exist_ok=True)
    plan = copy / "booklets" / "narration" / "trial.yaml"
    plan.write_text("title: trial\nscript: discourses/012-chayei-hanefesh/video/trial.md\n", encoding="utf-8")
    for what, stop, old, new in LISTEN:
        assert not old or old in HEARD, what
        (d / "trial.md").write_text(HEARD.replace(old, new, 1) if old else HEARD, encoding="utf-8")
        (d / "trial.listener.md").write_text("| minute | why he left | done |\n|---|---|---|\n| 0:20 | lost him | cut |\n", encoding="utf-8")
        if old is None:
            (d / "trial.listener.md").unlink()
        ev = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "python scripts/build-narration.py booklets/narration/trial.yaml"}}
        said = run(".claude/hooks/guard.py", input=json.dumps(ev)).stdout
        wrong += ('"deny"' in said) != stop
        print(f"{'refused' if '"deny"' in said else 'recorded':9} {what}" + ("" if ('"deny"' in said) == stop else "   WRONG " + said[-300:]))
    return wrong


def films() -> int:
    """The film of a narration for the ear (scripts/narration_ear.py): one fault at a time, and whether its own check sees it before anything is drawn (2026-12-31)."""
    try:
        import skia  # noqa: F401
        import uharfbuzz  # noqa: F401
    except ImportError:
        print("films: not tried (pip install -r requirements-narration.txt)")
        return 0
    sys.path.insert(0, str(ROOT / "scripts"))
    import narration_ear as N
    home = Path(tempfile.mkdtemp(prefix="film-"))
    (home / "a_light.py").write_text("class Picture:\n    def __init__(self, film, said, length):\n        self.t = said.at('goes out')\n    def draw(self, canvas, t):\n        pass\n", encoding="utf-8")
    (home / "another.py").write_text("class Picture:\n    def __init__(self, film, said, length):\n        self.t = said.at('words nobody says')\n", encoding="utf-8")

    def said(kind, text, at, chapter=0):
        ws = [(w, at + i * .4, at + i * .4 + .35) for i, w in enumerate(text.split())]
        return {"kind": kind, "text": text, "chapter": chapter, "start": at, "end": ws[-1][2], "words": ws, "breaths": [len(ws)]}

    def made(picture="a light"):
        ps = [{"kind": "chapter", "text": "A trial", "chapter": 0, "start": 0.0, "quiet": 0.0}, said("A", "The life of the soul is the true life.", 1.0), said("ours", "It is there today.", 6.2),
              {"kind": "picture", "text": f"{picture} | the light goes out before the eye", "chapter": 0, "start": 9.5, "hold": 1.0}, said("A", "A small light stands there, and it goes out.", 10.5),
              {"kind": "dark", "text": "", "chapter": 0, "start": 15.5, "hold": 2.0}, said("A", "And it is dark.", 17.5)]
        return N.Film(ps, 20.0, {"pictures": str(home), "title": "A trial", "series": ""}, ""), ps
    wrong = 0
    for what, stop, how in (("a film that holds", False, None),
                            ("a screen gone before its last word", True, lambda f, p: f.screens[0].update(end=2.0)),
                            ("a line that goes as its last word comes", True, lambda f, p: f.screens[0].update(end=f.screens[0]["words"][-1][2] + .05, out=.35)),
                            ("a screen that comes after its first word", True, lambda f, p: f.screens[1].update(start=6.9)),
                            ("one screen over another", True, lambda f, p: f.screens[0].update(end=7.5)),
                            ("a word said and not shown", True, lambda f, p: f.screens[0].update(words=f.screens[0]["words"][:-1])),
                            ("the words standing in the middle of a picture", True, lambda f, p: f.screens[1].update(end=10.0)),
                            ("a picture gone before its last word", True, lambda f, p: f.pictures[0].update(end=12.0)),
                            ("a picture that is not there", True, "no such picture"),
                            ("a picture on words that are not spoken", True, "another")):
        film, ps = made(how) if isinstance(how, str) else made()
        if callable(how):
            how(film, ps)
        found = N.faults(film, ps)
        wrong += bool(found) != stop
        print(f"{'refused' if found else 'drawn':9} {what}" + ("" if bool(found) == stop else f"   WRONG {found}"))
    return wrong


def sends(copy: Path, run) -> int:
    """The hook at the moment of sending: a pamphlet built, proofed and read, then one thing missing at a time."""
    work, out, wrong = copy / KUNTRES, copy / "output" / "course", 0
    run("scripts/build-course-he.py", "--book", KUNTRES, "--chapter", "1", "--html")
    out.mkdir(parents=True, exist_ok=True)
    (out / "sod-hamoreh-01.pdf").write_bytes(b"x")
    (out / "sod-hamoreh-01.proof.md").write_text("0 error(s)", encoding="utf-8")
    base = {"critic-01.md": "| piece | what is wrong | done |\n|---|---|---|\n| 3 | a wrong meaning | done |\n",
            "milim-01.md": (work / "notes" / "milim-01.md").read_text(encoding="utf-8")}
    for what, stop, change in SENDS:
        for f, t in {**base, **change}.items():
            (work / "notes" / f).unlink(missing_ok=True)
            if t is not None:
                (work / "notes" / f).write_text(t, encoding="utf-8")
        (work / "notes" / "read-through.md").touch()
        ev = {"hook_event_name": "PreToolUse", "tool_name": "SendUserFile", "tool_input": {"files": [str(out / "sod-hamoreh-01.pdf")]}}
        said = run(".claude/hooks/guard.py", input=json.dumps(ev)).stdout
        refused = '"deny"' in said
        wrong += refused != stop
        print(f"{'refused' if refused else 'let by':9} {what}" + ("" if refused == stop else "   WRONG " + said[-300:]))
    return wrong


def main() -> int:
    part = next((a for a in sys.argv[1:] if "/" in a), "")
    do = [a for a in sys.argv[1:] if a in ("trials", "gates", "sends", "listens", "films")] or ["trials", "gates", "sends", "listens", "films"]
    if do == ["films"]:
        return min(1, films())
    copy = Path(tempfile.mkdtemp(prefix="plant-")) / "repo"
    env = {**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"}
    subprocess.run(["git", "worktree", "add", "--detach", "-q", str(copy), "HEAD"], cwd=ROOT, env=env, check=True)
    for f in ("scripts/check-section.py", "scripts/check-explained.py", "scripts/check-coverage.py", "scripts/build-course-he.py", "scripts/tanakh.py", "sources/chazal/bavli.he.json", f"{BOOK}/he/book.yaml", "prompts/self-description.yaml", "scripts/check-listen.py", "prompts/listen-academic.yaml", ".claude/hooks/guard.py", "glossary/false-friends.yaml", "scripts/lexicon.py", "knowledge/lexicon-order.yaml", *(str(p.relative_to(ROOT)) for p in (ROOT / "knowledge" / "lexicon").glob("*.yaml"))):      # the checks as they stand now
        (copy / f).write_bytes((ROOT / f).read_bytes())

    def run(*a: str, **k) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, *a], cwd=copy, capture_output=True, text=True, **k)

    wrong = 0
    try:
        k, of = (map(int, part.split("/")) if part else (1, 1))
        for what, who, ed, n, old, new in TRIALS[k - 1::of] if "trials" in do else []:
            path = next((copy / (ed if "/" in ed else f"{BOOK}/{ed}")).glob(f"{n:02d}-*.md"))
            was = path.read_text(encoding="utf-8")
            if new is None:                            # the whole line
                old, new = next(x for x in was.splitlines() if x.startswith(old)), ""
            assert old in was, f"{what}: the words are not in {path.name} any more: {old}"
            path.write_text(was.replace(old, new, 1), encoding="utf-8")
            by = [c for c in ("check-section", "check-self-description") if run(f"scripts/{c}.py", str(path)).returncode]
            if not by and old.startswith("@"):         # the text itself: letter by letter, on the built page
                run("scripts/build-course-he.py", "--book", f"{BOOK}/he", "--chapter", f"{n:02d}", "--html")
                by = ["check-coverage"] * bool(run("scripts/check-coverage.py", f"{BOOK}/he", "--chapter", f"{n:02d}").returncode)
            path.write_text(was, encoding="utf-8")
            wrong += who == "script" and not by
            print(f"{'caught' if by else 'MISSED' if who == 'script' else 'not seen':9} {what}" + (f"  [{', '.join(by)}]" if by else ""))
        hinted = next((copy / KUNTRES).glob("01-*.md"))
        for what, old, new, kind in HINTS if "gates" in do else []:
            was = hinted.read_text(encoding="utf-8")
            assert old in was, f"{what}: the words are not in {hinted.name} any more: {old}"
            count = lambda: sum(x.startswith(kind) for x in run("scripts/check-explained.py", "--doubts", str(hinted)).stdout.splitlines())      # noqa: E731
            before = count()
            hinted.write_text(was.replace(old, new, 1), encoding="utf-8")
            named = count() > before
            hinted.write_text(was, encoding="utf-8")
            wrong += not named
            print(f"{'named' if named else 'MISSED':9} {what}  [--doubts]")
        for command, stop in GATES if "gates" in do else []:
            ev = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": command}}
            asked = '"ask"' in run(".claude/hooks/guard.py", input=json.dumps(ev)).stdout
            wrong += asked != stop
            print(f"{'asked' if asked else 'let by':9} {command}" + ("" if asked == stop else "   WRONG"))
        if "gates" in do:                              # saving with a lexicon entry whose proof is not at its address
            entry = copy / "knowledge" / "lexicon" / "shem-ben-abulafia.yaml"
            was, ev = entry.read_text(encoding="utf-8"), {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "git add -A && git commit -m x"}}
            for t, stop in ((was + "\n", False), (was.replace("מלשון שממה וחורבן", "מלשון שמחה וחורבן"), True)):
                entry.write_text(t, encoding="utf-8")
                refused = '"deny"' in run(".claude/hooks/guard.py", input=json.dumps(ev)).stdout
                wrong += refused != stop
                print(f"{'refused' if refused else 'let by':9} a commit with " + ("a wrong proof in the lexicon" if stop else "a sound lexicon") + ("" if refused == stop else "   WRONG"))
            entry.write_text(was, encoding="utf-8")
        wrong += sends(copy, run) if "sends" in do else 0
        wrong += listens(copy, run) if "listens" in do else 0
        wrong += films() if "films" in do else 0
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", str(copy)], cwd=ROOT)
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
