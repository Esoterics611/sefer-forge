#!/usr/bin/env python3
"""PostToolUse hook: after an edit to a lexicon entry (knowledge/lexicon/*.yaml), run
scripts/lexicon.py --check and hand its errors back to Claude.

Every meaning in the lexicon is what a text says where it explains the term, and rests on the words that
prove it, quoted at their address in sources/ and found there by the check (Ronnie, 2026-12-14: "the terms
should be explained based on the context in the maamar - not made up by you ... include the proof"). An
entry whose quotation is not at its address, or a meaning with no checked quotation, comes back as an error
at once. Silent for other files and when the check passes.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WATCHED = re.compile(r"knowledge/lexicon/[^/]+\.yaml$")


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return 0
    path = (event.get("tool_input") or {}).get("file_path") or \
        (event.get("tool_response") or {}).get("filePath") or ""
    if not WATCHED.search(path.replace("\\", "/")):
        return 0
    root = Path(__file__).resolve().parents[2]
    r = subprocess.run([sys.executable, "scripts/lexicon.py", "--check"],
                       cwd=root, capture_output=True, text=True, encoding="utf-8")
    if r.returncode == 0:
        return 0
    errors = "\n".join(ln for ln in r.stdout.splitlines() if ln.startswith("ERROR"))
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": "scripts/lexicon.py --check found errors after this edit (every meaning needs its "
                             f"proof, quoted at its address in sources/):\n{errors}",
    }}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
