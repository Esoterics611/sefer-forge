# Guardrails: what went wrong, and the rules that protect Ronnie from it

Ronnie, 2026-12-23: "i want a list of all your mistakes, all the rails and cautions i gave you for future sessions ... i want
these rules to protect me from you in the future." Read at the start of every session on every work (the hook
`.claude/hooks/guard.py` says so). **A new mistake he stops, or that Claude finds, is added here the same day, with its rule.**

## The rules

**Truth**
1. Nothing from memory. Every meaning, claim, place of a verse, word of another language or number stands at an address in
   `sources/`, in the lexicon, in an understanding file, or was computed now. "I think I know this" is the sign to look it up.
2. Read the text itself before writing on it, open in front of you, not a note or a summary of it. After the context is
   compacted, read it again.
3. Explain what is there; add no idea of your own, however fitting. After writing, each sentence is asked: where does the text
   say this? A sentence with no answer is cut.
4. What was not found is said to be not found. It is not smoothed over in the work, and he is told.
5. Do not soften or improve what the author says.

**His decisions**
6. Scope, which text prints, what is cut or left out of what he asked, a change to something he set, publishing, `main`, prices:
   asked, with a recommendation, when it comes up and not in the last message.
7. The work he said to leave as it is stays as it is.

**Speaking to him**
8. Before a long work: the plan, in detail, that shows it was understood. The task list: every section, by its name.
9. During it: a line or two at each section, what is done, what is next, what is wrong. Never a long silence.
10. A finding that changes the plan, and a mistake, are told when found.
11. "Done", "checked", "I read it", "I looked at every page" are said only of what was done, in the way the words mean. A script's
    0 errors is not a reading. Thumbnails are not looking at a page. Part done is said as part done.
12. Numbers told to him are counted, not recalled.

**The way of working**
13. Small sections, one at a time, full attention on each: read, look up, compute, write, read back, check, mark, tell him. Never
    a chapter in one go and fifteen sections marked together.
14. While writing, only the writing. Small fixes and the look go on a list and are done together at the end; an error of
    meaning is corrected at once.
15. Write to disk often, and what was understood too (lexicon, understanding file, tracker), so that nothing is lost.
16. Read the repo's standards for the kind of work **before** starting it, and hold the work against them before handing it over.
17. Stop before each section: is this what he asked, in his words?
18. Slow commands: a fast check while working, the full build at the end.

**The page and the reader**
19. The whole point is that it is easy to read. A source text is never a block: it is broken where its thought turns, no piece over
    60 words, and a line stands between pieces where the reader needs the connection, the unsaid step or the hidden meaning.
