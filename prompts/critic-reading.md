# The critic's reading: by one who did not write it

Ronnie, 2026-12-30: "critically review everything you write - this is part of the repo and I want this for all the future sessions ... these are what makes the
repo special". In every work that explains a text, after the writer's own passes and before the print, one who did not write it reads all of it once, slowly, with the
sources open. The writer does not mark his own work: on סוד ב of the Guide his own critical reading had been done, every script was green and 71 proofs were
found, and the critic then found 58 things, 18 of them errors of meaning; on סוד א, which had been handed over without a critic, 62, 25 of them errors of meaning.

## What the critic is given
- **The sheet**, text and explanation side by side: `python scripts/check-explained.py --sheet <chapter.md>`.
- **The doubts**: `python scripts/check-explained.py --doubts <chapter.md>`: addresses with none of their words, conclusions and "all" of the writer's, wordings the
  notes call unsure, words read otherwise today. A list to open one by one. It named 12 of those 18 errors of meaning, and missed 6: it does not replace the reading.
- **The words and their proofs** (`notes/milim-NN.md`), with what could be read another way and what was not found.
- **The sources**: `python scripts/review-desk.py show | find | verse | sum`. Nothing from memory: a finding rests on words that were opened.

## What he asks of each line, in this order
1. **Is it what these words mean, here?** The old Hebrew is hard and the explanation smooth: where the two part, look twice.
2. **Where does it say this?** The text, an author at an address, a verse, plain Hebrew. A thought that only the writer has goes, however fitting.
3. **Does it say more than he says, or softer?** He is not improved and not made comfortable.
4. **Does it say the sentence again** in other words?
5. **What would a student who never opened these books still not understand?** Silence over a hard word is a finding too.
6. **Is it plain?** No line for effect.

## Where errors were found, and how each looked (סוד ב, 2026-12-30)
| The kind | The case |
|---|---|
| The reverse of his words | "עניין כולל שמות הרבה" explained as one name for many things; he says many names, one thing, and the sentence before said so |
| Who does what to whom | "השגת השכל הפועל" explained as understanding that comes *from* it; it is man's grasping *of* it |
| One author's words put on another | "the serpent is the imagination (חיי הנפש)": that page says it of the rider; of the serpent it is שם טוב. The address stood with none of its words |
| Our matching as his conclusion | "שלושת האחים הם **אפוא** שלושת הכוחות שבנפש": the notes said "ours", the page did not |
| "All" where he says "most" | "**כל** סיפור נכתב ..."; he: "ברב המקומות" |
| A quotation cut before its point | "הוא המשכיל", where he goes on "או הנביא" |
| A commentator on another wording | "שנמחל" (forgiven) explained by קרשקש, who reads "שהאריך" (gave him time) |
| Softened | "נמשכה אחר המפתה" for "זנתה"; "in every man and woman" added for comfort |
| Two words written alike | "ובעלה" (and lay with her) beside "בעלה" (her husband), passed over in silence |
| A word that means something else today | "הרמוז אליו" pointed at, not hinted; "נמשך ל" that follows from; "משתומם" laid waste; "התבודדות" being alone. Each new one goes into `glossary/false-friends.yaml` |
| "Not found", and it was there | "כ' הוויות": he explains the words beside it in חיי העולם הבא. Search also for the neighbours of the hard word, in all his works |
| The step before | "אלא אם תרצה" explained, and not what it is an exception to: that sentence had been passed over |
| The verse is of someone else | "עשה את האדם" is of the generation of the flood; he reads it of אדם. Say so |

And in סוד א (the same day; 62 findings, 25 of them errors of meaning, in a pamphlet already handed over):

| The kind | The case |
|---|---|
| **He explains it himself**, elsewhere, nearly in the same words, and a commentator was used, or "not found" written | "הנפש כל ואינה חלק" (חיי הנפש 12.4); "למוד מצות" (מפתח השמות 2.21); "צורת שכל … דמיון דעת" (סתרי תורה 40.7); "שמו כשם רבו" (סתרי תורה 8.4). Eight places. First: `review-desk.py find abulafia "<words>"` |
| Evidence turned into allegory | "ודעתן של נשים קלה", brought as proof from what the eye sees, explained as a symbol of matter and form |
| The example teaches the mistake | form explained by the carpenter's chair, where the form is its shape; the Rambam has just said that shape is not what he calls form |
| The right words of a commentator, said of someone else | "נטה לדברים השכליים": שם טוב on the father, printed on the son |
| Half of a definition | השכל המעשי, by a sentence the Rambam says of one of its two parts |

And in סוד ד (2026-12-30; 30 findings, 10 of them errors of meaning, on 68 short explanations):

| The kind | The case |
|---|---|
| **A "this" that points at the wrong passage**, where several texts are woven | "הנה זאת עדות ברורה" is said of a verse in ירמיה; it stood after the matter of "היום", eighteen pages on. Read every piece that opens with זה, על כן, ועם זה, והוא against the one before it in its own book |
| Cause and effect turned round | the red cow "is called mother because she atones"; רש"י: she atones because she is the mother |
| The reading the Gemara rejects | "חזקיהו added the month when ניסן had come"; it goes on: on the thirtieth of אדר |
| The print drops a vowel point the edition gives on purpose | "יותר לך" (יוּתַּר, will be untied) read "more" |
| "He does not say", and he says it in the next sentence | what is to be forgotten: the memory of עמלק; the sentence had been printed forty pages later |
| The praise of one reading set on another | "נצחי וקיים", said of the acquired intellect only, put on any understanding |

