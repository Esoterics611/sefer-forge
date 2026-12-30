# The critic's reading: by one who did not write the pamphlet

Ronnie, 2026-12-30: "how you should critically review everything you write - this is part of the repo and I want this for all the future sessions".
In חיי הנפש (discourse 012) such a reader found 81 errors of meaning in chapters whose every script check was green. So each pamphlet, after its writer's own
passes and before its print, is read once, whole and slowly, by a reader who did not write it.

## What he gets
- The sheet: `python scripts/check-explained.py --sheet <chapter.md>`: each piece of the Rambam or of Abulafia, and under it every wording and what was said of it.
- The words and their proofs: `notes/milim-NN.md`, with what was read one way and could be read another, and what was not found.
- For a doubt, the source itself: `python scripts/source-lookup.py`, or `python -c` with `scripts/sourcelib.py` (`sourcelib.text(work, address)`). Nothing from memory.

## What he asks of each line, in this order
1. **Is it what these words mean, here?** The Hebrew is hard and the explanation smooth: where the two part, look twice. Who does what to whom; negations; "ואם" that is
   "although"; a word of the translators read in its sense of today.
2. **Where does it say this?** The text, an author at an address, a verse, or plain Hebrew. A thought that only the writer has: out, however fitting.
3. **Does it say more, or softer, than he says?** He is not improved and not made comfortable.
4. **Does it repeat** the sentence above it in other words?
5. **What would a student who never opened the Guide still not understand?** A hard word passed over in silence is a finding too.
6. **Is it plain?** Short, today's Hebrew, no line for effect.

## What he gives
`notes/critic-NN.md`: a table, errors of meaning first: `| piece | what is wrong | the words that show it | what to put |`. Then what he could not settle. What is good is not
listed. He changes nothing in the pamphlet. The writer takes each line, corrects or answers it in the last column (`done` / why not), and runs the checks again.
