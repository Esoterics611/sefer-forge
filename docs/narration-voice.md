# The voice of a narration written for the ear

Ronnie, 2026-12-31, on the first video (Kokoro): "can we use a better narration model? it is a bit choppy ... pick the best voice and smooth narration ... I'm afraid some won't listen because of the narration quality".

**Then** (the same evening, after Prophecy in the voice below): "I don't like the narrator doing different voices ... I actually like the original narration the best, just feed it full paragraphs and fix our issues with it". So: **the voice is the original one, Kokoro `am_michael`, with `whole: true` in the plan**: a passage goes in whole (up to 440 sounds; a longer one in even parts at a full stop), and the melody runs on. It is steady from first to last, and much faster. Its respellings (`say:`) are needed: live / lives after a man, prophesy, the names.
What follows is the other voice, kept for a time when it holds one tone from passage to passage.

**What was choppy**: Kokoro was given one sentence at a time (cut also at `:` and `;`), and the pieces were set together with half a second of silence, so the melody began anew at every one.
**Now**: Qwen3-TTS 1.7B CustomVoice (Apache-2.0), speaker Ryan, each passage read whole. In the plan: `reader: {speaker, instruct, seed, say}`; without it the plan is read by Kokoro (`voice:`), as before.
`scripts/narration_voice.py` reads, lays a listening model (wav2vec2) over the sound for the time of every word, and reads a passage again when a word is not surely there. What it has read is kept, passage by passage.

## Setting it up on a new machine (huggingface.co and its hosts allowed)
```
python3 -m venv ~/qwen && ~/qwen/bin/pip install qwen-tts
```
The models, one file at a time (the site refuses many at once, 429): `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` (4.3 GB) and `facebook/wav2vec2-base-960h` (0.4 GB), each into a folder, with curl from `https://huggingface.co/<name>/resolve/main/<file>`.
```
QWEN_PYTHON=~/qwen/bin/python QWEN_MODEL=<folder> QWEN_EAR=<folder> python3 -u scripts/build-narration.py booklets/narration/<name>.yaml
```
On four cores without a graphics card: two readers side by side, about 5 seconds of work for each second of speech (20 minutes of video: an hour and a half), then the drawing.

## Names
It says Rambam, Maimonides, Abulafia, Belshazzar, mene, tekel by themselves, and knows "we shall live" and "to prophesy" from the sentence, so Kokoro's respellings (`say:`) are not used. A word it says wrong goes into
`reader: say:`, one word at a time (peres: Pehres). Checked by letting Whisper write down the reading.

## Not known
No one but Ronnie judges how it sounds. Tried and measured: Ryan and Aiden (Aiden goes up and down more). Not tried: ElevenLabs and Google (they need a key), Chatterbox (its makers are said to have stopped).

A whole reading alone: `--read`. The way of a whole video: `docs/video-workflow.md`.
