#!/usr/bin/env python3
"""The library of the moving pictures (animation/README.md): find one, look at it, index them all.

  animation.py find <words>             pictures whose name, description or parts hold all the words
  animation.py still <plan> [name ...]  a sheet of 12 moments of each picture, its cues timed from the text (before there is a recording) → output/animation/<plan>/<slug>.png
  animation.py index [--stills]         writes animation/INDEX.md from every plan's narration and pictures; --stills draws the small picture of each (only the changed ones)
  animation.py --check                  every picture named in a narration has its file and its class, and INDEX.md is current
"""
import argparse, ast, functools, importlib.util, re, sys, types
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT)]
LIB, OUT = ROOT / "animation", ROOT / "output" / "animation"
PARTS = {"morph": "letters change places", "turn": "letters change places", "weigh": "a sum of letters", "Sums": "a sum of letters", "Steps": "a ladder of lights", "steps": "a ladder of lights",
         "flame": "a flame", "flames": "fire", "stars": "stars", "gather": "points gather", "glyphs": "points become letters", "beam": "a stream of light", "ground": "ground",
         "ring": "a ring", "orb": "lights", "mark": "vowel points", "Words": "Hebrew words with their English", "Table": "a table", "noise": "cloud, water or earth"}


def slug(name):
    return re.sub(r"\W+", "_", name.lower()).strip("_")


@functools.lru_cache(None)
def classes(path):
    """Every class of a file, with the names it uses: (its line, the names)."""
    out = {}
    for n in ast.parse(path.read_text()).body:
        if isinstance(n, ast.ClassDef):
            use = {x.attr for x in ast.walk(n) if isinstance(x, ast.Attribute)} | {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}
            out[n.name] = (n.lineno, use)
    return out


def pictures():
    """Every picture of every plan that has a narration: dicts of plan, name, what it shows, file, class, line, parts."""
    for f in sorted((ROOT / "booklets" / "narration").glob("*.yaml")):
        plan = yaml.safe_load(f.read_text())
        if not isinstance(plan, dict) or not plan.get("pictures") or not plan.get("script"):
            continue
        d = ROOT / plan["pictures"]
        for m in re.findall(r"^\[picture: ([^\]]*)\]", (ROOT / plan["script"]).read_text(), re.M):
            name, _, shows = [x.strip() for x in m.partition("|")]
            made = d / f"{slug(name)}.py"
            if made.exists() and "Written by scripts/pamphlet-narration.py; never by hand" in made.read_text(encoding="utf-8")[:120]:
                continue                                                        # the letters, sums and tables a pamphlet makes by itself: Words, Sums, Table of parts.py
            p = dict(plan=f.stem, title=plan["title"], name=name, shows=shows, slug=slug(name), file=d / f"{slug(name)}.py", cls="Picture", line=1, parts=[])
            if p["file"].exists():
                s = re.search(r"^from (\w+) import (\w+) as Picture", p["file"].read_text(), re.M)
                g = re.search(r"^Picture = again\('([^']+)', '(\w+)'", p["file"].read_text(), re.M)
                if s:
                    p["file"], p["cls"] = next(x for x in (d / f"{s[1]}.py", d.parent / f"{s[1]}.py") if x.exists()), s[2]
                elif g:
                    p["file"], p["cls"] = ROOT / g[1], g[2]
                c = classes(p["file"]).get(p["cls"])
                p["ok"] = bool(c)
                if c:
                    p["line"], p["parts"] = c[0], sorted({PARTS[u] for u in c[1] if u in PARTS})
            else:
                p["ok"] = False
            yield p


