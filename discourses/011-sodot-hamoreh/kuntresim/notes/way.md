# How a secret is written here

Ronnie, 2026-12-30: "remember you can't make things up or say things from memory, you need to explain the wording in the original, that's the hard part, all
hard text explained" (then "you newd tosick tonoiteral maning whil still youb know": read by Claude as **stick to the literal meaning**, and told to him so);
"keep your explanation visually distinct from the others. Also remove all the prefaces of how to read Abulafia ... your words are only to
elaborate or explain, make sure you are not repeating the previous sentence but explaining it ... this needs a few passes, that's why we do
it 1 section at a time"; "print them as individual pamphlets, one per section, leaving the original alone for now".

**Three voices, told apart at a glance**: the Rambam in a frame; Abulafia bold beside a heavy line; the explanation lighter, set in, beside a
dotted line. No preface: the first line of the pamphlet is the Rambam's.

1. **Words and proofs** (`milim-NN.md`), before a line is written: every hard word and phrase of both texts, its meaning, and where that
   meaning stands: the author himself elsewhere, the Guide, מלות ההגיון and שמונה פרקים (the Rambam defines his own terms), אפודי, שם טוב and
   קרשקש, the Gemara and Rashi, the lexicon. `python scripts/check-explained.py --proofs <file>` looks each one up. What is not found
   is listed there and has nothing on the page.
2. **Writing**, piece by piece: under each piece, the wording in bold and what it says. An example only from a source, or of the plainest
   kind (a man before you, a mirror).
3. **Proof pass**: at each line, where does it say this? What has no answer goes.
4. **Student pass**: what in this piece have I still not understood? A step the author leaves unsaid is said.
5. **Critic pass**: does it repeat? does it say more than the words? could the words be read another way (written down in `milim-NN.md`)?
6. **A reader who did not write it** (`prompts/critic-reading.md`): his findings in `critic-NN.md`, each answered.
7. **Print, proof, every page read** (`read-through.md`), then to him.

**Each secret stays its own pamphlet, its own PDF; they are not joined into a book** (Ronnie, 2026-12-30: "keep these as individual kuntresim, not a single book").
**Lean**: a correction of meaning does not need a quotation beside it if a plain sentence says it; the proof stands in `milim-NN.md`. After its critic סוד א had grown from 1,668 words of explanation
to 2,009, and from 44 addresses to 78 (Ronnie, the same day: "are you overdoing it now?").

**From secret ב on** (Ronnie, 2026-12-30): "do it for the entire discourse, carefully, break it up into parts if you want ... the exact same treatment"; one at a time, each sent to
him when it is done, the next begun without waiting. **The wordings run on in one paragraph, a bullet before each** ("instead of the meanings of the words being
bullets [dropping down] ... in bullets but rolling along in a paragraph to take up less space"): in the file each is still its own paragraph
beginning with the bold word; the build joins them. A sentence that opens on no wording keeps its own line.
A long secret is written three or four sections at a time, each lot read back and checked before the next. What the volume passed over
(`volume-N/notes/passed-over.md`) is passed over here too. The same section of חיי הנפש is explained whole in discourse 012 (`he/`, file number = section): it is
read first, with what its critic found and left open (`notes/found/NN-critic.md`), and what is taken from it is looked up again.

`scripts/check-explained.py` (run by the guard hook on each change, inside `check-section.py`) refuses: a wording in bold that is not in
the text above it; an explanation half of whose words already stand there; a piece of either text with nothing in it explained.
