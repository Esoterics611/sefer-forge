"""The sources of a narration written for the ear, for the details of its video on YouTube (Ronnie, 2026-12-31: "we should include detailed source references in the video detail").

    python scripts/narration_sources.py booklets/narration/prophecy.yaml

Every line of the narration carries its address; from these, chapter by chapter: the work, its part and secret, the printed page of the edition and the paragraph; the Guide by part and chapter.
The verses and the words of the Sages are the plan's `verses:` (chapter: [references]), each checked by whoever writes the plan (scripts/tanakh.py)."""
import re
import sys
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
WORK = "chayei-hanefesh-pdf"
VAL = dict(zip("אבגדהוזחטיכלמנסעפצקרשת", (*range(1, 11), *range(20, 100, 10), *range(100, 500, 100))))


@lru_cache(None)
def pages() -> dict:
    """The printed pages each paragraph of חיי הנפש stands on: {'29.3': (118, 119)}."""
    import json
    text = json.loads((ROOT / f"sources/abulafia/gross/{WORK}.he.json").read_text(encoding="utf-8"))["text"]
    out, now = {}, 0
    for sec in sorted(text, key=int):
        now = 0 if sec == "1" else now                          # the title leaf is lettered apart
        for i, p in enumerate(text[sec], 1):
            marks = [(m.start(), sum(VAL[c] for c in m[1])) for m in re.finditer(r'<i data-overlay="Pages" data-value="([^"]+)"></i>', p)]
            first = marks[0][1] if marks and not re.sub(r"<[^>]+>|\s", "", p[:marks[0][0]]) else now
            if marks and sec != "0":
                assert [m[1] for m in marks] == list(range(now + 1, now + 1 + len(marks))), (sec, i, now, marks)   # page after page, none missing
            now = marks[-1][1] if marks else now
            out[f"{sec}.{i}"] = (first, now)
    return out


def place(n: int, short: bool = False) -> str:
    """A section of חיי הנפש as its book counts it."""
    head = next((ROOT / "discourses/012-chayei-hanefesh/en").glob(f"{n:02}-*.md")).read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", head, re.M)[1]
    if n in (1, 2, 17, 30):
        return {1: "introduction", 2: "1, opening", 17: "2, opening", 30: "3, opening"}[n] if short else title
    part, secret = (1, n - 2) if n < 17 else (2, n - 17) if n < 30 else (3, n - 30)
    return f"{part}:{secret}" if short else f"part {part}, secret {secret} ({title})"


def sources(plan: dict) -> str:
    """In full; and when that is too long to stand beside the chapters in 5000 bytes, short, with a key."""
    if plan.get("sources_file"):                            # a pamphlet read word for word: its own addresses, gathered by scripts/pamphlet-narration.py
        import yaml
        plan = {**plan, "sources": {c: r or ["the pamphlet"] for c, r in yaml.safe_load((ROOT / plan["sources_file"]).read_text(encoding="utf-8")).items()}}
    if plan.get("sources"):                                 # a narration from a booklet of several works: the plan names them itself, chapter by chapter
        import narration_ear as N
        chapters = [p["text"] for p in N.read(ROOT / plan["script"]) if p["kind"] == "chapter"]
        if list(plan["sources"]) != chapters:
            sys.exit(f"sources: the chapters are {chapters}")
        out = lambda src: "\n".join(["Sources, chapter by chapter:"] + [f"• {c}: " + "; ".join(r) + "." for c, r in src.items()] + ([plan["sources_note"]] if plan.get("sources_note") else []))      # noqa: E731
        whole = out(plan["sources"])
        if plan.get("sources_file") and len(whole.encode()) > 2600:      # too long to stand in the details: the works alone; every verse is at its place in the pamphlet
            works = {c: [x for x in r if x.startswith(("Guide", "Life of", "Secrets of", "introduction"))] for c, r in plan["sources"].items()}
            whole = out({c: r or ["the pamphlet"] for c, r in works.items()})
        if plan.get("sources_file") and len(whole.encode()) > 2600:
            used = list(dict.fromkeys(x for r in plan["sources"].values() for x in r if x.startswith(("Guide", "Life of", "Secrets of", "introduction"))))
            whole = "Sources: " + "; ".join(used) + ".\n" + plan.get("sources_note", "")
        return whole
    full = written(plan, False)
    if len(full.encode()) < 3700:
        return full
    brief = written(plan, True)
    return brief if len(brief.encode()) < 3300 else joined(brief)


