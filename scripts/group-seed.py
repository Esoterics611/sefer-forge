#!/usr/bin/env python3
"""A readers' group's opening posts, from the file Ronnie approves, into the list the page publishes.

    python scripts/group-seed.py docs/onboarding-seed-padah.md [--out site/padah/seed.json] [--draft]

The file (docs/onboarding.md §6): front matter with `group:` and `status:`; then one `## N. <title>` section per post,
in the order they go up (the first ends at the top of the wall). A post's text is its section's paragraphs; the title
leads it unless the text already opens with it. Refuses unless `status: approved` (`--draft` writes anyway, for a
test copy outside the site). The page (`?teacher`, signed in as the teacher) shows "לפרסם את הפוסטים הפותחים" while
any of them is not yet on the wall.
"""
import json
import re
import sys
from pathlib import Path

import yaml

LIMIT = 1000   # firestore.rules: a post's text


def posts(path: Path) -> tuple[dict, list[str]]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"{path}: no front matter")
    meta, body = yaml.safe_load(m.group(1)), m.group(2)
    out = []
    for title, sec in re.findall(r"^## \d+\.\s*(.+?)\n(.*?)(?=^## |\Z)", body, re.S | re.M):
        paras = [re.sub(r"\s*\n\s*", " ", p).strip() for p in re.split(r"\n\s*\n", sec.strip()) if p.strip()]
        if not paras:
            sys.exit(f"{path}: '{title}' has no text")
        if not paras[0].startswith(title.strip()):
            paras.insert(0, title.strip())
        post = "\n\n".join(paras)
        if len(post) > LIMIT:
            sys.exit(f"{path}: '{title}' is {len(post)} characters; a post holds {LIMIT}")
        out.append(post)
    if not out:
        sys.exit(f"{path}: no '## N. title' sections")
    return meta, out


def main(argv: list[str]) -> int:
    draft = "--draft" in argv
    argv = [a for a in argv if a != "--draft"]
    out = None
    if "--out" in argv:
        i = argv.index("--out")
        out = Path(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 1:
        print(__doc__)
        return 2
    src = Path(argv[0])
    meta, texts = posts(src)
    if meta.get("status") != "approved" and not draft:
        sys.exit(f"{src}: status is '{meta.get('status')}'; the opening posts go up only once Ronnie approves them "
                 f"(status: approved)")
    group = meta.get("group") or sys.exit(f"{src}: no group:")
    out = out or Path("site") / {"padah-beshalom": "padah"}.get(group, group) / "seed.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"group": group, "source": str(src), "posts": texts}, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    print(f"wrote {out}: {len(texts)} posts" + (" (DRAFT)" if meta.get("status") != "approved" else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
