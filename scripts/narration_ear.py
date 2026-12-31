"""A narration written for the ear, made into a video (skill `hold-the-listener`; called by scripts/build-narration.py for a plan with `script:`).

The script is the file scripts/check-listen.py reads (A / R / ours, pictures). From it:
  read()      the pieces, each with its speaker and its chapter
  voice()     the reading, sentence by sentence, and the moment each word is said
  screens()   what stands on the screen from when to when
  frame()     one picture of the video at a moment: the words lighting as they are said, and a moving picture over them where the script has one
  video()     all of it, chapter by chapter side by side, joined with the sound

The time of a word comes from the voice itself: the timed export of the same Kokoro model gives a duration for each sound; the sounds of each word are found in the sentence
by aligning its own pronunciation with it. Checked against Whisper's ear by `--heard` (prompts/narration-rules.md, "A narration for the ear").
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELS = Path(os.environ.get("KOKORO_DIR", Path.home() / ".cache" / "sefer-forge" / "kokoro"))
TIMED = ("kokoro-v1.0-timed.onnx", "https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX-timestamped/resolve/main/onnx/model.onnx")
VOICES = ("voices-v1.0.bin", "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin")
RATE, HOP = 24000, 600          # one unit of the model's durations is 600 samples
# Silence, in seconds: after a sentence, after a piece, before a chapter's first words, after a piece that ends a chapter
GAP = {"sentence": 0.5, "piece": 1.35, "chapter": 3.2, "end": 1.6}


def _module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---------------------------------------------------------------- the script

def talks(p: dict) -> bool:
    """Said aloud: ours, or a speaker's (one capital letter: A Abulafia, R the Rambam, and any other the plan's `speakers:` names)."""
    return p["kind"] == "ours" or (len(p["kind"]) == 1 and p["kind"].isupper())


def read(script: Path) -> list[dict]:
    """The pieces in order: {kind: A | R | ours | chapter | picture | dark, text, chapter: its number}."""
    head, pieces = _module("check_listen", ROOT / "scripts" / "check-listen.py").read(script)
    n = -1
    for p in pieces:
        n += p["kind"] == "chapter"
        p["chapter"] = max(n, 0)
    return pieces


def sentences(text: str) -> list[str]:
    """Said in one breath each: at . ? ! and at a colon or semicolon, never leaving a scrap of two words alone."""
    parts = [s for s in re.split(r"(?<=[.?!;:])\s+(?=\S)", text) if s]
    out = []
    for s in parts:
        if out and len(out[-1].split()) < 3 and out[-1][-1] in ":;,":
            out[-1] += " " + s
        else:
            out.append(s)
    return out


# ---------------------------------------------------------------- the voice

class Voice:
    """Kokoro, with the moment of every word."""

    def __init__(self, voice: str, speed: float, say: dict, spoken):
        import numpy as np
        from kokoro_onnx import Kokoro
        import onnxruntime as ort
        for name, url in (TIMED, VOICES):
            if not (MODELS / name).exists():
                MODELS.mkdir(parents=True, exist_ok=True)
                print(f"  downloading {name} into {MODELS} ...")
                part = MODELS / (name + ".part")
                urllib.request.urlretrieve(url, part)
                part.replace(MODELS / name)
        self.np = np
        opt = ort.SessionOptions()
        opt.log_severity_level = 3
        self.sess = ort.InferenceSession(str(MODELS / TIMED[0]), opt, providers=["CPUExecutionProvider"])
        self.k = Kokoro.from_session(self.sess, str(MODELS / "voices-v1.0.bin"))
        self.style, self.speed, self.say, self.spoken = self.k.get_voice_style(voice), speed, say, spoken
        self.lang = "en-gb" if voice.startswith("b") else "en-us"
        self.cache: dict[str, str] = {}
        self.key = f"{voice} {speed}"

    def sounds(self, text: str) -> str:
        if text not in self.cache:
            vocab = self.k.tokenizer.vocab
            self.cache[text] = "".join(c for c in self.k.tokenizer.phonemize(text, self.lang) if c in vocab)
        return self.cache[text]

    def sentence(self, text: str):
        """(samples, [(start, end) of each word of the text as written])"""
        np = self.np
        said = self.spoken(re.sub(r"[“”\[\]()]", "", text), self.say, self.lang)
        ph = self.sounds(said)
        ids = [0, *(self.k.tokenizer.vocab[c] for c in ph), 0]
        wav, dur = self.sess.run(None, {"input_ids": np.array([ids], np.int64), "style": self.style[len(ids) - 2].reshape(1, 256).astype(np.float32),
                                        "speed": np.array([self.speed], np.float32)})
        wav, dur = wav[0], np.maximum(1, np.round(dur[0]))            # it speaks each sound for a whole number of steps: counted unrounded, the last words of a long passage came .4 s late (2026-12-31)
        edge = np.concatenate([[0], np.cumsum(dur)]) * HOP / RATE
        # the silence the model leaves before and after: cut to a breath
        loud = np.flatnonzero(np.abs(wav) > 0.01)
        a, z = max(0, loud[0] - int(.03 * RATE)), min(len(wav), loud[-1] + int(.12 * RATE))
        wav = wav[a:z]
        shift = a / RATE + 3 * HOP / RATE                            # the model's first unit runs three hops long (its own authors take them off): measured, 0.06 s
        words = text.split()
        owner = []                                                   # the word each sound of the words said one by one belongs to
        alone = ""
        for i, w in enumerate(words):
            p = re.sub(r"[^\w]", "", self.sounds(self.spoken(re.sub(r"[“”\[\]()]", "", w), self.say, self.lang)))
            alone += p
            owner += [i] * len(p)
        at = [j for j, c in enumerate(ph) if re.match(r"\w", c)]       # the sounds that are sounds, by their place in the sentence
        pairs = align(alone, "".join(ph[j] for j in at))
        first: dict[int, int] = {}
        last: dict[int, int] = {}
        for x, y in pairs:
            first.setdefault(owner[x], at[y])
            last[owner[x]] = at[y]
        spans, prev = [], 0.0
        for i in range(len(words)):
            s = edge[first[i] + 1] - shift if i in first else prev
            e = edge[last[i] + 2] - shift if i in last else s + .05
            s = max(prev if spans else 0.0, s)
            spans.append((float(s), float(max(e, s + .04))))
            prev = s + .02
        return wav, spans


class Whole:
    """Qwen3-TTS (scripts/narration_voice.py, in an environment of its own): every passage read whole, not sentence by sentence (Ronnie, 2026-12-31: "it is a bit choppy ... smooth narration").
    In the plan: `reader: {speaker: ..., instruct: ..., say: {word: as it is said}}`. The environment and the two models: QWEN_PYTHON, QWEN_MODEL, QWEN_EAR (docs/narration-voice.md)."""

    def __init__(self, reader: dict):
        self.r = reader
        self.say = {k.lower(): w for k, w in (reader.get("say") or {}).items()}
        self.key = f"{reader['speaker']} | {reader.get('instruct', '')} | {reader.get('seed', 7)}"

    def words(self, text: str) -> list[str]:
        out = []
        for w in re.sub(r"[“”\[\]()]", "", text).split():
            core = re.sub(r"^\W+|\W+$", "", w)
            out.append(w.replace(core, self.say[core.lower()]) if core.lower() in self.say else w)
        return out

    def file(self, text: str, store: Path) -> Path:
        return store / (hashlib.sha1(f"{self.key} {' '.join(self.words(text))}".encode()).hexdigest()[:20] + ".whole.npz")

    def read(self, spoken: list[dict], store: Path) -> None:
        jobs = [{"words": self.words(p["text"]), "out": str(self.file(p["text"], store))} for p in spoken]
        if all(Path(j["out"]).exists() for j in jobs):
            return
        left, two = [j for j in jobs if not Path(j["out"]).exists()], []
        for k in range(2):                                      # two readers side by side, two cores each
            f = store / f"jobs-{k}.json"
            f.write_text(json.dumps({"model": os.environ["QWEN_MODEL"], "aligner": os.environ["QWEN_EAR"], "speaker": self.r["speaker"], "instruct": self.r.get("instruct"), "seed": self.r.get("seed", 7),
                                     "threads": max(1, (os.cpu_count() or 4) // 2), "jobs": left[k::2]}, ensure_ascii=False), encoding="utf-8")
            if left[k::2]:
                two.append(subprocess.Popen([os.environ["QWEN_PYTHON"], "-u", str(ROOT / "scripts/narration_voice.py"), str(f)]))
        if any([p.wait() for p in two]):
            sys.exit("  the voice stopped; what it read is kept, run again")


def align(a: str, b: str) -> list[tuple[int, int]]:
    """The pairs of places of two strings that answer to each other (least edits; a changed sound still answers)."""
    n, m = len(a), len(b)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        D[i][0] = i
    for j in range(m + 1):
        D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i - 1][j - 1] + (a[i - 1] != b[j - 1]), D[i - 1][j] + 1, D[i][j - 1] + 1)
    out, i, j = [], n, m
    while i and j:
        if D[i][j] == D[i - 1][j - 1] + (a[i - 1] != b[j - 1]):
            out.append((i - 1, j - 1))
            i, j = i - 1, j - 1
        elif D[i][j] == D[i - 1][j] + 1:
            i -= 1
        else:
            j -= 1
    return out[::-1]


LONG = 440                                                   # sounds in one breath of Kokoro: it takes 510, and hurries near the end of what it can take


def breaths(v: Voice, parts: list[str]) -> list[list[str]]:
    """The sentences of a passage in as few readings as they go into, so that the melody runs on from one to the next (Ronnie, 2026-12-31: "I actually like the original narration the best, just feed it full paragraphs")."""
    size = [len(v.sounds(v.spoken(s, v.say, v.lang))) + 1 for s in parts]
    if sum(size) <= LONG:
        return [parts]
    n = -(-sum(size) // LONG)                                 # about even, so that none is left with a few words alone
    out, now, room = [[]], 0, sum(size) / n
    for s, k in zip(parts, size):
        if out[-1] and (now + k > LONG or now + k / 2 > room) :
            out.append([])
            now = 0
        out[-1].append(s)
        now += k
    return out


def voice(pieces: list[dict], v: Voice, gap: dict, lead: float, out: Path):
    """The whole reading: samples, and in every piece `start`, `end` and `words` [(word, start, end)]. A sentence already read with this voice is taken from the cache."""
    import numpy as np
    gap = {**GAP, **(gap or {})}
    store = out / "sentences"
    store.mkdir(parents=True, exist_ok=True)
    audio, t = [np.zeros(int(lead * RATE), np.float32)], lead
    spoken = [p for p in pieces if talks(p)]
    if isinstance(v, Whole):
        v.read(spoken, store)
    for i, p in enumerate(pieces):
        if p["kind"] == "chapter":
            p["start"] = t
            quiet = gap["chapter"] if p["chapter"] else 0.0              # the first line of all has nothing before it
            p["quiet"] = quiet
            audio.append(np.zeros(int(quiet * RATE), np.float32))
            t += quiet
            continue
        if p["kind"] in ("picture", "dark"):
            p["start"] = t
            hold = float(p.get("hold", 0))
            if hold > 0:
                audio.append(np.zeros(int(hold * RATE), np.float32))
                t += hold
            continue
        p["start"], p["words"], p["breaths"] = t, [], []
        parts = sentences(p["text"])
        if isinstance(v, Whole):                                           # read whole, in one breath: the times of its words are laid over it
            z = np.load(v.file(p["text"], store))
            wav, ws = z["wav"], p["text"].split()
            assert len(ws) == len(z["spans"]), p["text"]
            p["words"] = [(w, round(t + float(a), 3), round(t + float(b), 3)) for w, (a, b) in zip(ws, z["spans"])]
            n = 0
            for s in parts:
                n += len(s.split())
                p["breaths"].append(n)
            audio.append(np.asarray(wav, np.float32))
            t += len(wav) / RATE
            p["end"] = t
            nxt = next((q for q in pieces[i + 1:] if talks(q) or q["kind"] == "chapter"), None)
            quiet = gap["end"] if nxt is None or nxt["kind"] == "chapter" else gap["piece"]
            audio.append(np.zeros(int(quiet * RATE), np.float32))
            t += quiet
            continue
        runs = breaths(v, parts) if getattr(v, "whole", False) else [[s] for s in parts]
        parts = [" ".join(r) for r in runs]
        for j, s in enumerate(parts):
            f = store / (hashlib.sha1(f"{v.key} {v.spoken(s, v.say, v.lang)}".encode()).hexdigest()[:20] + ".npz")
            if f.exists():
                z = np.load(f)
                wav, spans = z["wav"], z["spans"]
            else:
                wav, spans = v.sentence(s)
                np.savez(f, wav=wav, spans=np.array(spans))
            for w, (a, b) in zip(s.split(), spans):
                p["words"].append((w, round(t + float(a), 3), round(t + min(float(b), len(wav) / RATE), 3)))       # the silence after a full stop is not the word's
            n = len(p["words"]) - len(s.split())
            for one in runs[j]:
                n += len(one.split())
                p["breaths"].append(n)
            audio.append(np.asarray(wav, np.float32))
            t += len(wav) / RATE
            p["end"] = t
            last = j == len(parts) - 1
            nxt = next((q for q in pieces[i + 1:] if talks(q) or q["kind"] == "chapter"), None)
            quiet = gap["sentence"] if not last else gap["end"] if nxt is None or nxt["kind"] == "chapter" else gap["piece"]
            if not last and s[-1] in ":;,":
                quiet *= .7
            audio.append(np.zeros(int(quiet * RATE), np.float32))
            t += quiet
    return np.concatenate(audio), t


def heard(wav: Path, pieces: list[dict], until: float) -> list[tuple[float, str, float]]:
    """Whisper's own times for the words, against ours: [(difference, word, at)], for the words both have in the same order."""
    import difflib
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    cut = wav.with_name("heard.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-t", str(until), "-ar", "16000", str(cut)], check=True)
    seg, _ = m.transcribe(str(cut), word_timestamps=True, language="en")
    w1 = [(re.sub(r"\W", "", w.word).lower(), w.start) for s in seg for w in s.words]
    w0 = [(re.sub(r"\W", "", w).lower(), a) for p in pieces for w, a, b in p.get("words", []) if a < until]
    sm = difflib.SequenceMatcher(None, [w for w, _ in w0], [w for w, _ in w1], autojunk=False)
    return [(w1[b + k][1] - w0[a + k][1], w0[a + k][0], w0[a + k][1]) for a, b, n in sm.get_matching_blocks() for k in range(n)], w0, w1


