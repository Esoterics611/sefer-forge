# The moving pictures: the library

The animations of the videos of Kabbalah Redemption: letters that change places, open, add up and gather out of dust; flames, wings, seas, ladders of light. Every one is code, drawn frame by frame (skia, numpy) to the recorded voice.

- **[INDEX.md](INDEX.md)**: every picture ever made, with a still, what it shows, and its code. Start here: `python scripts/animation.py find <words>` (`find turn letters`, `find flame`, `find sum`).
- **`engine.py`**: `Base` (paint, glow, letters, English labels, lights), `Kit` (a word's letters turned into another's, a word weighed letter by letter, rings, lines), `Engine` (small words, vowel points); `noise`, `flames`, `rolled` (cloud without a seam), `soft` (a pool of light), `ease`, `num`, `same`, `pair`.
- **`data.py`**: the values of the letters, the Names (4, 12, 42, 72) with the verses they come from, `table()`, `exchanged()`. Each asserted against its own count.
- **`parts.py`**: `Scene` (stars, flame, beam, `morph`: one word becoming another with a letter more or less, gather), `glyphs` (points that draw a word), and two whole pictures that need only their data: `Sums` (phrases of one number) and `Steps` (lights on steps, down or up).

- **`Words`, `Table`** in `parts.py`, and **`again`**: Hebrew words that stand as their English is said (their common letters lit, the same letters flying from one to the other), a table line by line, and a picture of another video told over other words. `scripts/pamphlet-narration.py` makes the first two by itself from a pamphlet; those are not in the index.

## A new picture
1. `find` one that does the thing already. The same class with other words is the first choice; a picture is repeated only where the text itself repeats.
2. In the video's `pictures/` folder, a class over `Scene` (or `Sums`, `Steps`):

```python
class Smooth(Scene):
    def setup(self):
        self.b = self.t("a portion") - .3            # the moment these words are said; an error if they are not said while the picture stands
    def draw(self, cv, t):                           # t: seconds since the picture came
        a = self.whole(t)                            # comes up at the start and goes at the end
        self.morph(cv, "חלק", "חלקו", ease((t - self.b) / 1.2), 480, 300, a)
```

3. A file `<the picture's name>.py` of three lines that says which class it is (as in `discourses/012-chayei-hanefesh/video-part-3/pictures/`).
4. `python scripts/animation.py still <plan> "<name>"`: twelve moments of it, before anything is recorded. Look at every one.
5. After the last: `python scripts/animation.py index --stills`, and `--check`.

## What each must keep
- Hebrew runs right to left, always, also while it moves. Letters of the same word are the same letters (`same` asserts it), sums are computed (`num`), never typed.
- No picture may form a cross: no upright line through a level one, no four arms from one point.
- It stands on the words said over it; nothing is written on it that the voice does not say, but the few words that name what is seen.
- The field is 1920 by 880; the subtitles stand under it. Labels at 46 and more.
- Clouds and fire that move use `rolled` or `flames`: a plain `%` over a field of noise shows a seam.
- About .1 to .3 seconds a frame. Fields of noise are made in `setup`, never in `draw`.

The first four videos carry their own older helpers (`lib.py`, `kit.py`, `base.py` in their folders), from which this was gathered; they are left as they were drawn. New ones stand on `animation/`.
