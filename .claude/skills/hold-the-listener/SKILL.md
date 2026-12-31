---
name: hold-the-listener
description: Make a narration get to the point and hold the listener - the pass every text written for the ear goes through before it is recorded (a video, an episode, a read-along), so that it is not a complete academic explanation read aloud but one the listener stays with. The opening, one thing to a chapter, what goes, the author's words carrying it, many pictures, the book's own diagrams among them and none of them lame, measured by scripts/check-listen.py, heard by one who did not write it, and enforced by the hook at the recording. Set by Ronnie on 2026-12-31 for the video of חיי הנפש. Use when writing or revising a narration or a video script, or when he says "capture attention", "get to the point", "hook", "hold the audience", "boring", "too academic", "the illustrations are lame". Argument - the narration file.
---

Ronnie, 2026-12-31: "make sure the narration gets to the point and captures attention ... make sure it is not optimized for AI, academic, complete etc., but for quick, to the point, attention grabbing and
holding user attention"; and of the pictures: "some of the illustrations are lame ... make them meaningful; if not, it's not worth it".

A reader can go back, skip and look things up. A listener has one hearing, and leaves without telling you. What the printed book needs (where a verse stands, both sides of a word, the thing said fully) is what loses him.
**What holds him is the author's own strong words, one at a time, with room around them.** Not tricks: a false promise or a grand adjective loses him as fast as a lecture, and `docs/guardrails.md` 3, 5 and 21 stand: nothing invented,
nothing softened, no line for effect.

## The pass
1. **Find what grips, before a line is written.** Read the stretch once and mark only the lines that stopped you: a claim that cannot be passed by, a thing seen, a turn, a word said twice with two meanings. Those are the video. All the
   rest has to earn its seconds by leading to one of them. Say in one sentence what the listener will have at the end that he does not have now; it is for you, never on the screen.
2. **The first fifteen seconds** are the strongest line of the whole, in the author's words, with nothing before it: no greeting, no name of the book, no life of the author, no "in this". Who said it comes after he already wants to know.
3. **A chapter is one thing.** It opens on that thing, in the text's words, goes to its turn, and stops there: no closing summary. It ends where the next question is already in his mind. Under four minutes; the longest never the first.
4. **Every line of ours is asked four questions**, and one "no" takes it out:
   - Would he be lost without it, **here**?
   - Is it one plain breath, that can be said to a man across a table?
   - Does it give the thing itself, not where it is written or what the word is called?
   - Is it new, not the line before in other words?
   Then the author's own words: a passage that only counts, lists or points to other chapters is passed over whole and written down for Ronnie; what is read is not summarised and not improved. A translation made for the page may be put again
   for the ear (short sentences, the verb early, one word for one thing), from the Hebrew at its address, saying what the Hebrew says.
5. **One who did not write it hears it** (an outside reader, given only the narration, read once from top to bottom, no going back; not the book, not this skill's reasons). He writes `<name>.listener.md`: `| minute | why he left | done |`:
   every place where he would have left, was lost, or heard a thing twice; then, from memory, what the video said. If what he remembers is not what step 1 set, the narration is at fault, not he. Each row is answered in the last column.
6. **Read it aloud by the voice**, two chapters, before all of it is recorded; the ear finds what the eye passed.
7. `python scripts/check-listen.py <file> --listener`, 0 errors. The hook refuses the recording otherwise.

## Pictures: many, and none of them lame
Ronnie, 2026-12-31, after the first video (six pictures, 2½ minutes of 37:40, and once more than ten minutes with none): he liked it, "but I don't see so many illustrations"; and of the book's diagrams: he had only said not to use the
ones that are stupid; "use them"; "don't stop to show me, we are making too many mistakes this way". So, from the next video on:
- **The book's own diagrams are the first place to look** (`discourses/<NNN>/en/figures/`, `figures/fNN.py`, `sources/figures.yaml`). Each figure of the chapters being read is gone through and its line written in `way.md`: used, or left out and why.
  "It is a diagram" is not a reason. A lame one is: it only repeats the words, or it decorates.
- **Made for the screen, not pasted from the page**: light on the dark ground, large, few words, each part coming in on the word that speaks of it. Letters move to their places, a wheel turns, a stair is climbed step by step.
- **Beside them, new ones**: the thing happening (a reflection that breaks, a light that goes out). The Hebrew letters are the best of them: where the meaning is in the letters, an English listener cannot hear it and can see it.
- **No long stretch without one**: every chapter is asked for its picture, and the check names each stretch of more than four minutes with none. It is a notice, not a quota to fill with lame ones.
- Still never: stock, mood, decoration, a man's face, a likeness of what is above; and no shape that reads as a cross (leaves straight across a stem did, in the garden of Prophecy: looked for in every picture).
- The four-letter Name may stand on the screen where the text itself writes it (the wheel of its joinings, nefesh 29): Ronnie, 2026-12-31, "Prophecy with the wheel". It is shown, never read out letter by letter or said.
- It comes on the word it belongs to and leaves when that is done. In the file: `[picture: name | what it shows]` … `[dark]`.
- **Letters that move are what he waits for** ("can't wait to see what you do with the letter manipulations"): where the text turns a word, the letters turn.
- **The library first** (`animation/README.md`, `INDEX.md`; Ronnie, 2026-12-31: "reusing components ... save the components in the repo properly made and indexed"): `python scripts/animation.py find <words>` before one is drawn; new ones stand on `animation/parts.py`; `still <plan>` shows twelve moments of each before the recording; `index --stills` and `--check` when the last is done.
- **Ronnie is not stopped to be shown them.** Claude looks at every picture itself, moving, and mends what is lame; he sees them in the finished video.

## What the script holds (`scripts/check-listen.py`)
Opening on the text's own words, 45 at most; our sentences up to 26 words, any sentence up to 40; our pieces up to 45 words, never two together, and at most 30% of what is said; a chapter's first piece up to 45 words, a chapter up to 5½ minutes; no
address, bracket or Hebrew letter in what is spoken (letters are for the screen); none of the forms in `prompts/listen-academic.yaml` (where it is written, pointing about in the book, the lecture, the pitch); nothing said again; every picture with
its reason, no decoration, and a notice of each stretch over four minutes with no picture; the length asked for. חיי הנפש as printed fails it in 93 places. **It cannot hear whether a thing grips: 0 errors is the floor, step 5 is the test.** Trials: `python scripts/plant-errors.py listens`.
A new way of losing him that Ronnie names goes into the yaml the same day.

The whole way of a video, from the book to YouTube, with what went wrong before: `docs/video-workflow.md`.