# ---------------------------------------------------------------- the screen

W, H, FPS = 1920, 1080, 30
GROUND = (26, 23, 20)                                     # the read-along's warm near-black
INK = {"A": (230, 198, 134), "R": (158, 190, 212), "ours": (228, 221, 207), "P": (170, 198, 160), "B": (170, 198, 160), "G": (170, 198, 160),
       "S": (222, 176, 128), "K": (222, 176, 128), "C": (222, 176, 128), "Q": (170, 198, 160)}      # the text gold (another book of his a shade redder), the Rambam a pale blue, ours ivory
BRONZE = (150, 128, 96)
DIM = 0.24                                                # a word before it is said
FONT = ROOT / "templates" / "fonts"
CLOSE = 7.5                                              # seconds, after the last words
OPEN = 3.4                                               # and before the first: the title card (Ronnie, 2026-12-31)


class Type:
    """One font at one size, shaped (kerning and ligatures) by HarfBuzz, drawn by Skia."""
    faces: dict = {}

    def __init__(self, file: str, size: float):
        import skia
        import uharfbuzz as hb
        if file not in Type.faces:
            blob = hb.Blob.from_file_path(str(FONT / file))
            Type.faces[file] = (skia.Typeface.MakeFromFile(str(FONT / file)), hb.Face(blob))
        tf, face = Type.faces[file]
        self.skia, self.hb, self.size = skia, hb, size
        self.font = skia.Font(tf, size)
        self.font.setSubpixel(True)
        self.font.setEdging(skia.Font.Edging.kAntiAlias)
        self.font.setHinting(skia.FontHinting.kNone)
        self.shaper = hb.Font(face)
        self.unit = size / face.upem
        self.made: dict = {}

    def shape(self, s: str, space: float = 0.0):
        """(blob, width) of a run of letters; `space` is added between them."""
        k = (s, space)
        if k not in self.made:
            b = self.hb.Buffer()
            b.add_str(s)
            b.guess_segment_properties()
            self.hb.shape(self.shaper, b, {"liga": space == 0, "kern": True})
            x, ids, pos = 0.0, [], []
            for g, q in zip(b.glyph_infos, b.glyph_positions):
                ids.append(g.codepoint)
                pos.append(self.skia.Point(x + q.x_offset * self.unit, -q.y_offset * self.unit))
                x += q.x_advance * self.unit + space
            tb = self.skia.TextBlobBuilder()
            if ids:
                tb.allocRunPos(self.font, ids, pos)
            self.made[k] = (tb.make(), x - (space if ids else 0))
        return self.made[k]


