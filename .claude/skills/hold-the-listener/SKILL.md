---
name: hold-the-listener
description: Make a narration get to the point and hold the listener - the pass every text written for the ear goes through before it is recorded (a video, an episode, a read-along), so that it is not a complete academic explanation read aloud but one the listener stays with. The opening, one thing to a chapter, what goes, the author's words carrying it, pictures only where they show what words cannot, measured by scripts/check-listen.py, heard by one who did not write it, and enforced by the hook at the recording. Set by Ronnie on 2026-12-31 for the video of חיי הנפש. Use when writing or revising a narration or a video script, or when he says "capture attention", "get to the point", "hook", "hold the audience", "boring", "too academic", "the illustrations are lame". Argument - the narration file.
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

## Pictures: meaningful, or none
The words alone on a quiet dark screen are the ground, and they are enough. **A picture comes only if it shows what the words cannot**; with no such picture the passage has none. There is no quota.
- **The mute test**: with the sound off, does it say the thing itself? If it needs its caption, it goes.
- **The thing happening, not a chart of it.** Boxes, arrows, tables, trees with labels, wheels of small print are for a page (the figures of the printed books are not used here as they are). A few seconds of one plain movement: letters that
  part, a reflection that breaks, a light that goes out.
- **The Hebrew letters are the best of them**: where the meaning is in the letters themselves, an English listener cannot hear it and can see it.
- Never decoration, stock, a mood, a man's face, or anything that shows the Name or a likeness of what is above.
- It appears on the word it belongs to and leaves when that is done. In the file: `[picture: name | what it shows that the words cannot]` … `[dark]`. No reason, no picture; a weak reason, no picture.
- Each is shown to Ronnie, moving or as three stills, before the video is made.

## What the script holds (`scripts/check-listen.py`)
Opening on the text's own words, 45 at most; our sentences up to 26 words, any sentence up to 40; our pieces up to 45 words, never two together, and at most 30% of what is said; a chapter's first piece up to 45 words, a chapter up to 5½ minutes; no
address, bracket or Hebrew letter in what is spoken (letters are for the screen); none of the forms in `prompts/listen-academic.yaml` (where it is written, pointing about in the book, the lecture, the pitch); nothing said again; every picture with
its reason, no diagrams; the length asked for. חיי הנפש as printed fails it in 93 places. **It cannot hear whether a thing grips: 0 errors is the floor, step 5 is the test.** Trials: `python scripts/plant-errors.py listens`.
A new way of losing him that Ronnie names goes into the yaml the same day.