20. That line never repeats the words beside it, and is never put there to fill.
21. An explanation gives what the reader would not get alone. No filler, no talk for its own sake, no phrases for effect ("not this
    but that", a question asked in order to answer it, a grand closing line), no sales language, nothing that sounds generated.
22. No document describes itself.
23. The look is up to the house standard (`docs/print-standard.md`) without his having to say so.
24. Before he gets it, the whole is read from the first page to the last at reading size, as a reader, and at each section it is asked:
    does it make sense? is it easy to read? does it give insight? is any of it padding or made up? does it look good on the page?
    The answers are written down by page (`notes/read-through.md`).
25. A finished work is read once more **against itself**, as a critic: the source and the explanation together, looking for what is wrong
    and not for what is fine. A cut never falls inside a sentence. Where the copy has no punctuation, an edition that has it is brought in.
26. **Approval is his own words about the thing itself.** A button Claude worded, a "yes" to another question or silence is not approval to
    publish: he is asked again in plain words, told exactly what will be public and where, and that is what is written down.
27. A review never makes the work worse: the state is saved first, every change is compared with the version before it, and what
    works is left alone. After the last change, however small, the checks and the look at the pages are done again.
28. **Cut to the chase.** The page opens on the teaching. An explanation stands directly under the words it explains, topic by topic; never a
    source whole and then its explanation whole. No preface, no summary, no list of chapters, no note on editions, numbering or parallels, no
    line that only shows thoroughness. A line of ours is there only if the meaning would not open without it. The apparatus lives in `notes/`.

**What a gloss rests on** (from the critic of סוד ב, 2026-12-30)
29. An address is opened when it is cited, and its words stand beside it. An address with no words is where one author's thought was put on another.
30. A conclusion or an "all" (לכן, אפוא, כל, רק) stands only where he says it. Where he says "most", it is most.
31. What the notes call ours, unsure or not found does not stand on the page as his.
32. **The author on his own words comes first**, before any commentator: `review-desk.py find abulafia "<words>"`. In סוד א he had explained eight of the hard places himself, in other
    chapters. And before "not found": search also for the words **beside** the hard one.
33. A word of the old translators is first asked: does it mean this today? (`glossary/false-friends.yaml`.) Silence over such a word misleads more than silence over a strange one.
34. After corrections the whole is read again, not only what was corrected.
35. A check's result is read **before** the work is saved or sent, not after.
36. **Long work is done once.** What it stands on is settled and tried on a small piece first; the words are frozen before the building; one heavy job at a time, the one nearest to being published first; what
    is finished goes out the same hour. (2026-12-31: three films read aloud three times over, workers of a stopped job slowing everything, a film finished for half an hour and reported as an hour away.
    Ronnie: "you wasted way too much time doing things over and over and over again". The table of what happened: `docs/video-workflow.md`.)

## The critical review: what every piece of writing goes through

Ronnie, 2026-12-30: "how you should critically review everything you write - this is part of the repo and I want this for all the future sessions ... make sure we
maintain the same high quality". For **every** work, whatever its kind; the order is fixed, and none of it is skipped because the work is long.
What made the numbers here: in secret ב of the Guide (2026-12-30) the writer's own critical reading found about twenty lines to change that no
script had marked, more than half of them thoughts of his own; in חיי הנפש a reader who had not written it found 81 errors of meaning in chapters whose every check was green.

1. **Understand first.** The text itself, whole; what the repo already understands of it (lexicon, understanding files, another work that explained the same
   passage); its commentators. What an earlier session left unsettled is known before writing, not found out after.
2. **Words and proofs, before a line is written.** Every hard word, its meaning, and the exact words it rests on at their address; each looked up by script. Two lists at the
   end: what can be read another way, and what was not found (nothing is printed on it).
3. **Write a few sections**, and stop.
4. **Read them back as an accuser**, line by line, before the next (`check-explained.py --doubts` names where to look first): *where does he say this?* A line with no answer is cut, also when it is beautiful; most cut lines are the
   ones the writer liked. Then: is it softer than he is? does it say the sentence above again? is there an author at an address who says it, to put his words in place of mine?
5. **As a student**: what have I still not understood? A step he leaves unsaid is looked for in the sources (his proof that אדם's sin was idolatry stood on two
   chapters of the Guide he does not name), and said.
   **Then as a reader, and this one takes out** (Ronnie, 2026-12-30): the text read alone, with nothing of ours on the page; a line of ours stays only where he stops. What a careful learner
   understands by himself is not explained, and a plain passage stands with nothing under it.
6. **The scripts** after each change: quotations, proofs, repetition, too much explanation, sums, pieces over 60 words, every letter of the source there.
7. **A reader who did not write it** reads all of it once, with the sources open, and writes his findings (`prompts/critic-reading.md`, with the kinds of error found so far).
   Each finding is answered: done, or why not. The writer does not mark his own work.
8. **Print, proof, and every page looked at** at reading size, after the last change; what was found is written by page.
9. **Then to Ronnie**, told plainly: what was found and corrected, what is open, what was not checked.

The whole process, its files, commands, checks and limits, for whoever builds on it: `docs/critical-review.md`.

A check is believed only after it was seen to fail (`scripts/plant-errors.py`, run after any change to a check). A new kind of mistake gets a rule here and,
where a script can see it, a check and a planted error, the same day.

## The mistakes (חיי העולם הבא, December 2026)

| What happened | Who caught it | Rule |
|---|---|---|
| Started a book-length work with no plan shown, a thin task list, and long silences | Ronnie, more than once | 8, 9 |
| Wrote on Abulafia before gathering what the repo already understood of him | Ronnie | 1, 16 |
| Statements from memory: that three verses stand one after another; how final letters are counted "as the book says" | Claude, after his rule | 1 |
| Two quotations with words the text does not have | the guard | 1 |
| A wrong page number in Gross; "17 teachings" that were 15; "sixteen phrases" that were twelve | Claude | 12 |
| Marked the text complete before it had been checked against the source | Claude | 11 |
| Stopped the writing again and again for spacing and figure sizes | Ronnie | 14 |
| The end of chapter 8 written from notes, the text not open: it softened what the author says of the one who recites, and gave two phrases a number they do not have | Claude, on reading back | 2, 5 |
| Ideas of its own set beside the text: that day and night are equal in ניסן and תשרי, a light by which the priest sees, who completes the seventh day, a meaning for the crowned letters | Claude, on reading back | 3 |
| Chapters 7 to 10 written almost a chapter at a time, up to fifteen sections marked together, though the rule was one | not caught until this list | 13 |
| Two of the planned teachings left out, and he was told only at the end | Claude | 6 |
| Left the original text in blocks, 126 of them over 60 words and one of 442, though the repo's rule was to split a long stretch, and handed it over | Ronnie | 16, 19 |
| Told him the pages had been looked at: they were looked at small, many to an image, which hides exactly this | Ronnie, by what he saw | 11, 24 |
| Told him it had been read as a student: chapters 0 to 6 were read again, 7 to 10 only as they were written | not caught until this list | 11, 24 |
| Passed a check it had written itself and took "0 errors" for good | Ronnie | 11 |
| Collated the text with Gross's edition, saw places where our copy was garbled and his was clear, passed over them without a word, and handed the book over | Claude, only after Ronnie pressed | 7, 10, 11 |
| Then set about patching the garbled copy word by word, 110 brackets, when the better text could simply be taken whole | Ronnie: "if it's gross as text is better, use gross" | 17, 25 |
| Sentences built for effect ("the reversal is not an ornament") | Claude, on reading back | 21 |
| In the second pass, forty of the connecting lines were questions asked only to be answered in the next line | Claude, on the page-by-page reading | 21 |
| Connecting lines that said the passage again after it ("signs do not bring the student's mind to act"), and one that went beyond it ("the demons do not come from outside") | Claude, on the page-by-page reading | 3, 20 |
| Wrote "proof at 0 errors" in a commit before reading the proof's result, which had errors | Claude, a minute later | 11 |
| Published a book and called it read and done; a critical review the next day found a wrong explanation (18, "ים"), some twenty-five cuts inside a sentence, and long stretches without punctuation | Ronnie, who asked for the review | 7, 11, 25 |
| Took the button "Approve and publish", which Claude had worded, for his approval, published the volume, and wrote "approved" in the notes | Ronnie ("I didn't approve") | 26 |
| Asked him for one merge after another, and suggested closing the session as finished, while the book still had all these faults | Ronnie, by asking for a critical review | 11, 25 |
| Site captions written, published, and only then found inexact when he asked to see them (pages 30 and 155) | Claude, on showing them to him | 7, 26 |
| During the review itself: a correction threw a verse reference into the next passage, a change of style left one word alone at the head of a page, and a heading was stranded at the foot of another | Claude, on looking again after the change | 27 |
| Builds that printed the whole book twice for every small check | the system | 18 |
| (סודות מורה הנבוכים, 2026-12-24) Told him 14% of חיי הנפש was missing from the library, from a script's count, before looking at what the missing words were: another work bound in the same file | Claude, one step later | 11: a finding is looked at before it is told |
| (same) Took texts for whole and exact because they were in the library: two of the works were OCR with one word in fifty wrong, while the exact text lay in the PDF of the same edition | Ronnie, who asked to make sure everything is complete | 16: at the start of a work, each text is checked whole (pages, a second copy) and the best copy is looked for |
| (same) Went on with English translations of the works | Ronnie ("this is all in hebrew") | 17 |
| (same) Wrote "committed and pushed" after each secret and did not say that its PDF was only in the container: `output/` is not in git | Ronnie ("i hope you saving thse pdf to the repo") | `keep_pdf: true` in the book's `book.yaml` keeps every built PDF in `pdf/`, in git; what is saved is said by name |
| (same) The live site held a booklet published the same day from another branch, in neither main nor this copy: publishing from here would have taken it off | Claude, comparing with the live site before publishing | `scripts/deploy-site.sh` refuses to publish from a branch that does not contain the last commit published |
| (same) Finished six secrets while the tracker went on saying "in progress" for all of them: the command that marks the rows changed nothing and said nothing | Claude, from the notice at the start of the session | 15: `notes/tools/mark.py` runs the checks again, marks the rows, and stops if none was marked |
| (same) The contents page of volume 1 sent one secret to the wrong page, and the proof said 0 errors | Claude, looking at the page | 11: the contents page is read line by line against the pages; the build now takes the titles in their order |
| (same) Wrote the opening of volume 2 after reading three of the nine paragraphs of חיי הנפש 17: the command that printed the text was given a range | Claude, by the letter check, before printing | 2: a section is printed whole for reading, and the number of its paragraphs is compared before writing |
| (same) Fifteen secrets set as all of the Rambam, then all of one book, then all of the other, each with a preface, a summary, notes on chapter numbers and "so too in the Guide": the reader never had a teaching beside the words it speaks of | Ronnie: "I want the Abulafia explanation to follow the Rambam's words ... I don't need all this academic extra information ... it's destroying the flow" | 28 |
| (same, 2026-12-25) Passed over five teachings of Abulafia's together with the references and asides beside them ("מעשה מרכבה עניינו עולם התנועה"; "ותקרא אז בשם אלהים חיים"), one of them the very words a heading of ours stood on | Claude, on reading the page, and then on reading the whole list of what was passed over, after the volume had been sent | 11: before a volume is sent, `notes/passed-over.md` is read whole, line by line, asking of each: does it teach? What teaches goes back |
| (same, the one book, 2026-12-25) The proof said 0 errors while on the cover the source line ran into the verse above it | Claude, looking at the page before sending | 24, 27: a new page is looked at, at reading size, whatever the proof says |
| (the lexicon) Entries that said more than their quoted words prove, and proofs cut in the middle of a phrase, had stood since they were written: the check only finds the words, it does not read them | Claude, reading all 226 for print | 1, 25: an entry is read against its words when it is written, and asked whether they say it |
| (the lexicon, his explanations, 2026-12-25) Nine phrases printed in quotation marks as Ronnie's words, and 30 of the 54 quotations in `teacher/terms.yaml`, came from texts edited after he spoke (introduction, refined, teaching), and he was told they had been checked against the recordings | Claude, comparing with the transcripts before sending | 2, 7: a person's words are quoted from the transcript of what was said, never from a text written after it; `teacher-terms.py --check` now refuses the others. And "checked against X" is said only when X was opened |
| (same) A build that failed left the old PDF in place, and the proof passed it with 0 errors | Claude, reading the build's last line | 7: after a build, its own last line is read, and the PDF's page count and time, before the proof is believed |
| (חיי הנפש, 012, 2026-12-25/26) The proof said 0 errors on an English chapter whose grey box had swallowed the text under it, and on an English book whose contents had lost every page number after part one | Claude, looking at the page, and reading the build's own line | 11, 24: a new layout is looked at before anything is written in it; the contents are read against the pages, in each language |
| (same) Sent out eleven writers at once: the token window closed on all of them within minutes, before any had written a chapter; the next day the weekly limit closed on the last two | the system | several agents: three or four at a time, each saving to disk at every paragraph, so that chapters are finished and nothing is lost |
| (same) A reckoning of a writer's own (הדשן = שטן) set on the page where Abulafia says only "בגימטריא" | Claude, on the writer's report | 3: a sum is his when he says it or marks it; another is kept in the notes |
| (same) Told Ronnie "63 paragraphs" when the count was 56 | Claude, a minute later | 12 |
| (same, 2026-12-26) The check of quoted words had been dead below the first Guide quotation of every chapter (one regular expression ran to the end of the file), and it printed "every quotation holds". 59 places (55 in this book, 4 in חיי העולם הבא) had never been looked at; 4 needed correcting, one of them a question of Abulafia's quoted with a word missing, and the book was already on the site | Claude, on planting errors to see what the checks catch | 11: a check is believed only after it has been seen to fail; `python scripts/plant-errors.py` plants known errors and is run after any change to a check |
| (סודות מורה הנבוכים, 2026-12-30) Published 443 pages with "עם ביאור" on the title page, of which 1.3% of the words explain anything; "cut to the chase" had been taken as "explain nothing" | Ronnie, who asked how much was explained | 28 is on prefaces and apparatus, never on the hard word: every wording a student would stop at is opened; the share of explanation is counted before a book is called explained |
| (same) A table in secret א put "true and false" under the tree of life where Abulafia says they come from both trees | the critic of 012, and Claude in the review | 1: a table is read against the sentence it was made from, cell by cell |
| (same) Told him a check for repeated words covers these chapters; none did | Claude, on looking | 7: a check is named only after it was seen to run on that file. `scripts/check-explained.py` now does it, inside `check-section.py` |
| (same) The new check passed a passage with nothing explained in it when another passage shared its block; told as closed, and not run again: it was still open, and hid a hard phrase of the Rambam with nothing under it | Claude, by planting errors, twice | 11: a new check is tried on planted errors before it is believed, and again after it is mended |

| (same, 2026-12-30, secret ב) In the first writing: a reason invented for why the curse of אדם is read on קין; "no second power in the world" where he says only "he sent him"; the two letters of "בן" said to open the word בינה, which they do not | Claude, reading back as a critic before the next section | 3, and the review above, step 4 |
| (same) After the writer's own critical reading, green checks and 71 proofs found, a reader who had not written it found 58 things to correct in secret ב, 18 of them errors of meaning: one gloss said the reverse of his words, one put on Abulafia what שם טוב says, a matching of ours stood as his conclusion | the critic, before it was sent | the review, step 7: a writer does not see his own errors, and the pamphlet waits for its reader |
| (same) סוד א had been handed to Ronnie as finished, and merged into `main`, before a second reader: he found 62 things, 25 of them errors of meaning (evidence turned to allegory, the wrong Master in "שמו כשם רבו", a commentator's words put on someone else) | its critic, after the fact | the review, step 7, for what was already handed over too |
| (same) Wrote lexicon entries from the shell, where the lexicon's hook does not look, and saved and pushed them with an error the check had printed on the line above | Claude, on reading that line after the push | 35; a commit is now refused while the lexicon has errors |
| (same) The first secret was handed over read by its writer alone, though the repo's way of working asks for a reader who did not write it | Claude, on listing for Ronnie what is really done | the review, step 7; the hook now refuses a pamphlet without it |
| (same) The hook looked only at PDFs in `output/`: the copy of the same print kept in a work's `pdf/` could be sent with no check at all | Claude, reading the hook before describing it to Ronnie | what a check does is told from its code, not from memory; the copy is now held to the same |
| (the first three kuntresim, 2026-12-30) 600 explanations where a reader needed about 150: a script refused a passage with nothing under it, so plain words were explained to satisfy it, and every check was green. Ronnie: "how come I read your results and it's so much overexplaining ... you need to actually read as a reader" | **A check that asks for more is as dangerous as one that is missing.** The check for bare passages is gone; `check-explained.py` now refuses too much. The last pass on any work is the reader's, and it only takes out |
| (the same day) The cut went too far in one kind: nine words that a reader today takes in another sense went out with the plain ones (זר "wondrous", not "foreign"; ואם "even though", not "if"), and the three were published so for some hours | The planted-errors test, run before the merge: its words were gone | A word that is read otherwise today does not stop the reader, it misleads him, so reading alone does not find it. **After a cut run `check-explained.py --doubts <chapter>` and answer every line that opens with `today`**; and run `plant-errors.py` before publishing, not after |
| (סוד ד, 2026-12-30) Weaving the Guide and two books left nine lines of Abulafia's ("הנה זאת עדות", "ועם זה", "ועל פינה זו") after passages they do not speak of; the same in three places of secrets ב and ג, already on the site | The critic of סוד ד | Every piece that opens with a pointing word (זה, על כן, ועם זה, והוא) is read against the piece before it **in its own book**; if another stands between, the piece moves, or the other does. Only when neither can move, a note |
| (The pamphlets in English, 2026-12-31) A translation with every check green had 23 errors of meaning in the first pamphlet and 18 in the second; the published English of חיי הנפש, its base, has some of the same | The critics who did not translate them | A translation gets its own critic, the Hebrew open, before he gets it; what is copied from an edition of ours is read again as if it were new, and a fault found there is written down for it (`kuntresim-en/notes/for-012.md`) and told |
| (the same) Four lines printed with a working mark before them ("=6.8:"), and a cover whose last line fell on page 2: the proof said 0 errors | Claude, looking at the pages | Both are now refused by the builder. The pages are looked at even when the proof is clean: what no one thought of, no check has |
| (the same) His "I don't see the 4th pamphlet here", after two askings: he had answered with the button and was asked again | Ronnie | The rule stays (26); but the second asking is one short line at the top of the answer, not at its end after a report |
| (the same day, סוד ה) Made him a button "Publish secret 5", and when he pressed it asked him again, by rule 26 | Ronnie ("just do it") | **No button is made for publishing, `main` or a price.** The question is asked in the text, naming what goes public and where, and he answers in his own words, once |
| (סוד ו) A working mark of an address was printed on a page, with every check green | Claude, reading the page | The builder refuses to print one (`build-course-he.py`); the pages are read after the last change, for just this |
| (the same day) Was about to give him a printed explanation as a video, complete, with the page's diagrams | Ronnie ("not optimized for AI academic complete ... some of the illustrations are lame") | A text for the ear is another work: skill `hold-the-listener`; a picture shows what words cannot, or there is none |
| (the video of חיי הנפש, the same day) A narration rewritten for the listener had 8 new errors of meaning ("the one lasts, the other lasts by it": the father living off the son) | The critic, on a second reading of the changed lines only | A line changed for the ear is a new translation: it goes back to the critic. `prompts/narration-rules.md`, "A narration written for the ear" |
| (the same) Questions were asked in the video ("does anything of her remain?") and no answer came; the author answers them, eight chapters on | The first listener, who "leaned in" and was left | What a text asks aloud is answered, by its author's own words, or not asked |
| (the same) "Do not use the diagrams from the book" written by Claude into the prompt, the brief, the skill and the check, as if Ronnie had said it; he had said not to use the lame ones. The video went up with six pictures in 37:40, and he was told the diagrams were out by his instructions | Ronnie ("my instructions did not say not to use the book's diagrams") | 6: his words are not widened into a rule; what Claude adds to them is marked as Claude's. Diagrams are used, the lame ones left out one by one with the reason (`hold-the-listener`, "Pictures") |
| (the same) The narration was sent out sentence by sentence, each with its own melody and half a second of silence after it, and called good because every word was heard | Ronnie ("it is a bit choppy ... I'm afraid some won't listen because of the narration quality") | A voice is judged as a listener hears it, across sentences, not word by word: passages are read whole (`docs/narration-voice.md`) |
| (the same) "ALL DONE" printed after two builds that had refused to draw | Claude, on the missing files | 7: the last line of a chain of commands says only what the one before it returned; the files are counted |

## What holds them

- **The hook** (`.claude/hooks/guard.py`) sees: words not in the source and wrong numbers, the moment a chapter changes; silence;
  too much written without a mark in the tracker; publishing, `main`, prices; the works to be left alone; a PDF sent without a
  proof at 0 errors; and, for a volume of a work, a PDF sent with a block of the source over 60 words
  (`scripts/check-coverage.py`) or with no reading written down for its pages (`notes/read-through.md`); and, for a pamphlet that explains
  the wording, without its words' proofs found and every finding of its critic answered.
- **It cannot see** a wrong idea, a choice made silently, or a reading that was claimed and not done. Those rest on the rules, and
  on this list being read.

## What Ronnie sees overall

2026-12-24: the quality has gone down since the latest version of the model, and he pays for it by correcting again and again. A session
takes this as its starting point: the first draft is not trusted, by its writer least of all, and "done" is said late.
