#!/usr/bin/env python3
"""The guard: hooks that protect a long work from the session doing it.

Ronnie, 2026-12-23: "you have a tendency to hallucinate, make decisions on your own without asking, and not
updating, sinking into long uncommunicated work on the wrong track. Put hooks or something to protect yourself
from yourself ... I want this also in the repo for good." The rules: CLAUDE.md, "Guard against yourself".

What each event does (.claude/settings.json):
- UserPromptSubmit   restates the four rules in a few lines, at every message of his.
- PostToolUse (all)  silence: after QUIET tool calls with no word to him, says to stop and tell him where the work
                     stands. Invention: a chapter of a tracked work (a folder with notes/sections.md) that changed, by
                     any tool, the shell too, is checked at once (scripts/check-section.py) and its errors handed back.
- PreToolUse (Bash)  a commit while the lexicon has errors is refused (its entries may be written from the shell, unseen by check-lexicon.py).
                     Decisions that are his: publishing the site, pushing to or merging into main, a price or a payment
                     link: he is asked each time.
                     Track: every LONG tool calls since his last message, his own last words are set before Claude again.
                     Too much at once: more than BIG characters added to a chapter since its tracker was last touched.
                     "Done": a task marked completed must name the check that proved it. Knowledge: SECTIONS sections
                     checked and nothing given to the lexicon. Works that are not to change (KEEP): any change is reported.
- PreToolUse (Bash)  a narration written for the ear (`script:` in its plan) is not recorded while scripts/check-listen.py has an error in it or its listener was not
                     answered; PostToolUse: a narration under discourses/*/video/ is measured the moment it changes (Ronnie, 2026-12-31).
- PreToolUse (files) a file under KEEP is not edited without asking him.
- PreToolUse (send)  a PDF of output/ goes to him only with a proof (scripts/proof-pdf.py) made after it, at 0 errors; a volume
                     of a work also with no block of the source over 60 words, whole (scripts/check-coverage.py), and with the
                     reading of its pages written down after the last change (notes/read-through.md); a pamphlet that explains the
                     wording also with its words' proofs found (notes/milim-NN.md) and every finding of a reader who did not write
                     it answered (notes/critic-NN.md). The copy kept in a work's pdf/ is held to the same.
- SessionStart       (also after the context is compacted) where each tracked work stands, its next section, and what waits
                     for his decision.
- Stop               a chapter changed and its tracker did not: the turn does not end until the tracker says where it stands.
It cannot see a wrong idea, or a choice made silently: those rest on the rules.
"""
import json
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STATE = ROOT / ".claude" / "state" / "guard.json"
LONG, BIG, SECTIONS = 40, 5000, 3
KEEP = ("discourses/009-chochmat-hatzeruf/course/edition/", "discourses/009-chochmat-hatzeruf/course/he/")
QUIET = 12                                              # tool calls without a word to him
RULES = ("Guard (Ronnie, 2026-12-23; CLAUDE.md, Guard against yourself): 1. Nothing from memory: every claim at an "
         "address, in the lexicon, or computed; what is not found is left out or said to be missing. 2. A choice that is "
         "his (scope, text, wording he set, what is cut, publishing) is asked, not made; a button Claude worded is not his approval to publish. 3. Tell him where the work stands "
         "as it goes, in a line or two, also what went wrong; done means checked. 4. Small sections, one at a time, "
         "the tracker kept current. 5. While writing, only the writing: small fixes and the look go to notes/fixes.md and are "
         "done together at the end; an error of meaning is corrected at once. 6. Easy to read is the whole point: a source text "
         "is broken where its thought turns, no piece over 60 words, a line between pieces only where it connects or explains. "
         "7. 'Checked', 'read', 'looked at' are said only of what was really done; before he gets it, every page is read at "
         "reading size. 8. Cut to the chase (2026-12-24): the teaching comes first, directly under the words it explains; no preface, "
         "no summary, no chapter lists, no notes on editions or parallels, nothing academic on the page; a line of ours only where it opens "
         "the meaning. 9. Before he gets a work that explains a text, one who did not write it reads it with the sources open, and each finding is "
         "answered (prompts/critic-reading.md). All of it, with the mistakes that made it: docs/guardrails.md; how it is built: docs/critical-review.md.")
