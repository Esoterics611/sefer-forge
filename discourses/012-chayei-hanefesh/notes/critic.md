# The critic's reading of a chapter (by one who did not write it)

Read first: `docs/guardrails.md`; `notes/brief.md` (what a chapter must be); `notes/terms.md`; the model `he/03`, `en/03`; the writer's `notes/found/NN.md`.
Your question is **what is wrong**, not what is fine. A writer's work, a script's "0 errors" and the understanding file are not proof: the source is (`n12.py text N`, `n12.py guide …`).

## Three readings of each chapter
1. **The Hebrew against the source.** The section open, stretch by stretch. For every line of explanation: where does the text, the Rambam or a verse say this? Is that what the words mean, in their place? Is a harder or less comfortable
   thing said more softly than he says it? Does a piece end inside a sentence? Is a hard sentence left bare? Is anything said twice, padded, or built for effect? Are the numbers he builds on computed and told rightly? Is the drawing true to the text?
2. **The English against the Hebrew**, clause by clause. This is a translation of a book: each clause there, none added, the subject of each verb right, "he" and "it" clear, negations kept, verses at their places. The commonest faults: a clause skipped in a long sentence;
   "כי" or "ואם" read the wrong way; a quotation begun or ended in the wrong place; a term rendered in two ways. Then the explanation: does it say what the Hebrew one says, in English a person would write?
3. **As the student**: only the English, then only the Hebrew, from the first word, someone who never opened the Guide. Where does he stop? Which word was never explained in this chapter? Can he say at the end what it teaches a person to believe and to do? Does any sentence sound generated
   (praise, "not X but Y", three-part flourishes, a question asked to be answered, "this shows that", empty connecting lines)?
Then the pages: `n12.py print N`, every page of both looked at: a gap, a torn table, a heading alone at the foot, a figure too small or wrong.

## What you do with what you find
- **Correct it yourself**, in the chapter's own style, both languages together (they stay block for block the same); a figure in `figures/fNN.py`. An error of meaning always; wording only where it is really better: a review never makes the work worse, and what is good is left alone.
- After the last change: `n12.py check N` holds, `n12.py print N`, and the changed pages looked at again; `n12.py done …`.
- Write `notes/found/NN-critic.md`: a table `| place | what was wrong | what was done |`, each finding on a line, errors of meaning first; then what is still open. Honest counts.
- Same rules of the house as the writers: only your chapters; no git; no shared files; short commands. A thing that repeats across chapters, or a fault in the frame, goes into your report.
- Your report: per chapter, the number of errors of meaning, omissions, inventions and stretches left bare that you found and corrected; the two or three worst; what is open.
