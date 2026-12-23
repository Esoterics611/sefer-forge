#!/usr/bin/env python3
"""Add an entry to the lexicon, or a sense to one, in the format of knowledge/README.md, and check it.

    python scripts/lexicon-add.py < entries.yaml      # a list: slug, term, forms, category, meaning, rests_on
                                                      # [[work, ref, quote], ...], related, caution, open, from

An entry that exists gets the meaning as a new sense; nothing of it is rewritten. Then scripts/lexicon.py --check.
"""
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LEX = ROOT / "knowledge" / "lexicon"

for e in yaml.safe_load(sys.stdin):
    p = LEX / f"{e['slug']}.yaml"
    sense = {"meaning": e["meaning"], "rests_on": [dict(zip(("work", "ref", "quote"), map(str, r))) for r in e["rests_on"]]}
    if p.exists():
        d = yaml.safe_load(p.read_text(encoding="utf-8"))
        d["senses"].append(sense)
        d["forms"] = list(dict.fromkeys(d.get("forms", []) + e.get("forms", [])))
        d["related"] = list(dict.fromkeys((d.get("related") or []) + e.get("related", [])))
        d["learned_from"] = list(dict.fromkeys((d.get("learned_from") or []) + [e["from"]]))
        print("sense added:", e["slug"])
    else:
        d = {"term": e["term"], "forms": e["forms"], "category": e["category"], "senses": [sense]}
        for k in ("related", "caution", "open"):
            if e.get(k):
                d[k] = e[k]
        d |= {"status": "draft", "learned_from": [e["from"]]}
        print("new:", e["slug"])
    p.write_text("# Lexicon entry. Format: knowledge/README.md. Check: python scripts/lexicon.py --check\n"
                 + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=110), encoding="utf-8")
sys.exit(subprocess.run([sys.executable, str(ROOT / "scripts" / "lexicon.py"), "--check"]).returncode)
