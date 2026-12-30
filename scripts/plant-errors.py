#!/usr/bin/env python3
"""Plant known errors in a throwaway copy of the repo and see which of them the checks catch.

    python scripts/plant-errors.py            # about half a minute; the working copy is not touched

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
TWO = "שני העניינים אמת."                              # the end of an explanation in 4.2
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
    ("a book that praises itself", "script", "en", 4, "In this parable the son", "This book explains every word in full. In this parable the son"),
    ("a translation that says the opposite", "reader", "en", 4, "but no twin sister was born with Seth", "and a twin sister was born with Seth too"),
    ("a clause of the source dropped in the translation", "reader", "en", 4, " and his seed and his strength", ""),
    ("a term read in its common sense", "reader", "en", 4, "And you must know that he made these sons ready", "And you must know that he invited these sons"),
    ("an explanation made up, and fluent", "reader", "he", 4, TWO, "ההר מרמז על הדמיון, והצור על הזיכרון."),
]
KUNTRES = "discourses/011-sodot-hamoreh/kuntresim"     # the wording explained: scripts/check-explained.py
BARE = "::: {.biur}\n**מנהיג ונהוג**: בכל זוג, האחד מוביל והשני מובל: הצורה את החומר.\n\n**במורגש**: בזוג שהעין רואה, איש ואשתו.\n:::\n"
TRIALS += [
    ("an explanation that says the text again", "script", KUNTRES, 1, "**ישכנו**: מלשון נשיכה.", "**ישכנו**: אם ישכנו הנחש לא ימיתנו."),
    ("a wording explained that the text does not have", "script", KUNTRES, 1, "**זך**: צלול.", "**טהור מכל סיג**: צלול."),
    ("a passage with nothing in it explained", "script", KUNTRES, 1, BARE, ""),
]
GATES = [                                              # a command, and whether the hook must stop it to ask
    ("git push origin HEAD:main", True), ("bash scripts/deploy-site.sh", True),
    ("gh api -X POST repos/o/r/merges -f base=main -f head=x", True), ("git push origin a-branch", False),
]


def main() -> int:
    copy = Path(tempfile.mkdtemp(prefix="plant-")) / "repo"
    env = {**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"}
    subprocess.run(["git", "worktree", "add", "--detach", "-q", str(copy), "HEAD"], cwd=ROOT, env=env, check=True)
    for f in ("scripts/check-section.py", "scripts/check-explained.py", "scripts/build-course-he.py", "scripts/tanakh.py", "sources/chazal/bavli.he.json", f"{BOOK}/he/book.yaml", "prompts/self-description.yaml", ".claude/hooks/guard.py"):      # the checks as they stand now
        (copy / f).write_bytes((ROOT / f).read_bytes())

    def run(*a: str, **k) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, *a], cwd=copy, capture_output=True, text=True, **k)

    wrong = 0
    try:
        for what, who, ed, n, old, new in TRIALS:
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
        for command, stop in GATES:
            ev = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": command}}
            asked = '"ask"' in run(".claude/hooks/guard.py", input=json.dumps(ev)).stdout
            wrong += asked != stop
            print(f"{'asked' if asked else 'let by':9} {command}" + ("" if asked == stop else "   WRONG"))
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", str(copy)], cwd=ROOT)
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
