#!/usr/bin/env python3
"""The pages of the Talmud a work in hand cites, whole, into sources/chazal/bavli.he.json (Wikisource's text, by
Sefaria), so that a passage is quoted from the library and never from memory.

    python scripts/bavli-passages.py Shabbat.49a Chagigah.11b      # adds these pages; those already there stay
    python scripts/bavli-passages.py --list

Address: tractate.daf.side.segment, "Shabbat.49.1.7" = שבת מט ע"א. In a volume (scripts/build-course-he.py):
{{shabbat 49.1.7}}. The file is never edited by hand.
"""
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "sources" / "chazal" / "bavli.he.json"
VERSION = "Wikisource Talmud Bavli"


def main() -> None:
    data = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {
        "title": "Talmud Bavli, pages cited", "heTitle": "תלמוד בבלי, הדפים שהובאו", "versionTitle": VERSION,
        "versionSource": "http://he.wikisource.org/wiki/תלמוד_בבלי", "license": "CC-BY-SA", "text": {}}
    if "--list" in sys.argv:
        for t, d in data["text"].items():
            print(t, ", ".join(f"{k}{'ab'[int(s) - 1]}" for k, v in d.items() for s in v))
        return
    for ref in sys.argv[1:]:
        tractate, daf, side = re.fullmatch(r"([A-Z][A-Za-z_]+)\.(\d+)([ab])", ref).groups()
        side = "1" if side == "a" else "2"
        if side in data["text"].get(tractate, {}).get(daf, {}):
            print(ref, "is there already")
            continue
        url = f"https://www.sefaria.org/api/v3/texts/{ref}?" + urllib.parse.urlencode({"version": f"hebrew|{VERSION}"})
        with urllib.request.urlopen(url, timeout=40) as r:
            v = json.load(r)["versions"][0]
        assert v["versionTitle"] == VERSION and v["text"], ref
        page = data["text"].setdefault(tractate, {}).setdefault(daf, {})
        page[side] = v["text"]
        data["text"][tractate][daf] = dict(sorted(page.items()))
        data["text"][tractate] = dict(sorted(data["text"][tractate].items(), key=lambda x: int(x[0])))
        print(ref, len(v["text"]), "segments")
    data["text"] = dict(sorted(data["text"].items()))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
