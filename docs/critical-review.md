# The critical review: developer reference

How an explanation of a hard text is written, checked and released in this repo, and how to extend it. The rules and the mistakes behind them:
[guardrails.md](guardrails.md). The reader's instructions: [critic-reading.md](../prompts/critic-reading.md). First built for the pamphlets on the Guide
(`discourses/011-sodot-hamoreh/kuntresim/`), December 2026.

## The problem it answers

A language model writes a smooth explanation of a sentence it has misread, and says it is done. Scripts can hold the *words* to the source; they cannot see a wrong
*idea*. So the process has three layers, and each catches what the one before cannot:

| Layer | Catches | Measured on סוד ב of the Guide (276 explanations; סוד א in brackets) |
|---|---|---|
| Scripts, on every change | words that are not in the source, dead addresses, wrong sums, an explanation that repeats, more explanation than text can bear | every planted error of these kinds |
| The writer, reading back as an accuser | his own thoughts, claims too wide, his slips | about 20 lines, before any outside reader |
| A reader who did not write it | meanings turned round, words of one author put on another, hard words left silent | 58 findings, 18 of them errors of meaning, all with green scripts (62 and 25) |
| The writer again, as a plain reader, last | explanation nobody needs: what every layer above adds and none takes away | 600 explanations to about 150 in three pamphlets, at Ronnie's word (2026-12-30) |

## The pipeline

```
 read the text whole, its commentators, what the repo understands of it
        │
        ▼
 milim-NN.md ............ every hard word → its meaning → the words that prove it     check-explained.py --proofs
        │
        ▼
 NN-<name>.md ........... three or four sections at a time                            guard.py → check-section.py, on each change
        │   └─ read back: "where does he say this?"                                   check-explained.py --doubts
        ▼
 critic-NN.md ........... a reader who did not write it; every row answered           check-explained.py --sheet
        │
        ▼
 the sheet read whole again (corrections bring errors)
        │
        ▼
 build → coverage → proof → every page looked at → read-through.md                    build-course-he.py, check-coverage.py, proof-pdf.py
        │
        ▼
 sent to Ronnie ......... refused by guard.py while anything above is missing
        │
        ▼
 lexicon, understanding.md, false-friends.yaml, guardrails.md: what was learned goes back in
```

## The files of one chapter

| File | What it holds | Written by |
|---|---|---|
| `NN-<name>.md` | the texts by directive (`@nefesh 4.2 עד: …`, `> … {{moreh 1.7.2}}`) and the explanation in `::: {.biur}`, each wording a paragraph that opens with it in bold | the writer |
| `notes/milim-NN.md` | rows of `wording, explained as, rests on`, the last holding `“exact words” {{work address}}`; then "Read one way, and could be read another" and "Not found" | the writer, first |
| `notes/critic-NN.md` | rows of `piece, what is wrong, the words that show it, what to put, done` | the critic; the last column by the writer |
| `notes/sections.md` | the tracker: one row a section, `☐` to write, `◐` written, `☑` checked | the writer, as he goes |
| `notes/read-through.md` | what was found on which printed page | the writer, after the last change |
| `book.yaml` | the works, the front picture (`covers:`), the outside (`backs:`), the stylesheet | |
| `pdf/` | the print, kept in git | the build |

## The commands, in order

```bash
python scripts/review-desk.py show moreh:1.7 nefesh:4 crescas:2.30-20,27
```
```bash
python scripts/review-desk.py find abulafia "הויות"
```
```bash
python scripts/check-explained.py --proofs <work>/notes/milim-02.md
```
```bash
python scripts/check-section.py <work>/02-<name>.md
```
```bash
python scripts/check-explained.py --doubts <work>/02-<name>.md
```
```bash
python scripts/check-explained.py --sheet <work>/02-<name>.md > sheet.txt
```
```bash
python scripts/build-course-he.py --book <work> --chapter 2
```
```bash
python scripts/check-coverage.py <work> --chapter 02
```
```bash
python scripts/proof-pdf.py output/course/<name>-02.pdf
```