def lines(widths: list[float], gap: float, limit: float) -> list[tuple[int, int]]:
    """The words broken into lines as even as they can be, no line past the limit, and no word left alone on the last."""
    n = len(widths)
    pre = [0.0]
    for w in widths:
        pre.append(pre[-1] + w)
    size = lambda i, j: pre[j] - pre[i] + gap * (j - i - 1)              # noqa: E731
    i = least = 0
    while i < n:                                                         # the fewest lines it takes
        j = i + 1
        while j < n and size(i, j + 1) <= limit:
            j += 1
        i, least = j, least + 1
    target = size(0, n) / least
    table = {(0, 0): (0.0, None)}
    for k in range(1, least + 1):
        for j in range(1, n + 1):
            for i in range(j):
                if (k - 1, i) in table and size(i, j) <= limit:
                    c = table[k - 1, i][0] + (size(i, j) - target) ** 2 + (1e7 if j - i == 1 and least > 1 else 0)
                    if (k, j) not in table or c < table[k, j][0]:
                        table[k, j] = (c, i)
    out, j = [], n
    for k in range(least, 0, -1):
        i = table[k, j][1]
        out.append((i, j))
        j = i
    return out[::-1]


SIZES = ((46, 108), (110, 88), (10 ** 9, 74))             # the letters of a screen, by how much stands on it
LOW = ((60, 66), (10 ** 9, 58))                            # the same, under a picture
WIDE, WIDE_LOW, MOST = 1500, 1560, 4


