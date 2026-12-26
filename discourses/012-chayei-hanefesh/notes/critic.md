# The critic's reading (by one who did not write the chapter)

Ronnie, 2026-12-26: one agent, take your time, no tokens wasted. So: **each chapter is read once, whole, slowly, on its sheet**, and corrected in one step. Everything needed is here and in
`notes/terms.md`; do not read the brief, the guardrails, understanding.md or the found files unless a doubt sends you to one line of them (grep).

The work: Rabbi Abraham Abulafia's חיי הנפש, the whole text explained for a student who never opened the Guide or a book of Kabbalah, for **teaching faith**, in Hebrew and in English. The writers
checked their own chapters by script (every letter there, quotations and sums exact) and looked at the pages. What a script cannot see is yours: **what is wrong?**

## The steps, for each chapter
1. `python3 discourses/012-chayei-hanefesh/notes/n12.py sheet N` writes the sheet and prints its path (long chapters in parts); Read it whole, once. T = a piece of Abulafia's text, `=` its English;
   PARA, RAMBAM, BOX, TABLE, FIG, LIST = the explanation, Hebrew, then `=` English.
2. While reading, ask of each piece, in this order:
   - **English of the text**: every clause there, none added, none softened; who does what to whom right; negations; "כי", "ואם", "אלא" read rightly; a quotation begun and ended in its place; the term of terms.md. The Hebrew is hard: where the English
     is smooth and the Hebrew is not, look twice.
   - **The explanation**: is it what the words mean here? Does the text, the Rambam or a verse say it? A sentence that only the writer says: out. The same thing said twice, padding, a line for effect: out. A hard sentence of the text left with nothing under it, or a
     word a student does not know, never explained in the chapter: one or two exact sentences in. Say plainly what he says, also where it is not comfortable.
   - **The two editions**: does the English explanation say what the Hebrew one says?
   - A doubt about a place in the Rambam, a verse, a number: `n12.py guide 1.70.4`, `python3 scripts/tanakh.py "..."`, `n12.py num "..."`. Nothing from memory.
3. Correct all of it in **one** python script of exact replacements over `he/NN-….md` and `en/NN-….md` (assert that each old text is found once). The two files stay block for block the same: a paragraph added or taken out goes in both. Text pieces in Hebrew are directives and are not
   changed (a cut may be moved, in both files). Fix only what is wrong or clearly better; good work is left alone.
4. `n12.py check N` once; if it fails, correct and check again. Then `n12.py done N.1 N.2 …`. No printing and no looking at pages: that is done once for the whole book at the end. If a correction changes a figure, say so in the findings.
5. `notes/found/NN-critic.md`: `| place | what was wrong | what was done |`, a line each, errors of meaning first; then what is still open. Short.

## Economy
Few turns: sheet and Read; then one call with the script, the check, `done` and the findings file. Two short chapters can go together. No re-reading of files, no whole-book builds, no git, no other agent's files.

## Also, where it falls to you
- 6: the references to the Talmud written in words are now in the library: `{{rosh 18.1.5}}` and so on (`grep` the segment in sources/chazal/bavli.he.json through scripts/sourcelib); 6.9-6.10: the paragraph number falls inside a sentence, cut so that it reads well.
- 36: "repentance" → "return", "by accident" → "by chance" (terms.md). 17-20 (English): words of the chapter itself quoted in the explanation get their address back, `“…” {{nefesh 18.2}}`; inside its own chapter it prints only (§2). 10.8: one inference is the writer's
  own (that the proof answers whether the soul is an element): keep it only if his words carry it. 29.2 "והתלמוד כבר אמר אפילו לזקנים": כבר or כבד? 3: "a living being that is circumcised" for חי שמל.

Your report at the end: for each chapter, how many errors of meaning, omissions, inventions and bare stretches were found and corrected; the worst ones; what is open. Plainly.
