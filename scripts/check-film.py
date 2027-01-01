#!/usr/bin/env python3
"""The one check of a finished film (docs/video-workflow.md, step 8): its length, its loudness, and a sheet with one frame of every picture, to look at once.

    python scripts/check-film.py <plan name>        # -> output/narration/<name>/check-1.png ... (60 pictures a sheet)
"""
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

out = Path(__file__).resolve().parent.parent / "output" / "narration" / sys.argv[1]
v = str(out / "video.mp4")
pieces = json.loads((out / "narration.json").read_text(encoding="utf-8"))
starts = [(p["start"], next((q["start"] + q.get("hold", 0) for q in pieces[i + 1:] if q["kind"] in ("dark", "picture", "chapter")), p["start"] + 20)) for i, p in enumerate(pieces) if p["kind"] == "picture"]


def frame(t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", v, "-frames:v", "1", "-s", "384x216", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return Image.frombytes("RGB", (384, 216), raw)


sound = subprocess.Popen(["ffmpeg", "-hide_banner", "-i", v, "-vn", "-af", "ebur128", "-f", "null", "-"], stderr=subprocess.PIPE, text=True)
with ThreadPoolExecutor(3) as ex:
    ims = list(ex.map(frame, [a + (b - a) * .72 for a, b in starts]))
for k in range(0, len(ims), 60):
    part = ims[k:k + 60]
    s = Image.new("RGB", (6 * 320, -(-len(part) // 6) * 180))
    for i, im in enumerate(part):
        s.paste(im.resize((318, 178)), (i % 6 * 320, i // 6 * 180))
    s.save(out / f"check-{k // 60 + 1}.png")
n = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", v], capture_output=True, text=True).stdout)
i = re.findall(r"I:\s+(-?[\d.]+) LUFS", sound.communicate()[1])[-1]
print(f"{int(n // 60)}:{n % 60:04.1f}, loudness {i}, {len(ims)} pictures, {-(-len(ims) // 60)} sheet(s) in {out}")