def screens(pieces: list[dict], end: float) -> list[dict]:
    """What stands on the screen, from when to when: {start, end, kind, words, size, rows, low}."""
    out, up = [], None
    for p in pieces:
        if p["kind"] == "picture":
            up = p
        elif p["kind"] in ("dark", "chapter"):
            up = None
        if not talks(p):
            continue
        cuts = [0, *p["breaths"]]
        runs = [p["words"][a:b] for a, b in zip(cuts, cuts[1:])]
        low = up is not None
        most, wide = (2, WIDE_LOW) if low else (MOST, WIDE)
        fits = lambda ws: laid(ws, low)["n"] <= most                     # noqa: E731
        parts = []
        for r in runs:                                                   # a sentence too long for one screen parts at a comma near its middle
            stack = [r]
            while stack:
                q = stack.pop(0)
                if fits(q):
                    parts.append(q)
                    continue
                total = sum(len(w[0]) + 1 for w in q)
                best, at, seen = math.inf, len(q) // 2, 0
                for i, w in enumerate(q[:-1]):
                    seen += len(w[0]) + 1
                    c = abs(seen - total / 2) - (0.3 * total if w[0][-1] in ",;:" else 0)
                    if c < best and i > 1:
                        best, at = c, i + 1
                stack[:0] = [q[:at], q[at:]]
        joined = [parts[0]]
        for q in parts[1:]:                                              # short sentences stand together while they fill no more than the screen
            if fits(joined[-1] + q) and sum(len(w[0]) + 1 for w in joined[-1] + q) <= (105 if low else 150):
                joined[-1] = joined[-1] + q
            else:
                joined.append(q)
        for q in joined:
            out.append({"kind": p["kind"], "words": q, "start": q[0][1], "low": low, "chapter": p["chapter"], **laid(q, low)})
    for s in out:
        s.update({"start": s["start"] - .22, "in": .28, "out": .3})
    for s, n in zip(out, out[1:] + [None]):
        last = s["words"][-1][2]
        if n is None:
            s["end"] = min(end, last + 9)
        elif n["words"][0][1] - last > .62:                              # a breath between them: the one goes, then the other comes
            s["end"] = min(n["words"][0][1] - .26, last + 1.9)
        else:                                                            # one sentence over two screens, or a short breath: they change just before the next word, quickly; the last word stands through the silence
            nxt = n["words"][0][1]
            s["end"], s["out"] = max(last + .05, nxt - .20, min(nxt + .06, s["words"][-1][1] + .30)), .10
            n["start"], n["in"] = s["end"], .10
            s["out"] = min(.10, max(.02, s["end"] - s["words"][-1][1] - .151))      # in quick speech the last word has its moment before the line goes
    return out


def laid(ws: list, low: bool) -> dict:
    chars = sum(len(w[0]) + 1 for w in ws)
    size = next(s for most, s in (LOW if low else SIZES) if chars <= most)
    t = face("EBGaramond-Regular.ttf", size)
    widths = [t.shape(w[0])[1] for w in ws]
    gap = t.shape(" ")[1] * 1.04
    rows = lines(widths, gap, WIDE_LOW if low else WIDE)
    return {"size": size, "rows": rows, "widths": widths, "gap": gap, "n": len(rows)}


_faces: dict = {}