And in סוד ה (2026-12-31; 29 findings, 14 of them errors of meaning, on 40 short explanations):

| The kind | The case |
|---|---|
| **A frame of the Guide set inside his sentence** turns it round | "every necessary being has no cause" stood before "חוץ מן הסבה הראשונה": as if the First Cause did have one. A frame goes after his sentence is whole |
| "Them" that changes its people | "ישוב אליהם" of his four powers, read of the four elements after a frame that speaks of the elements |
| A definition that is right, of another thing | "קניין", from the page on the qualities of the soul: it contradicted his next words |
| A word of his spelled like another | "עצמותינו", what we are, read "our bones", on what is left after death |

סוד ו (2026-12-31), 34 findings, 11 of them errors of meaning; every script green, and his own works searched first:

| The kind | The case |
|---|---|
| The right guess on the wrong word | "הידוע" explained as the evil inclination; it is "שיתוף הידוע", the known sharing of a name, and the guess belongs to the "הוא" after it |
| His reason in another book put for the reason he gives here | "והפחד משום מאמר ...": the reason is the verse, and its end, "וכליתיך", was not printed |
| A quotation about two others | "אחד טוב ואחד רע", said of יעקב and עשו, set on the two inclinations; he speaks of those plainly elsewhere |
| A gloss that drops the word the next sentence is built on | "fish and fowl" for his "תנינים": and the next line is why the dragon was blessed |
| A gloss that empties the sentence | "even the demon": explained as everything that has matter, so "even" says nothing |
| Dots in the bold that hide the hard word | "בראתיו … יאמתני": the word between them is the one nobody understands |
| One word, two uses, side by side | "שיתוף": one name for two things, and, three lines on, something in common |

And in the English of these pamphlets (2026-12-31; 98 findings on the first two, 41 of them errors of meaning, every script green):

| The kind | The case |
|---|---|
| **An imperative made a statement** | "ועליהם בנה חדרי בינה": "chambers were built"; he calls on the reader: build |
| Who does what to whom | "הדומה לאלוהית אשר היא הדבקה עמה": it is the divine grasp that cleaves to man's |
| **English says the opposite of what was meant** | "takes leave" (says goodbye) for נוטל רשות (gets permission); "we do not hold it of every son" (of some) for "of none"; "past searching out" for "without number" |
| One word of his in two English words, where the proof hangs on the word | דעת: "understanding" and then "mind" |
| "Matter" for עניין, beside matter and form | "the matter of image is the form of the intellect": say meaning, thing, respect |
| **What the Hebrew reader sees in the word itself** | אדם is both Adam and man; דמות and דמיון are one root; עובד אדמה works and serves: a short note, or the Hebrew beside the word |
| A "he", "it", "this" plain in Hebrew by its gender | "his first wife" after "the Rav": whose? The name in [brackets] |
| A comma that changes who is meant | "every student, who is the true son" |

## What he gives
`notes/critic-NN.md`: a table, errors of meaning first, then hard words left silent, then the writer's own thoughts and repetitions:

`| piece | what is wrong | the words that show it | what to put | done |`

Then "## Could not settle". What is good is not listed. The "done" column stays empty: the writer fills it. The critic changes nothing else.

## What the writer does with it
1. Looks each finding up himself before taking it: the critic errs too. What rests on no source he leaves out, and says so in the last column.
2. Corrects, errors of meaning first; answers every row (`done`, or why not). An open point goes to the notes ("could be read another way", "not found").
3. Runs the checks, then **reads the whole sheet again**: corrections bring errors of their own (three, that day).
4. New kinds of error: a line in the table above; a script check with a planted error, if a script can see it (`docs/critical-review.md`).

## To hand it to an agent
One agent, one chapter, no part in the writing. The words that were used, to be filled in:

> You are the critic of a pamphlet you did not write: `<chapter.md>`, in `<work>`. The owner's rule: explain the hard wording literally, nothing invented, nothing from memory, nothing
> repeated, nothing softened. 1. Read `prompts/critic-reading.md`. 2. Run `python3 scripts/check-explained.py --sheet <chapter.md>` into a file and read it whole, slowly, once; run `--doubts`
> and open every place it names. 3. Read `<work>/notes/milim-NN.md`. 4. For any doubt open the source with `scripts/review-desk.py`. 5. Look for what is wrong, not for what is fine. 6. Write
> only `<work>/notes/critic-NN.md`, as the prompt says, the "done" column empty. No git, no builds, no other file. Report: how many findings of each kind, and the five most serious.

## And what can go (Ronnie, 2026-12-30)
Mark also every explanation a careful reader could do without: a plain word said again, a sentence that tells what the text beside it tells, a proof nobody asked for. A finding of yours is an error of meaning, a place where
a reader is really stopped, or a line to take out. "A hard word left silent" is a finding only if he would stop there. The answer to a finding is the shortest line that settles it, or a cut; never a quotation added to show that it was looked up.
One kind stays however short the page is: a word he thinks he knows and that means something else here (`glossary/false-friends.yaml`; `check-explained.py --doubts`, the lines `today`). He does not stop at it; he misunderstands.
