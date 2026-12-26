#!/usr/bin/env python3
"""The desk of discourse 012 (run from the repo's root):

    python3 discourses/012-chayei-hanefesh/notes/n12.py text 8 [8.2]     the section, or a paragraph, as the library has it, with word counts
    ... n12.py guide 1.71 2.30.21 0.10 3.8                               chapters or paragraphs of the Rambam (0 = his introduction, 2.0 = the premises)
    ... n12.py num "צלם ודמות" "למוד מצות"                                the number of each phrase (and whether two have the same letters)
    ... n12.py check 8                                                   everything a script can check in chapter 8, Hebrew and English
    ... n12.py print 8                                                   prints both PDFs, proofs them, and makes pictures of the pages, two to a picture
    ... n12.py sheet 8                                                   the critic's sheet: each piece of the text, its English under it, and the explanation in both languages, once, numbered
    ... n12.py written                                                   ◐ in both trackers at every paragraph that is on disk and not yet checked; how many stand
    ... n12.py done 8.1 8.2                                              marks these paragraphs checked in both trackers (after `check`)
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HOME = ROOT / "discourses" / "012-chayei-hanefesh"
sys.path.insert(0, str(ROOT / "scripts"))
import sourcelib as S  # noqa: E402

LOOK = Path("/tmp/claude-0/s/932971349641/scratchpad/pages") if Path("/tmp/claude-0/s/932971349641/scratchpad").exists() else ROOT / "output" / "pages"


def run(*a) -> tuple[int, str]:
    r = subprocess.run([sys.executable, *map(str, a)], cwd=ROOT, capture_output=True, text=True)
    return r.returncode, "\n".join(x for x in (r.stdout + r.stderr).splitlines() if "agent-proxy" not in x and x.strip())


def chapter(n: int, ed: str) -> Path:
    return next((HOME / ed).glob(f"{n:02}-*.md"), HOME / ed / f"{n:02}-?.md")


def main(a: list[str]) -> int:
    what, rest = a[0], a[1:]
    if what == "text":
        for k, t in S.under("chayei-hanefesh-pdf", rest[1] if len(rest) > 1 else str(int(rest[0]))):
            t = re.sub("[\u0591-\u05c7]", "", t)
            print(f"[{k}] ({len(t.split())} words)\n{t}\n")
    elif what == "guide":
        for p in rest:
            g, _, r = p.partition(".")
            key = "Prefatory Remarks" + ("." + r if r else "") if g == "0" else f"Part {g}." + re.sub(r"^0(?=\.|$)", "Introduction", r)
            for k, t in S.under("moreh-nevuchim", key):
                short = k.replace("Prefatory Remarks", "0").replace("Part ", "").replace("Introduction", "0")
                print(f"{{{{moreh {short}}}}} ({len(t.split())} words)\n{t}\n")
    elif what == "num":
        for x in rest:
            print(sum(S.VALUES.get(c, 0) for c in x), x)
        L = [sorted(re.sub("[^א-ת]", "", x.translate(str.maketrans("ךםןףץ", "כמנפצ")))) for x in rest]
        if len(L) == 2:
            print("the same letters" if L[0] == L[1] else "not the same letters")
    elif what == "check":
        n, bad = int(rest[0]), 0
        for ed in ("he", "en"):
            f = chapter(n, ed)
            if not f.exists():
                print(f"{ed}: not written")
                bad += 1
                continue
            for s in ("check-section.py", "check-self-description.py"):
                c, o = run(ROOT / "scripts" / s, f)
                bad += c != 0
                if c:
                    print(f"{ed} {s}:\n{o}")
        for ed, s in (("he", "build-course-he.py"), ("en", "build-course-en.py")):
            c, o = run(ROOT / "scripts" / s, "--book", HOME / ed, "--chapter", n, "--html")
            bad += c != 0
            if c:
                print(f"{s}:\n{o}")
        c, o = run(ROOT / "scripts" / "check-coverage.py", HOME / "he", "--chapter", n)
        bad += c != 0
        print(o)
        t = chapter(n, "he").read_text(encoding="utf-8") if chapter(n, "he").exists() else ""
        e = chapter(n, "en").read_text(encoding="utf-8") if chapter(n, "en").exists() else ""
        for name, x in (("he", t), ("en", e)):
            own = [ln for ln in x.splitlines() if not ln.startswith(("@", ">", "#", ":", "|", "!"))]
            for ln in own:
                if re.search("—|–", ln) and name == "en":
                    print(f"note: a dash in English: {ln[:80]}")
                if ln.rstrip().endswith("?") or "? " in ln:
                    print(f"note ({name}): a question; is it the text's own, or asked only to be answered? {ln[:90]}")
        print("ALL CHECKS HOLD" if not bad else f"{bad} CHECK(S) FAILED")
        return bool(bad)
    elif what == "print":
        import pymupdf
        n = int(rest[0])
        LOOK.mkdir(parents=True, exist_ok=True)
        for ed, s, name in (("he", "build-course-he.py", "chayei-hanefesh"), ("en", "build-course-en.py", "chayei-hanefesh-en")):
            c, o = run(ROOT / "scripts" / s, "--book", HOME / ed, "--chapter", n)
            print(o)
            if c:
                return 1
            pdf = ROOT / "output" / "course" / f"{name}-{n:02}.pdf"
            print(run(ROOT / "scripts" / "proof-pdf.py", pdf, "--no-images")[1])
            for old in LOOK.glob(f"{pdf.stem}-p*.png"):
                old.unlink()
            with pymupdf.open(pdf) as d:
                for i in range(1, d.page_count, 2):
                    pix = [d[j].get_pixmap(dpi=88) for j in range(i, min(i + 2, d.page_count))]
                    pix = pix[::-1] if ed == "he" else pix
                    out = pymupdf.open()
                    pg = out.new_page(width=sum(p.width for p in pix), height=max(p.height for p in pix))
                    x = 0
                    for p in pix:
                        pg.insert_image(pymupdf.Rect(x, 0, x + p.width, p.height), pixmap=p)
                        x += p.width
                    f = LOOK / f"{pdf.stem}-p{i + 1:02}.png"
                    pg.get_pixmap().save(f)
                    print(f"  look: {f}")
    elif what == "sheet":
        import importlib.util
        spec = importlib.util.spec_from_file_location("bce", ROOT / "scripts" / "build-course-en.py")
        e = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(e)
        n = int(rest[0])
        he, en = (e.blocks(chapter(n, ed).read_text(encoding="utf-8")) for ed in ("he", "en"))
        pos: dict[str, int] = {}
        out: list[str] = []
        for i, (h, x) in enumerate(zip(he, en), 1):
            if h["k"] == "piece":
                t = re.sub("[\u0591-\u05c7]", "", S.text("chayei-hanefesh-pdf", h["at"]))
                a0 = pos.get(h["at"], 0)
                end = S.locate(t, h["upto"], a0)[1] if h["upto"] else len(t)
                pos[h["at"]] = end
                out.append(f"{i} T[{h['at']}] {t[a0:end].strip()}\n   = {' '.join(x['body'].split())}")
            elif h["k"] == "head":
                out.append(f"\n{i} ## {h['t']} | {x['t']}")
            elif h["k"] == "quote":
                out.append(f"{i} RAMBAM {' '.join(h['raw'].replace('>', '').split())}\n   = {' '.join(x['raw'].replace('>', '').split())}")
            else:
                out.append(f"{i} {h['k'].upper()} {' '.join(h['raw'].split())}\n   = {' '.join(x['raw'].split())}")
        folder, size, part = LOOK.parent / "sheets", 0, [[]]
        folder.mkdir(parents=True, exist_ok=True)
        for x in out:                                          # parts that one reading holds whole
            if size + len(x.encode()) > 48000:
                part.append([])
                size = 0
            part[-1].append(x)
            size += len(x.encode())
        for k, x in enumerate(part, 1):
            f = folder / f"{n:02}-{k}.txt"
            f.write_text("\n".join(x) + "\n", encoding="utf-8")
            print(f)
    elif what == "written":
        import fcntl
        for ed in ("he", "en"):
            lock = open(HOME / ed / "notes" / ".lock", "w")
            fcntl.flock(lock, fcntl.LOCK_EX)
            p = HOME / ed / "notes" / "sections.md"
            t = p.read_text(encoding="utf-8")
            on = {m for f in (HOME / ed).glob("[0-9]*.md") for m in re.findall(r"(?m)^@nefesh ([\d.]+)", f.read_text(encoding="utf-8"))}
            for k in on:
                t = re.sub(rf"(?m)^(\| {re.escape(k)} \|.*\| )☐ \|$", r"\1◐ |", t)
            p.write_text(t, encoding="utf-8")
            rows = re.findall(r"(?m)^\| \d+\.\d+ \|.*$", t)
            print(f"{ed}: {sum('☑' in x for x in rows)} checked by their writer, {sum('◐' in x for x in rows)} written, {sum('☐' in x for x in rows)} to write, of {len(rows)}")
    elif what == "done":
        for ed in ("he", "en"):
            print(ed, run(ROOT / "scripts" / "section-done.py", HOME / ed, *rest, "--no-commit")[1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
