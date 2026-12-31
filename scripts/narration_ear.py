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
RATE, HOP = 24000, 600          # one unit of the model's durations is 600 samples
# Silence, in seconds: after a sentence, after a piece, before a chapter's first words, after a piece that ends a chapter
GAP = {"sentence": 0.5, "piece": 1.35, "chapter": 3.2, "end": 1.6}


def _module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# ---------------------------------------------------------------- the script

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
        for name, url in (TIMED,):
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
        wav, dur = wav[0], dur[0]
        edge = np.concatenate([[0], np.cumsum(dur)]) * HOP / RATE
        # the silence the model leaves before and after: cut to a breath
        loud = np.flatnonzero(np.abs(wav) > 0.01)
        a, z = max(0, loud[0] - int(.03 * RATE)), min(len(wav), loud[-1] + int(.12 * RATE))
        wav = wav[a:z]
        shift = a / RATE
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


def voice(pieces: list[dict], v: Voice, gap: dict, lead: float, out: Path):
    """The whole reading: samples, and in every piece `start`, `end` and `words` [(word, start, end)]. A sentence already read with this voice is taken from the cache."""
    import numpy as np
    gap = {**GAP, **(gap or {})}
    store = out / "sentences"
    store.mkdir(parents=True, exist_ok=True)
    audio, t = [np.zeros(int(lead * RATE), np.float32)], lead
    spoken = [p for p in pieces if p["kind"] in ("A", "R", "ours")]
    for i, p in enumerate(pieces):
        if p["kind"] == "chapter":
            p["start"] = t
            quiet = gap["chapter"]
            audio.append(np.zeros(int(quiet * RATE), np.float32))
            t += quiet
            continue
        if p["kind"] in ("picture", "dark"):
            p["start"] = t
            hold = float(p.get("hold", 0))
            if hold:
                audio.append(np.zeros(int(hold * RATE), np.float32))
                t += hold
            continue
        p["start"], p["words"], p["breaths"] = t, [], []
        parts = sentences(p["text"])
        for j, s in enumerate(parts):
            f = store / (hashlib.sha1(f"{v.key} {v.spoken(s, v.say, v.lang)}".encode()).hexdigest()[:20] + ".npz")
            if f.exists():
                z = np.load(f)
                wav, spans = z["wav"], z["spans"]
            else:
                wav, spans = v.sentence(s)
                np.savez(f, wav=wav, spans=np.array(spans))
            for w, (a, b) in zip(s.split(), spans):
                p["words"].append((w, round(t + float(a), 3), round(t + float(b), 3)))
            p["breaths"].append(len(p["words"]))
            audio.append(np.asarray(wav, np.float32))
            t += len(wav) / RATE
            p["end"] = t
            last = j == len(parts) - 1
            nxt = next((q for q in pieces[i + 1:] if q["kind"] in ("A", "R", "ours", "chapter")), None)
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
