"""A better voice for a narration written for the ear: Qwen3-TTS (Apache-2.0), on the CPU, in an environment of its own (`pip install qwen-tts`), called by scripts/narration_ear.py.
Ronnie, 2026-12-31: "a better narration model? it is a bit choppy ... pick the best voice and smooth narration".

    <python with qwen-tts> scripts/narration_voice.py jobs.json

jobs.json: {"model": folder, "aligner": folder, "speaker": ..., "instruct": ..., "jobs": [{"words": [the words as said, one for each word on the screen], "out": file.npz}]}.
A passage is read whole, in one breath, not sentence by sentence; so its melody runs through. Then a listening model (wav2vec2, letters) is laid over the sound: it gives the time of every word, and says how surely
each word is there. A passage in which a word is not surely there is read again, up to TRIES times, and the surest reading is kept; what stays unsure is printed."""
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import torch

RATE, TRIES, SURE = 24000, 4, .30


def letters(w: str) -> str:
    return re.sub(r"[^A-Z']", "", w.upper().replace("’", "'"))


class Ear:
    def __init__(self, folder: str):
        from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
        self.p, self.m = Wav2Vec2Processor.from_pretrained(folder), Wav2Vec2ForCTC.from_pretrained(folder).eval()
        self.v = self.p.tokenizer.get_vocab()

    def __call__(self, wav: np.ndarray, words: list[str]):
        """[(start, end)] of the words in seconds, and how sure each is, 0 to 1."""
        import librosa
        x = librosa.resample(wav.astype(np.float32), orig_sr=RATE, target_sr=16000)
        with torch.inference_mode():
            lp = torch.log_softmax(self.m(self.p(x, sampling_rate=16000, return_tensors="pt").input_values).logits[0], -1).numpy()
        ids, own = [], []
        for i, w in enumerate(words):
            for c in letters(w):
                ids.append(self.v[c])
                own.append(i)
            ids.append(self.v["|"])
            own.append(-1)
        n, T = len(ids), len(lp)
        # the best way through: at each moment a letter begins, holds, or there is a blank after it
        S = np.full((T + 1, n + 1), -1e9)
        B = np.zeros((T + 1, n + 1), np.int8)
        S[0, 0] = 0
        blank, idx = lp[:, 0], np.array(ids)
        for t in range(T):
            stay = S[t].copy()
            stay[0] += blank[t]
            stay[1:] += np.maximum(blank[t], lp[t, idx])
            go = np.full(n + 1, -1e9)
            go[1:] = S[t, :-1] + lp[t, idx]
            B[t + 1] = go > stay
            S[t + 1] = np.maximum(go, stay)
        t, j, first = T, n, [0] * n
        last = [0] * n
        end = T
        while t > 0 and j > 0:
            if B[t, j]:
                first[j - 1], last[j - 1] = t - 1, end
                end = t - 1
                j -= 1
            t -= 1
        sec = len(x) / 16000 / T
        spans, sure = [], []
        for i in range(len(words)):
            at = [k for k, o in enumerate(own) if o == i]
            if not at:
                spans.append(None)
                sure.append(1.0)
                continue
            a = first[at[0]] * sec
            z = first[at[-1]]                                          # the last letter: until its sound is over
            while z + 1 < last[at[-1]] and lp[z + 1, ids[at[-1]]] > np.log(.2):
                z += 1
            spans.append((a, min((z + 2) * sec + .03, last[at[-1]] * sec + .02)))
            peak = [np.exp(lp[first[k]:max(first[k] + 1, min(last[k], first[k] + 8)), ids[k]].max()) for k in at]
            sure.append(float(np.exp(np.mean(np.log(np.maximum(peak, 1e-4))))))
        for i, s in enumerate(spans):
            if s is None:
                b = spans[i - 1][1] if i else 0.0
                spans[i] = (b, b + .05)
        return spans, sure


def main(path: str) -> None:
    job = json.loads(Path(path).read_text(encoding="utf-8"))
    from qwen_tts import Qwen3TTSModel
    torch.set_num_threads(int(job.get("threads", 4)))
    ear, tts = Ear(job["aligner"]), Qwen3TTSModel.from_pretrained(job["model"], device_map="cpu", dtype=torch.bfloat16)
    todo, t0, done = [j for j in job["jobs"] if not Path(j["out"]).exists()], time.time(), 0.0
    for n, j in enumerate(todo, 1):
        text, best = " ".join(j["words"]), None
        size = sum(len(letters(w)) for w in j["words"])
        for k in range(TRIES):
            torch.manual_seed(int(job.get("seed", 7)) + 1000 * k)
            w, r = tts.generate_custom_voice(text=text, language="English", speaker=job["speaker"], instruct=job.get("instruct") or None)
            wav = np.asarray(w[0], np.float32)
            assert r == RATE
            loud = np.flatnonzero(np.abs(wav) > .012)
            wav = wav[max(0, loud[0] - int(.04 * RATE)):loud[-1] + int(.16 * RATE)]
            spans, sure = ear(wav, j["words"])
            pace = size / (len(wav) / RATE)                            # letters a second: a reading that wandered off is far from it
            low = min(sure)
            still = max([b[0] - a[1] for a, b in zip(spans, spans[1:])] + [0])
            score = low - (.5 if not 4.5 < pace < 21 else 0) - (.3 if still > 1.6 else 0)
            if best is None or score > best[0]:
                best = (score, wav, spans, sure, pace, still)
            if score >= SURE:
                break
        score, wav, spans, sure, pace, still = best
        np.savez(j["out"], wav=wav, spans=np.array(spans, np.float64), sure=np.array(sure))
        done += len(wav) / RATE
        weak = [f"{a} {b:.2f}" for a, b in zip(j["words"], sure) if b < SURE]
        print(f"  {n}/{len(todo)}  {len(wav) / RATE:5.1f} s  read {k + 1}×  {pace:.0f} letters a second" + (f"  UNSURE: {', '.join(weak)}" if weak else "") + f"   ({(time.time() - t0) / done:.1f} s of work for each second)", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