Corrections in number go through `review-desk.py gloss` or `swap` (JSON on stdin): a text that is not found exactly stops the whole batch, so none is lost in silence.
After a change of layout, `review-desk.py compare before.pdf after.pdf` says which pages to look at again.

## What each check does, and does not

| Check | Refuses | Cannot see |
|---|---|---|
| `check-section.py` | quotations not at their address, pointers to no place, sums, "as is known" with no source; calls `check-explained.py` | whether the quotation proves the sentence beside it |
| `check-explained.py` | bold words not in the text; an explanation half of whose words are the text's; a passage with nothing explained | repetition in other words; a wrong meaning |
| `--proofs` | words not at the address given | whether they mean what the row says |
| `--doubts` (a list, never a refusal) | nothing: it names places to open | it named 12 of the 18 errors of meaning, in 81 places; 6 it did not |
| `check-coverage.py` | a letter of the source missing or out of order, a block over 60 words | whether what was passed over should have been |
| `proof-pdf.py` | foreign fonts, text off the page, stranded headings, a page that describes itself | a page that is correct and hard to read |
| `lexicon.py --check` | an entry whose proof is not at its address | whether the meaning goes beyond the proof |

`--doubts` looks for five things: an address with none of its words beside it; a conclusion or an "all" of ours (לכן, אפוא, כל, רק); a wording explained twice; a wording the notes call
unsure; a word that is read otherwise today (`glossary/false-friends.yaml`, its proofs checked by `--friends`).

## The hook (`.claude/hooks/guard.py`)

| Event | What it does |
|---|---|
| `SessionStart` | says to read the guardrails; where each work stands; what waits for Ronnie |
| `UserPromptSubmit` | the rules again, in a few lines |
| `PostToolUse` | a changed chapter is checked at once, whatever tool changed it; a long silence, or much writing with no mark in the tracker, is called out |
| `PreToolUse` on the shell | `main`, publishing and prices are asked; a commit is refused while the lexicon has errors |
| `PreToolUse` on sending a PDF | refused without: a proof at 0 errors made after it; no block over 60 words; the reading of its pages; its words' proofs found; its critic's findings all answered. The copy kept in `pdf/` is held to the same |
| `Stop` | the turn does not end with the tracker behind |

## To use it for another work

1. A folder with `book.yaml` (copy `kuntresim/book.yaml`: `works`, `main`, `also`, `prints`, `parts`) and `notes/sections.md` with one row a section: the tracker is what makes the hook watch it.
2. The texts in `sources/`, and the keys in `WORKS` of `scripts/build-course-he.py`. A chapter whose explanation stands in `::: {.biur}` is held to its words by itself.
3. `notes/way.md`: what Ronnie asked, in his words, and the order of the passes. One chapter first, sent to him, before the rest.

## To add a check

1. It comes from a case: a finding of a critic, a mistake he stopped. Write the case into `guardrails.md`.
2. Can a script see it for certain? Then it refuses (`check-section.py`, `check-explained.py`). Only suspect it? Then it lists (`--doubts`). Neither? A line in the table of
   `prompts/critic-reading.md`.
3. Plant the error in `scripts/plant-errors.py` and see it caught; then run the check on finished chapters and see it quiet. **A check never seen to fail is not believed**: one had been
   dead for most of every chapter while it printed "every quotation holds". Its parts run side by side:

```bash
python scripts/plant-errors.py trials 1/3
```
```bash
python scripts/plant-errors.py gates sends
```

4. Measure it where it can be measured: git keeps the draft a critic read (`cfd0b8f` for סוד ב) beside his findings.

## What it costs

The critic of סוד ב, one agent on 98 passages, took ten and a half minutes; of סוד א, on 58 passages, eleven.

## Known limits

- The critic is of the same kind as the writer, and can miss what the writer misses. What neither could settle is told to Ronnie by name.
- A word is only as "not found" as the works that were searched. The library holds no manuscripts of these texts: a doubt about the print stays a doubt.
- `--doubts` reads Hebrew by its letters: it does not know a conclusion that uses none of its words.
- The count of 12 out of 18 is one chapter's, counted by hand.