HIS = re.compile(r"deploy-site\.sh|git\s+push\b[^\n;|&]*\b(?:main|master)\b|git\s+merge\b|/pulls/\d+/merge|/merges\b|dedications\.yaml")


def load() -> dict:
    try:
        return json.loads(STATE.read_text())
    except (OSError, ValueError):
        return {}


def save(d: dict) -> None:
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(d))


def quiet_calls(transcript: str) -> int | None:
    """Tool calls since Claude last wrote to him, or he to Claude."""
    try:
        lines = Path(transcript).read_text(encoding="utf-8", errors="ignore").splitlines()[-400:]
    except OSError:
        return None
    n = 0
    for line in reversed(lines):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        content = (e.get("message") or {}).get("content")
        if e.get("type") == "assistant" and isinstance(content, list):
            if any(c.get("type") == "text" and c.get("text", "").strip() for c in content):
                return n
            n += sum(c.get("type") == "tool_use" for c in content)
        elif e.get("type") == "user" and (isinstance(content, str) or (isinstance(content, list) and any(
                c.get("type") == "text" for c in content))):
            return n
    return n


def last_words(transcript: str) -> tuple[str, int]:
    """His last message, and the tool calls made since."""
    try:
        lines = Path(transcript).read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return "", 0
    n = 0
    for line in reversed(lines):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        c = (e.get("message") or {}).get("content")
        if e.get("type") == "assistant" and isinstance(c, list):
            n += sum(x.get("type") == "tool_use" for x in c)
        elif e.get("type") == "user":
            t = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c or [] if x.get("type") == "text")
            t = re.sub(r"<system-reminder>.*?</system-reminder>", "", t, flags=re.S).strip()
            if t:
                return t[:600], n
    return "", n


def standing() -> str:
    out = []
    for w in works():
        t = (w / "notes" / "sections.md").read_text(encoding="utf-8")
        rows = [r for r in t.splitlines() if re.match(r"\| \d", r)]
        left = [r for r in rows if "☑" not in r]
        line = f"{w.relative_to(ROOT)}: {len(rows) - len(left)} of {len(rows)} sections checked."
        if left:
            line += f" Next: {left[0]}"
        d = w / "notes" / "decisions.md"
        if d.exists() and "## Waiting for him" in d.read_text(encoding="utf-8"):
            line += "\nWaiting for Ronnie:" + d.read_text(encoding="utf-8").split("## Waiting for him")[1].rstrip()
        out.append(line)
    return "\n".join(out)


def works() -> list[Path]:
    return [p.parent.parent for p in ROOT.glob("discourses/*/**/notes/sections.md")]


def chapters(work: Path) -> list[Path]:
    return sorted(work.glob("[0-9]*.md"))