def face(file: str, size: float) -> Type:
    if (file, size) not in _faces:
        _faces[file, size] = Type(file, size)
    return _faces[file, size]


def ease(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def shown(t: float, a: float, z: float, into: float = .3, out: float = .35) -> float:
    """How much of a thing is seen at t, that comes at a and is gone at z."""
    return ease((t - a) / into) * ease((z - t) / out)


class Film:
    """The whole of it, ready to be asked for any moment."""

    def __init__(self, pieces: list[dict], end: float, plan: dict, script_title: str):
        import numpy as np
        import skia
        self.np, self.skia, self.plan, self.end = np, skia, plan, end
        self.buf = np.zeros((H, W, 4), np.uint8)
        self.surface = skia.Surface(self.buf, colorType=skia.ColorType.kBGRA_8888_ColorType)
        self.canvas = self.surface.getCanvas()
        self.screens = screens(pieces, end)
        self.chapters = [p for p in pieces if p["kind"] == "chapter"]
        for c, n in zip(self.chapters, self.chapters[1:] + [None]):
            c["end"] = n["start"] if n else end
        self.pictures = []
        for i, p in enumerate(pieces):
            if p["kind"] == "picture":
                z = next((q for q in pieces[i + 1:] if q["kind"] in ("dark", "chapter", "picture")), None)
                said = [w for q in pieces[i + 1:pieces.index(z) if z else None] for w in q.get("words", [])]
                name = p["text"].partition("|")[0].strip()
                stop = z["start"] + float(z.get("hold", 0)) - .3 if z else end        # and it is gone before the next words come
                self.pictures.append({"name": name, "start": p["start"] - .1, "end": min(stop, end), "said": said})
                for s in self.screens:
                    if not s["low"] and s["start"] < p["start"] - .1 < s["end"]:
                        s["end"] = p["start"] - .1
        self.live: dict = {}

    def ink(self, rgb, alpha: float):
        return self.skia.Paint(AntiAlias=True, Color=self.skia.Color(*rgb, int(round(255 * min(1, max(0, alpha))))))

    def picture(self, p: dict):
        if p["name"] not in self.live:
            slug = re.sub(r"\W+", "_", p["name"].lower()).strip("_")
            m = _module(f"picture_{slug}", ROOT / self.plan["pictures"] / f"{slug}.py")
            self.live[p["name"]] = m.Picture(self, Said(p["said"], p["start"]), p["end"] - p["start"])
        return self.live[p["name"]]

    def frame(self, t: float):
        c, sk = self.canvas, self.skia
        c.clear(sk.Color(*GROUND))
        for p in self.pictures:
            if p["start"] <= t < p["end"]:
                c.save()
                self.picture(p).draw(c, t - p["start"])
                c.restore()
        for ch in self.chapters:
            if ch["start"] <= t < ch["end"]:
                quiet = ch["quiet"]
                a = shown(t, ch["start"] + .35, ch["start"] + quiet - .25, .7, .6) if quiet else 0
                if a > 0:
                    big = face("EBGaramond-Regular.ttf", 92)
                    b, w = big.shape(ch["text"])
                    c.drawTextBlob(b, (W - w) / 2, H / 2 + 26, self.ink(BRONZE, a))
                a = shown(t, ch["start"] + quiet + .2, ch["end"] - .1, 1.2, .6) * .62
                for p in self.pictures:                                   # a picture has the screen to itself, but for the words
                    a *= 1 - shown(t, p["start"] - .3, p["end"] + .5, .5, .8)
                if a > 0:
                    b, w = face("EBGaramond-Regular.ttf", 30).shape(ch["text"].upper(), 4)
                    c.drawTextBlob(b, (W - w) / 2, 74, self.ink(BRONZE, a))
        for s in self.screens:
            if s["start"] <= t < s["end"]:
                self.words(c, s, t)
        self.speaker(c, t)
        self.card(c, 1.0 - ease((t - OPEN + 1.0) / .8))                   # the title stands from the first picture of all, before anyone presses play
        self.card(c, shown(t, self.end + .6, self.end + CLOSE - .8, 1.4, 1.2))
        self.surface.flushAndSubmit()
        return self.buf

    def card(self, c, a: float):
        """The name of the book and of the one who wrote it, on the dark: at the opening, after the last words, and as the picture of the video on YouTube."""
        if a <= 0:
            return
        big = face("EBGaramond-Regular.ttf", 156)
        b, w = big.shape(self.plan["title"])
        c.drawTextBlob(b, (W - w) / 2, H / 2 + 4, self.ink(INK["A"], a))
        b, w = face("EBGaramond-Regular.ttf", 62).shape(self.plan["series"])
        c.drawTextBlob(b, (W - w) / 2, H / 2 + 112, self.ink(INK["ours"], a * .82))
        f = self.skia.Font(self.skia.Typeface.MakeFromFile(str(FONT / "FrankRuhlLibre-Regular.ttf")), 40)
        s = "\u05d3\u05f4\u05e1\u05d1"                                  # בס״ד, its letters laid from left to right
        c.drawString(s, W - 84 - f.measureText(s), 92, f, self.ink(BRONZE, a))

    def words(self, c, s: dict, t: float):
        ty = face("EBGaramond-Regular.ttf", s["size"])
        lead = s["size"] * (1.3 if s["n"] > 1 else 1.2)
        block = lead * (s["n"] - 1)
        y = (930 if s["low"] else H / 2 + s["size"] * .30) - block / 2
        a = shown(t, s["start"], s["end"], s["in"], s["out"])
        for r, (i, j) in enumerate(s["rows"]):
            x = (W - (sum(s["widths"][i:j]) + s["gap"] * (j - i - 1))) / 2
            for k in range(i, j):
                w, w0, w1 = s["words"][k]
                lit = DIM + (1 - DIM) * ease((t - w0 + .05) / .2)
                c.drawTextBlob(ty.shape(w)[0], x, y + r * lead, self.ink(INK.get(s["kind"], INK["P"]), a * lit))
                x += s["widths"][k] + s["gap"]

    def speaker(self, c, t: float):
        """The name of the one who speaks, small, under the words: it stays through his silences and goes when another begins."""
        now = [s for s in self.screens if s["start"] <= t]
        if not now:
            return
        s = now[-1]
        run = [s]
        for q in now[-2::-1]:
            if q["kind"] != s["kind"] or q["chapter"] != s["chapter"]:
                break
            run.append(q)
        nxt = next((q for q in self.screens if q["start"] > t), None)
        z = nxt["start"] - .1 if nxt and (nxt["kind"] != s["kind"] or nxt["chapter"] != s["chapter"]) else 1e9
        if nxt is None or (nxt and nxt["chapter"] != s["chapter"]):
            z = s["end"]
        name = (self.plan.get("speakers") or {}).get(s["kind"])
        if name:
            a = shown(t, run[-1]["start"] + .1, z, .8, .4) * .5
            b, w = face("EBGaramond-Regular.ttf", 26).shape(name.upper(), 5)
            c.drawTextBlob(b, (W - w) / 2, 1032, self.ink(INK.get(s["kind"], INK["P"]), a))


class Said:
    """The words said while a picture stands: at("he is not") is the second, from the picture's beginning, at which these words begin."""

    def __init__(self, words: list, start: float):
        self.words = [(re.sub(r"[^\w’]", "", w).lower(), a - start, b - start) for w, a, b in words]

    def at(self, phrase: str, n: int = 1, end: bool = False) -> float:
        want = [re.sub(r"[^\w’]", "", w).lower() for w in phrase.split()]
        for i in range(len(self.words) - len(want) + 1):
            if [w[0] for w in self.words[i:i + len(want)]] == want:
                n -= 1
                if n == 0:
                    return self.words[i + len(want) - 1][2] if end else self.words[i][1]
        raise ValueError(f"these words are not said while the picture stands: {phrase!r}")


# ---------------------------------------------------------------- what must hold before a video is drawn

def faults(film: "Film", pieces: list[dict]) -> list[str]:
    """Every word on the screen while it is said, once; no screen over another or too full; every picture there, on words that are spoken, and standing while they are."""
    bad, S = [], film.screens
    near = lambda t: f"{int(t) // 60}:{t % 60:04.1f}"                        # noqa: E731
    said = [w for p in pieces for w in p.get("words", [])]
    seen = [w for s in S for w in s["words"]]
    if [w[0] for w in said] != [w[0] for w in seen]:
        n = next((i for i, (x, y) in enumerate(zip(said, seen)) if x[0] != y[0]), min(len(said), len(seen)))
        bad.append(f"the words on the screen part from the words said at {near(said[min(n, len(said) - 1)][1])}: “{' '.join(w[0] for w in said[n:n + 5])}”")
    for s, n in zip(S, S[1:] + [None]):
        first, last = s["words"][0], s["words"][-1]
        if first[1] < s["start"] - .13 or last[2] > s["end"] - .04:
            bad.append(f"{near(first[1])}: “{first[0]} … {last[0]}” is said while it is not on the screen")
        elif s["end"] - s["out"] < last[1] + .15:
            bad.append(f"{near(last[1])}: the line goes before its last word, “{last[0]}”, has stood")
        if n and s["end"] > n["start"] + .02:
            bad.append(f"{near(n['start'])}: one screen stands over the one before it")
        if s["n"] > (2 if s["low"] else MOST):
            bad.append(f"{near(first[1])}: {s['n']} lines on one screen")
    for (w, a, b), (x, c, _) in zip(said, said[1:]):
        if c < a or b - a > 2.6:
            bad.append(f"{near(a)}: “{w}” has no sound time to it ({b - a:.1f} s)")
    for k in {s["kind"]: s for s in S}.values():                              # and one line of every speaker
        try:
            film.frame(k["start"] + .5)
        except Exception as e:                                                # noqa: BLE001
            bad.append(f"{near(k['start'])}: a line of “{k['kind']}” cannot be drawn: {type(e).__name__} {e}")
    for p in film.pictures:
        try:
            for u in (.12, .5, .9):                                           # three moments of it with its words, drawn in truth: an error found here costs a second, in the drawing an hour (2026-12-31)
                film.frame(p["start"] + u * (p["end"] - p["start"]))
        except Exception as e:                                                # noqa: BLE001
            bad.append(f"the picture “{p['name']}” cannot be drawn: {type(e).__name__} {e}")
        film.live.pop(p["name"], None)
        for s in S:
            if not s["low"] and s["start"] < p["end"] - .01 and s["end"] > p["start"] + .01:
                bad.append(f"{near(s['start'])}: the words “{s['words'][0][0]} …” stand in the middle of the picture “{p['name']}”")
        if p["said"] and p["said"][-1][2] > p["end"] - .5:
            bad.append(f"the picture “{p['name']}” is gone before its last word")
    return bad


# ---------------------------------------------------------------- the video

def _part(job) -> str:
    """One stretch of the pictures, drawn and pressed by itself."""
    data, plan, end, a, z, path, fps = job
    film = Film(json.loads(Path(data).read_text(encoding="utf-8")), end, plan, "")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                           "-an", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-g", str(fps * 2),
                           "-threads", "1", path], stdin=subprocess.PIPE)
    for n in range(a, z):
        ff.stdin.write(memoryview(film.frame(n / fps)))
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError(f"ffmpeg failed on {path}")
    return path