def joined(brief: str) -> str:
    """For a video of an hour: chapters that stand one after another on the same secret are one line, "from … to …", with all their places (2026-12-31: part three, 5795 bytes)."""
    out, last = [], None
    for x in brief.split("\n"):
        m = re.match(r"• (.+?): CH (3?[^,]*(?:, opening)?), p\. (\d+)(?:-(\d+))?(?:; (.*?))?\.$", x)
        if not m:
            out.append(x)
            last = None
            continue
        name, sec, a, z, rest = m[1], m[2], int(m[3]), int(m[4] or m[3]), [r for r in (m[5] or "").split("; ") if r]
        if last and last["sec"] == sec:
            last.update(to=name, a=min(last["a"], a), z=max(last["z"], z), rest=last["rest"] + [r for r in rest if r not in last["rest"]])
        else:
            last = dict(name=name, to=None, sec=sec, a=a, z=z, rest=rest)
            out.append(last)
    return "\n".join(x if isinstance(x, str) else f"• {x['name']}{' … ' + x['to'] if x['to'] else ''}: " + "; ".join([f"CH {x['sec']}, p. {x['a']}" + (f"-{x['z']}" if x["z"] > x["a"] else ""), *x["rest"]]) + "." for x in out)


def written(plan: dict, short: bool) -> str:
    import narration_ear as N
    order, by = [], {}
    for p in N.read(ROOT / plan["script"]):
        if p["kind"] == "chapter":
            order.append(p["text"])
            by[p["text"]] = {"A": [], "R": []}
        elif p["kind"] in ("A", "R") and p["at"] not in by[order[-1]][p["kind"]]:
            by[order[-1]][p["kind"]].append(p["at"])
    lines = ["Sources, chapter by chapter:"]
    for c in order:
        out, secs = [], {}
        for at in by[c]["A"]:
            s, _, k = at.partition(".")
            secs.setdefault(int(s), []).append(int(k))
        for s, ks in secs.items():
            pp = [pages()[f"{s}.{k}"] for k in ks]
            a, z = min(x[0] for x in pp), max(x[1] for x in pp)
            pg = f"p. {a}" + (f"-{z}" if z > a else "")
            out.append(f"CH {place(s, True)}, {pg}" if short else f"Chayei HaNefesh, {place(s)}, {pg}, § " + ", ".join(map(str, sorted(ks))))
        chs = []
        for at in by[c]["R"]:
            g, k = at.split(".")[:2]
            t = "introduction to the Guide" if g == "0" else f"Guide {g}, introduction" if k == "0" else f"Guide {g}:{k}"
            if t not in chs:
                chs.append(t)
        out += chs + ((plan.get("verses") or {}).get(c) or [])
        lines.append(f"• {c}: " + "; ".join(out) + ".")
    if short:
        return "\n".join(lines + ["", "CH: Chayei HaNefesh by Rabbi Abraham Abulafia, part:secret, by the pages of Amnon Gross’s Hebrew edition (Jerusalem, 2001). Guide: the Guide for the Perplexed by the Rambam, part:chapter, "
                                   "in the Hebrew of Rabbi Shmuel Ibn Tibbon. The English here is made from the Hebrew."])
    lines += ["", "Chayei HaNefesh by Rabbi Abraham Abulafia: the Hebrew edition of Amnon Gross (Jerusalem, 2001), by its pages; § is the paragraph. "
              "The Guide for the Perplexed by the Rambam: the Hebrew of Rabbi Shmuel Ibn Tibbon, by part and chapter. The English here is made from the Hebrew."]
    return "\n".join(lines)


if __name__ == "__main__":
    print(sources(yaml.safe_load(Path(sys.argv[1]).read_text(encoding="utf-8"))))