def explained(work: Path, stem: str) -> list[str]:
    """What a pamphlet that explains the wording (::: {.biur}) still lacks before Ronnie gets it (2026-12-30): the words and their proofs, each
    found at its address, and the reading of one who did not write it, every finding of it answered."""
    n = re.search(r"-(\d\d)$", stem)
    chapter = next(iter(work.glob(f"{n[1]}-*.md")), None) if n else None
    if not chapter or "::: {.biur}" not in chapter.read_text(encoding="utf-8"):
        return []
    out, words, critic = [], work / "notes" / f"milim-{n[1]}.md", work / "notes" / f"critic-{n[1]}.md"
    base = re.search(r"(?m)^base: *(\S+)", (work / "book.yaml").read_text(encoding="utf-8")) if (work / "book.yaml").exists() else None
    if not words.exists() and base:                    # a translation: the words and their proofs are those of the edition it stands on
        words = work / base[1] / "notes" / words.name
    if not words.exists():
        out.append(f"no list of its hard words and their proofs (notes/{words.name})")
    else:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check-explained.py"), "--proofs", str(words)], cwd=ROOT,
                           capture_output=True, text=True, timeout=60)
        if r.returncode:
            out.append("a proof of its words is not at its address: " + (r.stdout or r.stderr).strip()[-300:])
    if not critic.exists():
        out.append(f"no reading by one who did not write it (notes/{critic.name}; how: prompts/critic-reading.md)")
    else:
        rows = [x for x in critic.read_text(encoding="utf-8").splitlines() if x.startswith("|") and not re.match(r"\|\s*(?:piece|-+)", x)]
        left = [x for x in rows if not x.rstrip().rstrip("|").split("|")[-1].strip()]
        if not rows:
            out.append(f"its critic's file has no findings in it (notes/{critic.name}): a reading that found nothing says what was read, in a row")
        if left:
            out.append(f"{len(left)} findings of its critic not answered (notes/{critic.name}): {left[0][:90]}")
    return out


def say(event: str, text: str) -> None:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}, ensure_ascii=False))


