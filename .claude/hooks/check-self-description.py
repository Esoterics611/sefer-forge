#!/usr/bin/env python3
"""PostToolUse hook: after an edit of a document's source (a handout, a ביאור, a קיצור, a reading
selection), look for lines where the document describes itself and hand them back to Claude.

A document says things; it does not say what it is, how it was made, or how well it meets the request
(Ronnie, 2026-12-15, on "כל אחד מבואר מתחילתו ועד סופו, ולשון המאמרים בתוכו": "this is ai slop ... a
normal person would never explain the deliverable to match the original prompt ... we always have this in
one or few places in every doc"). The rule: prompts/no-self-description.md; the forms it knows:
prompts/self-description.yaml. Silent for other files and when nothing is found.
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main() -> int:
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return 0
    path = (event.get("tool_input") or {}).get("file_path") or \
        (event.get("tool_response") or {}).get("filePath") or ""
    if not path:
        return 0
    spec = importlib.util.spec_from_file_location("check_self_description",
                                                  ROOT / "scripts" / "check-self-description.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    p = Path(path)
    rel = p.resolve().relative_to(ROOT) if p.resolve().is_relative_to(ROOT) else p
    if not mod.is_document(rel) or not p.exists():
        return 0
    finds = mod.scan_file(p)
    if not finds:
        return 0
    lines = "\n".join(f"{rel}:{n}: {ctx}" for n, ctx in finds)
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": "This document describes itself, its method or its reader in these lines; cut "
                             "them (prompts/no-self-description.md — say things, never what the document is "
                             f"or how it meets the request):\n{lines}",
    }}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