def draw(plan_name, want=None, n=12):
    """(name, the moments of a picture as images, its length): the words timed at 148 a minute from the text."""
    import numpy as np
    import skia
    from PIL import Image
    import narration_ear as N
    plan = yaml.safe_load((ROOT / "booklets" / "narration" / f"{plan_name}.yaml").read_text())
    pieces, folder = N.read(ROOT / plan["script"]), ROOT / plan["pictures"]
    buf = np.zeros((1080, 1920, 4), np.uint8)
    surf = skia.Surface(buf, colorType=skia.ColorType.kBGRA_8888_ColorType)
    film = types.SimpleNamespace(skia=skia, buf=buf)
    for x in ("base", "lib", "kit", "a", "b", "c", "letters", "world", "hand"):       # another video's helpers of the same name
        sys.modules.pop(x, None)
    sys.path[:] = [x for x in sys.path if not x.endswith("/pictures")]
    for i, p in enumerate(pieces):
        name = p["text"].partition("|")[0].strip() if p["kind"] == "picture" else None
        if not name or (want and slug(name) not in want):
            continue
        hold = (plan.get("holds") or {}).get(name, [1.5, 2.5])
        t, ws = hold[0], []
        for q in pieces[i + 1:]:
            if q["kind"] in ("dark", "chapter", "picture"):
                break
            for s in N.sentences(q["text"]):
                for w in s.split():
                    ws.append((w, t, t + .10 + .055 * len(w)))
                    t += .12 + .055 * len(w)
                t += .55
            t += .9
        L = t - 1.45 + hold[1]
        try:
            sp = importlib.util.spec_from_file_location(slug(name), folder / f"{slug(name)}.py")
            m = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(m)
            P, ims = m.Picture(film, N.Said(ws, 0), L), []
            for k in range(n):
                c = surf.getCanvas()
                c.clear(skia.Color(*N.GROUND))
                c.save()
                P.draw(c, .72 * L if n == 1 else .6 + (L - 1.2) * k / (n - 1))
                c.restore()
                surf.flushAndSubmit()
                ims.append(Image.fromarray(buf[:880, :, [2, 1, 0]].copy()))
            yield name, ims, L
        except Exception as e:                                                  # one that fails does not stop the others
            print(f"NOT DRAWN {plan_name}: {name}: {e}")


def index_text(ps):
    out = ["# The moving pictures", "", "Written by `python scripts/animation.py index`; never by hand. How to use one again: [README.md](README.md). Search: `python scripts/animation.py find <words>`.", "",
           f"{len(ps)} pictures in {len({p['plan'] for p in ps})} videos.", ""]
    for part in sorted({x for p in ps for x in p["parts"]}):
        out.append(f"- **{part}**: " + ", ".join(p["name"] for p in ps if part in p["parts"]))
    for plan in dict.fromkeys(p["plan"] for p in ps):
        mine = [p for p in ps if p["plan"] == plan]
        out += ["", f"## {mine[0]['title']}", "", "| | picture | what it shows | code |", "|---|---|---|---|"]
        for p in mine:
            im = f"![](stills/{plan}/{p['slug']}.jpg)" if (LIB / "stills" / plan / f"{p['slug']}.jpg").exists() else ""
            out.append(f"| {im} | {p['name']} | {p['shows'].replace('|', '/')} | [{p['cls']}](../{p['file'].relative_to(ROOT)}#L{p['line']}) |")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", nargs="*")
    ap.add_argument("--stills", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    ps = list(pictures())
    cmd = a.what[0] if a.what else ""
    if a.check:
        bad = [f"{p['plan']}: {p['name']}: no file or no class" for p in ps if not p["ok"]]
        if not (LIB / "INDEX.md").exists() or (LIB / "INDEX.md").read_text() != index_text(ps):
            bad.append("animation/INDEX.md is not current: python scripts/animation.py index --stills")
        print("\n".join(bad) or f"{len(ps)} pictures: all have their code, the index is current")
        sys.exit(bool(bad))
    if cmd == "find":
        for p in ps:
            if all(w.lower() in " ".join([p["name"], p["shows"], p["cls"], *p["parts"]]).lower() for w in a.what[1:]):
                print(f"{p['name']}  ({p['title']})\n    {p['shows']}\n    {p['file'].relative_to(ROOT)}:{p['line']} {p['cls']}  [{', '.join(p['parts'])}]")
    elif cmd == "still":
        from PIL import Image
        d = OUT / a.what[1]
        d.mkdir(parents=True, exist_ok=True)
        for name, ims, L in draw(a.what[1], {slug(x) for x in a.what[2:]}):
            sh = Image.new("RGB", (1928, 1188))
            for k, im in enumerate(ims):
                sh.paste(im.resize((640, 293)), (k % 3 * 644, k // 3 * 297))
            sh.save(d / f"{slug(name)}.png")
            print(f"{L:5.1f}s  {(d / slug(name)).relative_to(ROOT)}.png")
    elif cmd == "index":
        if a.stills:
            for plan in dict.fromkeys(p["plan"] for p in ps):
                d = LIB / "stills" / plan
                d.mkdir(parents=True, exist_ok=True)
                old = {p["slug"] for p in ps if p["plan"] == plan and p["ok"] and not ((d / f"{p['slug']}.jpg").exists() and (d / f"{p['slug']}.jpg").stat().st_mtime > p["file"].stat().st_mtime)}
                for name, ims, _ in draw(plan, old, 1) if old else ():
                    ims[0].resize((384, 176)).save(d / f"{slug(name)}.jpg", quality=82)
        (LIB / "INDEX.md").write_text(index_text(ps))
        print(f"animation/INDEX.md: {len(ps)} pictures")
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