def main() -> int:
    try:
        ev = json.load(sys.stdin)
    except ValueError:
        return 0
    name = ev.get("hook_event_name")
    if name == "UserPromptSubmit":
        say(name, RULES)
        return 0
    if name == "SessionStart":
        say(name, RULES + "\nRead docs/guardrails.md now, before any work: the mistakes made and the rules that came of them. "
            "A new mistake is added there the same day.\n" + standing())
        return 0
    if name == "PreToolUse" and ev.get("tool_name") == "SendUserFile":
        bad = []
        for f in (ev.get("tool_input") or {}).get("files", []):
            p = (ROOT / f) if not Path(f).is_absolute() else Path(f)
            if p.suffix != ".pdf" or not p.exists():
                continue
            made = [w / "pdf" for w in works() if (w / "pdf").is_dir()]
            if p.resolve().parent in made:             # the copy kept in git: the same print as in output/, and held to the same checks
                q = ROOT / "output" / "course" / p.name
                if not q.exists() or q.read_bytes() != p.read_bytes():
                    bad.append(f"{p.name}: the kept copy is not the print in output/course; build it again")
                    continue
                p = q
            if not p.resolve().is_relative_to(ROOT / "output"):
                continue
            r = p.with_suffix(".proof.md")
            if not r.exists() or r.stat().st_mtime < p.stat().st_mtime:
                bad.append(f"{p.name}: no proof made after it")
            elif not re.search(r"\b0 error\(s\)", r.read_text(encoding="utf-8")):
                bad.append(f"{p.name}: its proof has errors")
            for w in works():
                bk = w / "book.yaml"
                if not bk.exists() or not re.search(rf'^name: *"?{re.escape(re.sub(r"-[0-9][0-9]$", "", p.stem))}"? *$', bk.read_text(encoding="utf-8"), flags=re.M):
                    continue
                c = subprocess.run([sys.executable, str(ROOT / "scripts" / "check-coverage.py"), str(w),
                                    *(["--chapter", p.stem[-2:]] if re.search(r"-\d\d$", p.stem) else [])], cwd=ROOT,
                                   capture_output=True, text=True, timeout=60)
                if c.returncode:
                    bad.append(f"{p.name}: " + (c.stdout or c.stderr).strip()[-400:])
                bad += [f"{p.name}: {x}" for x in explained(w, p.stem)]
                log = w / "notes" / "read-through.md"
                if not log.exists() or max(x.stat().st_mtime for x in chapters(w)) > log.stat().st_mtime:
                    bad.append(f"{p.name}: no reading of its pages written down after the last change (notes/read-through.md)")
        if bad:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": name, "permissionDecision": "deny",
                              "permissionDecisionReason": "Not ready for Ronnie (docs/print-standard.md): " + "; ".join(bad)}}))
        return 0
    if name == "PreToolUse" and ev.get("tool_name") in ("Edit", "Write", "MultiEdit"):
        f = (ev.get("tool_input") or {}).get("file_path", "")
        if any(k in f for k in KEEP):
            print(json.dumps({"hookSpecificOutput": {"hookEventName": name, "permissionDecision": "ask",
                              "permissionDecisionReason": "Ronnie: leave the 442-page book as it is."}}))
        return 0
    if name == "PreToolUse":
        cmd = (ev.get("tool_input") or {}).get("command", "")
        if re.search(r"\bgit\s+commit\b", cmd) and subprocess.run(["git", "status", "--porcelain", "--", "knowledge"], cwd=ROOT, capture_output=True, text=True).stdout:
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "lexicon.py"), "--check"], cwd=ROOT, capture_output=True, text=True, timeout=60)
            wrong = [x for x in r.stdout.splitlines() if x.startswith("ERROR")]
            if wrong:                                  # entries written from the shell are not seen by check-lexicon.py (2026-12-30: committed with an error)
                print(json.dumps({"hookSpecificOutput": {"hookEventName": name, "permissionDecision": "deny",
                      "permissionDecisionReason": "The lexicon has errors; correct them, then save: " + "; ".join(wrong)[:900]}}, ensure_ascii=False))
                return 0
        rec = re.search(r"build-narration\.py[^;&|]*?(\S+\.yaml)", cmd)
        many = re.search(r"--sample\s+(?:\$\(|\d+(?:,\d+){3})", cmd)            # a "sample" of more than three chapters is a recording (2026-12-31)
        if rec and (many or not re.search(r"--(?:script|names|frame|thumbnail|preview|sample|say)\b", cmd)):     # a recording: of a narration written for the ear, only one a listener stays with (2026-12-31)
            m = re.search(r"^script:\s*(\S+)", (ROOT / rec[1]).read_text(encoding="utf-8"), re.M) if (ROOT / rec[1]).is_file() else None
            r = m and subprocess.run([sys.executable, str(ROOT / "scripts" / "check-listen.py"), str(ROOT / m[1]), "--listener"], cwd=ROOT, capture_output=True, text=True, timeout=50)
            if r and r.returncode:
                print(json.dumps({"hookSpecificOutput": {"hookEventName": name, "permissionDecision": "deny", "permissionDecisionReason":
                      "Not recorded yet: a listener would leave (skill hold-the-listener). " + " · ".join(x for x in (r.stdout or r.stderr).splitlines() if "ERROR" in x or "Error" in x)[:1200]}}, ensure_ascii=False))
                return 0
        m = HIS.search(cmd)
        if m and not (m.group(0) == "dedications.yaml" and not re.search(r"sed -i|>|write", cmd)):
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": name, "permissionDecision": "ask",
                "permissionDecisionReason": f"This is Ronnie's decision (publishing, main, prices): {m.group(0)}"}}))
        return 0
    if name == "PostToolUse":
        st, out = load(), []
        seen = st.setdefault("seen", {})
        for w in works():
            for c in chapters(w):
                key, mt = str(c.relative_to(ROOT)), c.stat().st_mtime
                if seen.get(key) == mt:
                    continue
                seen[key] = mt
                r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check-section.py"), str(c)],
                                   capture_output=True, text=True, timeout=50)
                if r.returncode:
                    out.append(f"{key}: words or numbers that do not hold; correct them from the source, not by "
                               f"dropping the check:\n{(r.stdout or r.stderr)[-3000:]}")
        for c in ROOT.glob("discourses/*/video/*.md"):               # a narration written for the ear: measured the moment it changes
            if not c.read_text(encoding="utf-8").startswith("---") or c.name.count(".") > 1 or seen.get(str(c.relative_to(ROOT))) == c.stat().st_mtime:
                continue
            seen[str(c.relative_to(ROOT))] = c.stat().st_mtime
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check-listen.py"), str(c)], capture_output=True, text=True, timeout=50)
            if r.returncode:
                out.append(f"{c.relative_to(ROOT)}: a listener would leave here (skill hold-the-listener); cut or turn the line, never the author's meaning:\n{(r.stdout or r.stderr)[-2500:]}")
        size, done = st.setdefault("size", {}), 0
        for w in works():
            tr = w / "notes" / "sections.md"
            now, k = sum(len(c.read_text(encoding="utf-8")) for c in chapters(w)), str(w.relative_to(ROOT))
            was = size.get(k)
            if was is None or was[1] != tr.stat().st_mtime:
                size[k] = [now, tr.stat().st_mtime]
            elif now - was[0] > BIG:
                size[k] = [now, was[1]]
                out.append(f"{k}: {now - was[0]} characters written with no line in the tracker. Stop; one section at a time: "
                           "read back what was written, check it, mark it, tell Ronnie.")
            done += len(re.findall(r"^\| \d+\.\d+ \|.*☑", tr.read_text(encoding="utf-8"), flags=re.M))
        lex = max([p.stat().st_mtime for p in (ROOT / "knowledge" / "lexicon").glob("*.yaml")] or [0])
        if st.get("lex") != lex or "done" not in st or done < st["done"]:
            st["lex"], st["done"] = lex, done
        elif done - st["done"] >= SECTIONS:
            st["done"] = done
            out.append(f"{SECTIONS} sections checked and nothing added to the lexicon. Which terms did they explain? Give them "
                       "back with their proofs (knowledge/lexicon/), and what was understood to the understanding file.")
        if ev.get("tool_name") == "TaskUpdate" and (ev.get("tool_input") or {}).get("status") == "completed":
            out.append("A task was marked completed. Which check proved it, and did it pass on the present files? If none, or "
                       "only in part, reopen it and say what is left.")
        kept = subprocess.run(["git", "status", "--porcelain", "--", *KEEP], cwd=ROOT, capture_output=True, text=True).stdout
        if kept and kept != st.get("kept"):
            out.append("Changed, and Ronnie said to leave it as it is:\n" + kept)
        st["kept"] = kept
        words, since = last_words(ev.get("transcript_path", ""))
        if words and since // LONG > st.get("asked", {}).get(words[:40], 0):
            st["asked"] = {words[:40]: since // LONG}
            out.append(f"{since} tool calls since his last message, which was: “{words}”. Is this still that? If the work has "
                       "turned elsewhere, say so to him now.")
        n = quiet_calls(ev.get("transcript_path", ""))
        if n is not None and n >= QUIET and time.time() - st.get("told", 0) > 60:
            st["told"] = time.time()
            out.append(f"{n} tool calls without a word to Ronnie. Before the next one, tell him in a line or two what is "
                       "done, what is next, and what is not right; and ask yourself whether this is still what he asked for.")
        save(st)
        if out:
            say(name, "\n\n".join(out))
        return 0
    if name == "Stop" and not ev.get("stop_hook_active"):
        late = []
        for w in works():
            cs = chapters(w)
            if cs and max(c.stat().st_mtime for c in cs) > (w / "notes" / "sections.md").stat().st_mtime + 1:
                late.append(str((w / "notes" / "sections.md").relative_to(ROOT)))
        dirty = subprocess.run(["git", "status", "--porcelain", "--", *late], cwd=ROOT, capture_output=True,
                               text=True).stdout if late else ""
        changed = [x for x in late if subprocess.run(["git", "status", "--porcelain", "--", str(Path(x).parents[1])],
                                                     cwd=ROOT, capture_output=True, text=True).stdout] if late else []
        if changed or dirty:
            print(json.dumps({"decision": "block", "reason": "Chapters changed after their tracker. Bring it up to date "
                              "(each section's state, what is left), then tell Ronnie where the work stands: "
                              + ", ".join(changed or late)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
