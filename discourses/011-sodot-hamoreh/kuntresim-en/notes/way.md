# How a pamphlet is put into English

Ronnie, 2026-12-31: "let's do a careful English translation for the 4 pamphlets we have, be so careful reading it as a new student". The reader: a person with a good head
who has never opened the Guide or a book of Kabbalah, and knows no Hebrew beyond the letters.

**Block for block the Hebrew** (`../../kuntresim`): the same headings, passages of the Rambam and Abulafia, explanations, boxes, tables and figures, in the same order; `scripts/build-course-en.py` compares and refuses.
1. **The two texts are translated whole**: every clause, nothing added, nothing smoothed away, in clear living English. His long sentences are broken; who "he" and "it" are is made plain where the Hebrew is plain.
   Words of ours that decide something stand in [brackets]. The Hebrew word stands beside the English where the teaching is on the word or its letters: צלם (image).
2. **חיי הנפש** uses our English edition (012, `en/`), copied and read again against the Hebrew; a fault found there is written in `notes/for-012.md`.
3. **The explanation is written again in English, not translated**: a wording in bold stands in the English above it. Where the English itself already says what the Hebrew box opens
   (an old word, a hard form), nothing is printed: `@none <why>`. Where a word is plain to a Hebrew reader and not to an English one (what "in number" is, "in act", a verse he will not recognize), a short
   note of the English alone: `::: {.biur .en}`, from the proofs of the Hebrew (`../kuntresim/notes/milim-NN.md`) or our English edition. The rule of the Hebrew holds: only what a reader needs.
4. **Terms**: `../../012-chayei-hanefesh/notes/terms.md`, one word for one word; what these pamphlets add: `notes/terms.md`.
5. **Checks**: `build-course-en.py --chapter N --check` (every piece has its English, of a length that fits; wordings, quotations, verses, sums). They do not see a wrong translation:
6. **Read as a new student**, from the first page, the Hebrew closed: where would he stop? Then **a reader who did not translate it**, the Hebrew open (`critic-NN.md`, below), each finding answered.
7. Printed, proofed (`moreh-pamphlet-en`), every page looked at; a multiple of four pages.

## What the critic is asked
> You did not translate this pamphlet. First read it whole as a new student who knows no Hebrew and has never opened the Guide: mark every place he would stop, misread, or lose who is speaking or what "it" is.
> Then read it again clause by clause against the Hebrew: a wrong meaning, a clause missing, something added, a thing softened, a term that changes, an "it" that points elsewhere, a verse not as it is used here.
> Findings in `notes/critic-NN.md`, errors of meaning first: `| block | what is wrong | the Hebrew that shows it | what to put | done |`, "done" empty. Nothing on what is good. A finding of taste is not a finding.
