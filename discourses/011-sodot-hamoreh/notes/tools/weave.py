"""Weave a finished secret: the teaching under the Guide's words (Ronnie, 2026-12-24).

    weave.py list <chapter.md>                 its parts, numbered: R the Guide's passages, N חיי הנפש, S סתרי תורה, B boxes, tables and
                                               figures, G our lines; each with its words
    weave.py make <chapter.md> <plan> <out.md>  the woven chapter. In the plan, a line each:
        # title · ### heading      as they are
        R3                         the passage as it was      @@ 1.7.3 ; from=… ; to=…   another cut (expanded by gen.py)
        N1-N5 S3                   pieces of the text, in their order         -N6 -S1-S4   passed over
        ~S16                       set by hand, by the @ lines that follow it in the plan
        B2 · G4                    a box or figure, a line of ours, kept      = words        a new line of ours
Every N and S of the chapter must stand in the plan once; the script stops otherwise.
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]


def module():
    spec = importlib.util.spec_from_file_location("bch", ROOT / "scripts" / "build-course-he.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def parts(md: Path) -> tuple[list[tuple[str, str, str]], object]:
    """(id, the markdown that sets it, its words)."""
    import yaml
    b = module()
    book = yaml.safe_load((md.parent / "book.yaml").read_text(encoding="utf-8"))
    b.MAIN[0] = book.get("main")
    b.UNPOINTED[0] = True
    out, n, last = [], {"R": 0, "N": 0, "S": 0, "B": 0, "G": 0}, None

    def add(kind, text, words):
        n[kind] += 1
        out.append((f"{kind}{n[kind]}", text, words))
    blocks = re.split(r"\n\s*\n", md.read_text(encoding="utf-8").strip())
    i = 0
    while i < len(blocks):
        x = blocks[i].strip()
        i += 1
        if x.startswith(":::"):
            while not x.rstrip().endswith("\n:::") and i < len(blocks):
                x += "\n\n" + blocks[i]
                i += 1
            add("B", x, x)
            continue
        if x.startswith("!["):
            add("B", x, x)
        elif x.startswith("#"):
            out.append(("", x, x))
        elif x.startswith(">"):
            while i < len(blocks) and blocks[i].strip().startswith(">") and "{{" not in x:
                x += "\n>\n" + blocks[i].strip()
                i += 1
            add("R", x, re.sub(r"^> ?", "", x, flags=re.M))
        elif x.startswith("@"):
            for line in x.split("\n"):
                m = b.TEXTLINE.match(line)
                if m:
                    last = (m.group(1), m.group(3) or m.group(2))
                elif line.startswith("@| "):
                    line = f"@{last[0]} {last[1]} עד: {line[3:].strip()}"
                elif line.strip() == "@.":
                    line = f"@{last[0]} {last[1]}"
                m = b.TEXTLINE.match(line)
                h = b.text_block(*m.groups(), md.name)
                words = re.sub(r"\s+", " ", re.sub(r'<span class="pn">(.*?)</span>', r"[\1] ", h, flags=re.S))
                words = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", words)).strip()
                add("N" if m.group(1) == "nefesh" else "S", line, words)
        else:
            add("G", x, x)
    return out, b


def main() -> None:
    md = Path(sys.argv[2])
    ps, b = parts(md)
    if sys.argv[1] == "list":
        only = sys.argv[3] if len(sys.argv) > 3 else ""
        for k, _, w in ps:
            if not only or (k and k[0] in only) or not k:
                print(f"{k}: {w}" if k else w)
        return
    at = {k: t for k, t, _ in ps if k}
    out, used = [], []
    for line in Path(sys.argv[3]).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("~"):               # these pieces are set by hand in the plan, with @ lines of their own
            used += re.findall(r"[NS]\d+", line)
            continue
        if line.startswith(("#", "@", "![", ":::", "|", "- ")):
            out.append(line)
            continue
        if line.startswith("="):
            out.append(line[1:].strip())
            continue
        for tok in line.split():
            m = re.fullmatch(r"(-?)([RNSBG])(\d+)(?:-\2(\d+))?", tok)
            assert m, tok
            for k in range(int(m.group(3)), int(m.group(4) or m.group(3)) + 1):
                key = f"{m.group(2)}{k}"
                t = at[key]
                if m.group(2) in "NS":
                    used.append(key)
                    if m.group(1):
                        t = "@- " + t[1:]
                out.append(t)
    want = [k for k in at if k[0] in "NS"]
    missing, twice = [k for k in want if k not in used], [k for k in used if used.count(k) > 1]
    for s in "NS":
        seq = [int(k[1:]) for k in used if k[0] == s]
        assert seq == sorted(seq), f"{s}: out of order: {[a for a, z in zip(seq, seq[1:]) if a > z]}"
    assert not missing and not twice, f"not in the plan: {missing}; twice: {twice}"
    text, box = [], False
    for x in out:                          # the lines of a box or a table written in the plan stand together
        if box or re.match(r"[|]", x) and text and text[-1].startswith("|"):
            text[-1] += "\n" + x
            box = box and x != ":::"
            continue
        text.append(x)
        box = x.startswith(":::") and "\n" not in x
    Path(sys.argv[4]).write_text("\n\n".join(text) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
