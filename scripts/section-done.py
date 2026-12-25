#!/usr/bin/env python3
"""A section of a tracked work is finished: check its chapter, mark it in the tracker, commit and push.

    python scripts/section-done.py <work folder> <section> [<section> ...] [--note "..."] [--no-commit]

--no-commit: several agents at work on one volume mark their sections; the one who leads them commits (discourse 012).

Refuses to mark a section whose chapter does not pass scripts/check-section.py and check-self-description.py. The state
is on the branch after every section, so a session that stops loses nothing (prompts/section-by-section.md).
"""
import fcntl
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*a: str) -> subprocess.CompletedProcess:
    return subprocess.run(a, cwd=ROOT, capture_output=True, text=True)


def main(argv: list[str]) -> int:
    commit, argv = "--no-commit" not in argv, [a for a in argv if a != "--no-commit"]
    note = argv[argv.index("--note") + 1] if "--note" in argv else ""
    argv = argv[:argv.index("--note")] if note else argv
    work, ids = Path(argv[0]).resolve(), argv[1:]
    for ch in sorted({int(i.split(".")[0]) for i in ids}):
        for f in work.glob(f"{ch:02}-*.md"):
            for s in ("check-section.py", "check-self-description.py"):
                r = run(sys.executable, f"scripts/{s}", str(f))
                if r.returncode:
                    print(f"NOT marked: {f.name}\n{r.stdout[-3000:]}{r.stderr[-800:]}")
                    return 1
    lock = open(work / "notes" / ".lock", "w")           # one at a time: two agents never write the tracker together
    fcntl.flock(lock, fcntl.LOCK_EX)
    p = work / "notes" / "sections.md"
    t = p.read_text(encoding="utf-8")
    for i in ids:
        t, n = re.subn(rf"^(\| {re.escape(i)} \|.*\| )[☐◐☑](?: [^|]*)? \|$", rf"\1☑ |", t, flags=re.M)
        if n != 1:
            print(f"no such section: {i}")
            return 1
    p.write_text(t, encoding="utf-8")
    if note:
        log = work / "notes" / "log.md"
        old = log.read_text(encoding="utf-8") if log.exists() else "# Log: what was done, and what was found on the way\n\n"
        log.write_text(old + f"- {date.today()} · {', '.join(ids)} · {note}\n", encoding="utf-8")
    rows = re.findall(r"^\| \d+\.\d+ \|.*$", t, flags=re.M)
    if not commit:
        print(f"{sum('☑' in x for x in rows)} of {len(rows)} sections checked")
        return 0
    run("git", "add", "-A")
    msg = (f"{work.name}: sections {', '.join(ids)}\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n"
           "Claude-Session: https://claude.ai/code/session_01Dc2LeDMPibYzJG8YyYUF45")
    c = run("git", "commit", "-q", "-m", msg)
    q = run("git", "push", "-q")
    rows = re.findall(r"^\| \d+\.\d+ \|.*$", t, flags=re.M)
    print(f"{sum('☑' in x for x in rows)} of {len(rows)} sections checked"
          + ("" if c.returncode == 0 else " · commit: " + (c.stdout + c.stderr)[-200:])
          + ("" if q.returncode == 0 else " · NOT pushed: " + q.stderr[-200:]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
