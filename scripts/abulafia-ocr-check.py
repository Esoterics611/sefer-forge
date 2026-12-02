#!/usr/bin/env python3
"""Check Gross's edition as archive.org read it against a second, independent reading of the
same pages (tesseract, Hebrew), and list every place the two disagree: where to look at the
page image before a passage prints.

Usage:
    python scripts/abulafia-ocr-check.py <first line> <last line> [--tess DIR] [--all]
    python scripts/abulafia-ocr-check.py <first line> <last line> --fetch   # get the page images and
                                                                           # read them with tesseract first

The lines are those of sources/abulafia/gross/gross-complete.djvu.txt (the addresses the
works use, L90126). The text compared is the corrected one (corrections.yaml applied), so a
place already corrected stops being listed once the correction agrees with the page. The
second reading: one <DIR>/leafNNNN.txt per page image (tesseract leafNNNN.jpg leafNNNN -l heb
--psm 4; default DIR sources/scans/gross/tess), the leaves found through archive.org's page index
(sources/abulafia/gross/leaf2line.json: for each leaf of the scan, the first and last OCR line it
holds). The page images are local only (sources/scans/gross/, not in git): --fetch downloads the
ones a range needs from archive.org (server ia903206.us.archive.org, allowed in the sefer-forge
environment) and reads each with tesseract (apt-get install tesseract-ocr tesseract-ocr-heb).

Each disagreement prints with the archive reading, the tesseract reading and a few words of
context: [address] archive → tesseract. Differences only in punctuation, quote marks or
final/medial letter forms are left out unless --all.
"""
from __future__ import annotations

import difflib
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("abulafia_gross", ROOT / "scripts" / "abulafia-gross.py")
G = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(G)

SCANS = ROOT / "sources" / "scans" / "gross"
FINAL = str.maketrans("ךםןףץ", "כמנפצ")


def norm(w: str) -> str:
    return re.sub(r"[^א-ת]", "", w).translate(FINAL)


def leaves_for(lo: int, hi: int) -> list[int]:
    m = {int(k): v for k, v in json.loads((ROOT / "sources" / "abulafia" / "gross" / "leaf2line.json").read_text()).items()}
    out = [k for k, (a, b, _) in sorted(m.items()) if b >= lo and a <= hi]
    # a leaf whose only matches are far away (a repeated line) is not one of these pages
    if out:
        core = sorted(out)
        mid = core[len(core) // 2]
        out = [k for k in core if abs(k - mid) <= len(core) + 2]
    if out:                                   # the page before the first match can hold its start
        out = [out[0] - 1] + out + [out[-1] + 1]
    return out


IMG = ("https://ia903206.us.archive.org/BookReader/BookReaderImages.php?zip=/12/items/abulafiacompletewritingshebrew/"
       "abulafiacompletewritingshebrew_jp2.zip&file=abulafiacompletewritingshebrew_jp2/abulafiacompletewritingshebrew_{n:04d}.jp2"
       "&id=abulafiacompletewritingshebrew&scale=1&rotate=0")


def fetch(leaves: list[int], tess: Path) -> None:
    """Download the page images of these leaves and read each with tesseract (Hebrew)."""
    import subprocess
    import urllib.request
    SCANS.mkdir(parents=True, exist_ok=True)
    tess.mkdir(parents=True, exist_ok=True)
    for n in leaves:
        img = SCANS / f"leaf{n:04d}.jpg"
        if not img.exists() or img.stat().st_size == 0:
            img.write_bytes(urllib.request.urlopen(IMG.format(n=n), timeout=120).read())
        if not (tess / f"leaf{n:04d}.txt").exists():
            subprocess.run(["tesseract", str(img), str(tess / f"leaf{n:04d}"), "-l", "heb", "--psm", "4"],
                           check=True, capture_output=True)


def furniture(t: str) -> bool:
    """Running heads ("סתרי חלק א' אורח חיים תורה") and page numbers, which the archive text drops."""
    words = [norm(w) for w in t.split()]
    heads = {"סתרי", "תורה", "חלק", "א", "ב", "ג", "אורח", "חיימ", "חיי", "הנפש", "מקור", "מימ",
             "תוכחת", "יומ", "מועד", "שבת", "כפור", "הקדמת", "המחבר", "העורכ"}
    return all(w in heads or len(w) <= 3 for w in words)


def tess_words(leaves: list[int], tess: Path) -> list[str]:
    words: list[str] = []
    for n in leaves:
        f = tess / f"leaf{n:04d}.txt"
        if f.exists():
            words += f.read_text(encoding="utf-8").split()
    return words


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    tess = Path(argv[argv.index("--tess") + 1]) if "--tess" in argv else SCANS / "tess"
    if len(args) < 2:
        print(__doc__)
        return 2
    lo, hi = int(args[0].lstrip("L")), int(args[1].lstrip("L"))
    rows = G.stream(lo, hi)
    leaves = leaves_for(lo, hi)
    if "--fetch" in argv:
        fetch(leaves, tess)
    tw = tess_words(leaves, tess)
    tn = [norm(w) for w in tw]
    shown = 0
    for addr, text in rows:
        aw = text.split()
        an = [norm(w) for w in aw]
        # find where this paragraph sits in the tesseract stream: best window by matching blocks
        sm = difflib.SequenceMatcher(None, an, tn, autojunk=False)
        blocks = [b for b in sm.get_matching_blocks() if b.size >= 3]
        if not blocks:
            print(f"[{addr}] not found in the second reading (leaves {leaves[0]}-{leaves[-1]})")
            continue
        start = max(0, blocks[0].b - blocks[0].a - 5)
        end = min(len(tn), blocks[-1].b + (len(an) - blocks[-1].a) + 5)
        sub = tn[start:end]
        sm = difflib.SequenceMatcher(None, an, sub, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            a_txt = " ".join(aw[i1:i2])
            t_txt = " ".join(tw[start + j1:start + j2])
            if not a_txt and (i1 == 0 or i1 == len(aw)):        # the window's edges: the next paragraph
                continue
            if not a_txt and furniture(t_txt):                    # a running head or page number
                continue
            if not ("--all" in argv) and norm(a_txt) == norm(t_txt.replace(" ", "")):
                continue
            ctx = " ".join(aw[max(0, i1 - 4):i1])
            print(f"[{addr}] …{ctx} ‹{a_txt}› → ‹{t_txt}›")
            shown += 1
    print(f"{shown} disagreements; leaves {leaves[0] if leaves else '-'}-{leaves[-1] if leaves else '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