def _die_with_parent():
    """A build that is stopped takes its workers with it (2026-12-31: four of them went on drawing an old version for half an hour, and slowed all the rest)."""
    try:
        import ctypes
        import signal
        ctypes.CDLL("libc.so.6").prctl(1, signal.SIGKILL)
    except OSError:                                         # not Linux
        pass


def parts_key(data: Path, plan: dict) -> str:
    """A part is kept under the print of all it was made from: a build that was stopped goes on where it stood."""
    folder = ROOT / plan["pictures"] if plan.get("pictures") else None
    made = [data, Path(__file__), *sorted((ROOT / "animation").glob("*.py")), *(sorted([*folder.glob("*.py"), *folder.parent.glob("*.py")]) if folder else [])]
    return hashlib.sha256(b"".join(x.read_bytes() for x in made) + json.dumps(plan, sort_keys=True, default=str).encode()).hexdigest()[:12]


def _whole_part(job):
    """A part that is there is whole: it takes its name only when it is finished."""
    to = Path(job[5])
    if not to.exists():
        half = to.with_name("half-" + to.name)
        _part((*job[:5], str(half), *job[6:]))
        half.rename(to)
    return str(to)


def video(data: Path, plan: dict, end: float, wav: Path, out: Path, loudnorm: str, fps: int = FPS, jobs: int = 0, only: tuple | None = None) -> Path:
    """The whole, or with `only` (from, to) one stretch of it, in seconds."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing
    first, total = (int(only[0] * fps), int(only[1] * fps)) if only else (0, int((end + CLOSE) * fps))
    jobs = jobs or os.cpu_count() or 2
    step = max(fps * 8, min(fps * 60, math.ceil((total - first) / jobs)))
    tmp = out.parent / (out.stem + "-parts")
    tmp.mkdir(exist_ok=True)
    key = parts_key(data, plan)
    work = [(str(data), plan, end, a, min(total, a + step), str(tmp / f"{key}-{i:03}.mp4"), fps) for i, a in enumerate(range(first, total, step))]
    for x in tmp.glob("*.mp4"):
        if not x.name.startswith(key):
            x.unlink()
    done = []
    with ProcessPoolExecutor(jobs, mp_context=multiprocessing.get_context("spawn"), initializer=_die_with_parent) as ex:
        for path in ex.map(_whole_part, work):
            done.append(path)
            print(f"  drawn {min(total - first, len(done) * step) / fps / 60:.1f} of {(total - first) / fps / 60:.1f} minutes", flush=True)
    (tmp / "list.txt").write_text("".join(f"file '{Path(x).resolve()}'\n" for x in done), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), *(["-ss", str(first / fps), "-t", str((total - first) / fps)] if only else []), "-i", str(wav), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", loudnorm + ",apad", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    for x in done:
        Path(x).unlink()
    return out


def thumbnail(plan: dict, out: Path) -> Path | None:
    """`thumb: {picture: <name>, at: <seconds from its start>}` (Ronnie, 2026-12-31: "Picture thumbnails"): that moment of the finished video, and the title large under it. Nothing else is written there: it is seen small."""
    from PIL import Image, ImageDraw, ImageFont
    want = plan.get("thumb")
    if not want or not (out / "video.mp4").exists():
        return None
    p = next((p for p in json.loads((out / "narration.json").read_text(encoding="utf-8")) if p["kind"] == "picture" and p["text"].partition("|")[0].strip() == want["picture"]), None)
    if p is None:
        sys.exit(f"  thumb: no picture “{want['picture']}”")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{p['start'] + want['at']:.2f}", "-i", str(out / "video.mp4"), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    f = Image.frombytes("RGB", (W, H), raw).crop((0, 0, W, 850)).resize((1280, 567), Image.LANCZOS)
    im = Image.new("RGB", (1280, 720), f.getpixel((4, 562)))
    im.paste(f, (0, 0))
    size, d = 124, ImageDraw.Draw(im)
    while d.textlength(plan["title"], font=(ty := ImageFont.truetype(str(FONT / "EBGaramond-Regular.ttf"), size))) > 1080:      # the corner under it is for YouTube's length of the video
        size -= 4
    d.text((640, 630), plan["title"], font=ty, fill=(246, 226, 178), anchor="mm")
    im.save(out / "thumbnail.jpg", quality=94)
    return out / "thumbnail.jpg"


def run(plan: dict, plan_path: Path, argv: list[str], say: dict, bn) -> None:
    """scripts/build-narration.py <plan with script:> [--script | --names | --read | --sample 1,5 [--clip] | --preview 12.5,40 | --video | --heard | --thumbnail]"""
    script = ROOT / plan["script"]
    out = ROOT / bn.OUT / plan_path.stem
    out.mkdir(parents=True, exist_ok=True)
    if "--thumbnail" in argv:                               # of a video already made; it never builds one
        print(f"  {thumbnail(plan, out) or 'no thumb: in the plan, or no video.mp4 to take it from'}")
        return
    pieces = read(script)
    names = [p["text"] for p in pieces if p["kind"] == "chapter"]
    only = [int(x) for x in argv[argv.index("--sample") + 1].split(",")] if "--sample" in argv else None
    if only and len(set(only)) >= len(names):               # every chapter: it is the narration itself (2026-12-31: a whole film was drawn under the name of a sample)
        only = None
    if only:
        pieces = [p for p in pieces if p["chapter"] + 1 in only]
    lock = out / "building"                                 # one build of a plan at a time: two read and drew the same film side by side
    if not {"--script", "--names", "--preview"} & set(argv):
        if lock.exists() and lock.read_text().isdigit() and Path(f"/proc/{lock.read_text()}").exists() and int(lock.read_text()) != os.getpid():
            sys.exit(f"  {plan_path.stem}: a build of it is running already (process {lock.read_text()}); stop it first")
        lock.write_text(str(os.getpid()))
    lines_ = [f"# {p['text']}" if p["kind"] == "chapter" else f"({(plan.get('speakers') or {}).get(p['kind'], '')}) {p['text']}".replace("() ", "")
              for p in pieces if talks(p) or p["kind"] == "chapter"]
    (out / "script.txt").write_text("\n\n".join(lines_) + "\n", encoding="utf-8")
    print(f"  {out / 'script.txt'}  ({sum(len(x.split()) for x in lines_)} words, {len(names) if not only else len(only)} chapters)")
    if "--script" in argv:
        return
    v = Whole(plan["reader"]) if plan.get("reader") and "--names" not in argv else Voice(plan["voice"], plan.get("speed", 1.0), say, bn.spoken)
    v.whole = bool(plan.get("whole"))                       # Kokoro too reads a passage in one breath
    if "--names" in argv:
        text = " ".join(p["text"] for p in pieces if talks(p))
        for w in sorted({*re.findall(r"(?<![\w’])[A-Z][\w’-]*", text), *[k for k in say if k in text]}):
            print(f"  {w:22} {bn.spoken(w, say, v.lang):22} {v.sounds(bn.spoken(w, say, v.lang))}")
        return
    stem = "sample" if only else "narration"
    data, wav = out / f"{stem}.json", out / f"{stem}.wav"
    up = None
    for p in pieces:                                       # a picture stands a while before the words, and alone after them
        if p["kind"] == "picture":
            up = (plan.get("holds") or {}).get(p["text"].partition("|")[0].strip(), [1.0, 1.5])
            p["hold"] = up[0]
        elif p["kind"] == "dark" and up:
            p["hold"], up = up[1], None
    samples, end = voice(pieces, v, plan.get("gaps") or {}, float(plan.get("lead", OPEN + .35)), out)
    data.write_text(json.dumps(pieces, ensure_ascii=False), encoding="utf-8")
    bn.write_audio(samples, RATE, wav)
    said = sum(len(p["words"]) for p in pieces if "words" in p)
    print(f"  {wav}  ({end / 60:.1f} minutes, {said / end * 60:.0f} words a minute, voice {plan['reader']['speaker'] if plan.get('reader') else plan['voice']})")
    if "--read" in argv:                                    # the voice alone; the drawing is asked for apart
        return
    if "--heard" in argv:
        d, w0, w1 = heard(wav, pieces, min(end, 240))
        x = sorted(abs(i[0]) for i in d)
        print(f"  Whisper heard {len(w1)} words of {len(w0)}, {len(d)} the same; ours differ from its times by {x[len(x) // 2]:.2f} s (nine in ten within {x[int(.9 * len(x))]:.2f})")
        far = [w for w, a in w0 if w not in {q for q, _ in w1}]
        print("  not heard as written:", ", ".join(dict.fromkeys(far)))
        return
    if "--preview" in argv:
        from PIL import Image
        film = Film(pieces, end, plan, "")
        for s in argv[argv.index("--preview") + 1].split(","):
            f = film.frame(float(s))
            path = out / f"still-{float(s):07.2f}.png"
            Image.fromarray(f[:, :, [2, 1, 0]]).save(path)
            print(f"  {path}")
        return
    film = Film(pieces, end, plan, "")
    bad = faults(film, pieces)
    if bad:
        sys.exit("\n".join(["  not drawn:"] + [f"  - {x}" for x in bad]))
    if "--clip" in argv:                                   # each moving picture of these chapters by itself, with its words
        for p in film.pictures:
            slug = re.sub(r"\W+", "-", p["name"].lower()).strip("-")
            path = video(data, plan, end, wav, out / f"clip-{slug}.mp4", "afade=t=in:d=0.3," + bn.LOUDNORM, only=(max(0, p["start"] - .3), min(end, p["end"] + .4)))
            print(f"  {path}")
        return
    if not only:
        from PIL import Image                               # the title card, as the video's picture on YouTube
        film.canvas.clear(film.skia.Color(*GROUND))
        film.card(film.canvas, 1.0)
        film.surface.flushAndSubmit()
        card = Image.fromarray(film.buf[:, :, [2, 1, 0]])
        card.save(out / "frame.png")
        card.resize((1280, 720), Image.LANCZOS).save(out / "thumbnail.jpg", quality=94)
        cues, n = [], 0
        for s in screens(pieces, end):
            cues.append((s["words"][0][1], s["words"][-1][2], " ".join(w[0] for w in s["words"])))
        bn.write_srt(cues, out / "narration.srt")
        starts = [(0.0 if i == 0 else p["start"], p["text"]) for i, p in enumerate(q for q in pieces if q["kind"] == "chapter")]
        (out / "chapters.txt").write_text("".join(f"{bn.stamp(t, srt=False)} {c}\n" for t, c in starts), encoding="utf-8")
    print(f"  {video(data, plan, end, wav, out / ('sample.mp4' if only else 'video.mp4'), bn.LOUDNORM)}")
    if not only:
        thumbnail(plan, out)
