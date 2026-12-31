# Decisions

| Date | Question | Decided | By |
|---|---|---|---|
| 2026-12-24 | The books | The three works of Abulafia on the Guide; the Rambam's text first, the related teaching after it | Ronnie |
| 2026-12-24 | Language | Hebrew only, nothing English | Ronnie |
| 2026-12-24 | The site of Yad Ben-Zvi opened for this environment | Yes (it then refused automated reading by itself) | Ronnie |
| 2026-12-24 | The title | סודות מורה הנבוכים | Ronnie (asked) |
| 2026-12-24 | How much of Abulafia prints | Every word of חיי הנפש and סתרי תורה, three volumes by the Guide's three parts; given to him one secret at a time, each its own PDF | Ronnie (asked) |
| 2026-12-24 | How much of the Rambam prints | The passages the secret rests on, his own words in whole sentences, at the head of each secret, with the reference of every other chapter Abulafia names; short chapters whole | Ronnie (asked) |
| 2026-12-24 | ספר הגאולה | Go on with the two books; if its Hebrew turns up its passages are added to their secrets | Ronnie (asked) |
| 2026-12-24 | The form of secret א, asked "is this form right for the other 35 secrets, so I can go on to secret ב?" | "Go on to secret ב" | Ronnie (asked; the words of a button, so his approval to go on, not to publish) |
| 2026-12-24 | How to go on after secret ב | "continue autonomously keeping me updated in detail": secret after secret, each checked and sent, a detailed word at each step | Ronnie |
| 2026-12-24 | The PDFs | "i hope you saving thse pdf to the repo": kept in `volume-1/pdf/`, in git, at every build | Ronnie |
| 2026-12-24 | Publishing | "when yuo are done publish them to the site": to the site when the work is done; his own words, so his approval to publish then | Ronnie |
| 2026-12-24 | When to publish, asked "wait for the whole work, or take the six finished secrets now?" | "Publish the six now": secrets א-ו to the site, one work with six parts (`catalog/catalog.yaml`, `sodot-hamoreh`) | Ronnie (his own words the same day, "publish them to the site"; the time by a button) |
| 2026-12-24 | "Merge this branch into main?", so that the live site is in main | "Merge into main" | Ronnie (asked) |
| 2026-12-24 | "Should each new secret go onto the site and into main as soon as it is finished?" | **"Only when I say"**: a finished secret is committed and pushed on its working branch, its PDF kept and sent to him; nothing goes to the site or into main without his word for it, each time | Ronnie (asked) |
| 2026-12-25 | Publishing the whole work, after he was told what is in it (the passages against the founder of Christianity, on the nations and on man's begetting, printed as they stand; that no one but Claude has read it) | **"publish the three volumes to the site and merge into main"**: the three volumes in the place of the first six secrets; the branch merged into main | Ronnie, in his own words |
| 2026-12-24 | **The form, for every secret, and going back over all of tonight's** | "I want to bring the Abulafia explanation following the Rambam section that you brought ... I don't need any prefaces or any extra things about the Abulafia explanation. I want the Abulafia explanation to follow the Rambam's words, and I don't need all this academic extra information around Abulafia or even the introduction ... make this throughout this repo, you cut to the chase ... I actually want to go back now and change it for all of the parts that we did tonight" | Ronnie |
| 2026-12-24 | The same, said again | "fix all the previous outputs you did in this session, all of them should be in this new form" | Ronnie |
| 2026-12-24 | How Claude read it (told to him with the model, כח ופועל; his to correct) | Woven, topic by topic; our prefaces, summaries, glosses of apparatus and closing notes gone; figures, tables and reckonings that open the teaching stay; Abulafia's own lists of chapters, remarks about his book and his two introductions passed over, each listed (`check-coverage.py --passed`), every other word of his printed | Claude |

## Waiting for him
- **Published 2026-12-25 at his word** (table above): the three volumes, 46 of their pages in the viewer, on the site; everything in main. The six old addresses (`sodot-hamoreh-1-01.pdf` to `-06`) open the same secrets in the new form.
- **What is passed over** of Abulafia's words is listed chapter by chapter in `volume-1/notes/passed-over.md`; any of it goes back if he wants it. The opening keeps the teachings of the two
  introductions only (11 pages): his two songs, the lists, how he came to write and his students are passed over. If he wants no opening at all it comes out.
- **On the public site as they stand, by his word**: volume 1, secret יד (סתרי תורה 16.10, against the founder of Christianity, by name) and volume 2, secret יא (סתרי תורה 28.3, on the nations), printed whole with no word of
  mine on them; volume 3, secret י (סתרי תורה 40.5-40.6). None of these pages is among those the viewer shows.
- **A reader who did not write it**: no one but Claude has read the three volumes.
- **Volume 1's back page** (chosen by Claude, he was away; `back:` in `volume-1/book.yaml`): two of its lines stood in the introductions that are now passed over, and were replaced by lines
  printed inside. The front page is plain: a figure on it, as he asked for חיי העולם הבא, is his to ask for.
- **Volume 3** is written whole in the new form (the opening, א-י, the volume whole), 2026-12-25; published the same day. Its back page (chosen by Claude; `back:` in `volume-3/book.yaml`): lines of the
  volume itself, the headline "האוהב והאהוב קיימים לעד". Passed over in it, besides the lists and what he says of his books: his defence against his critics (סתרי תורה 40.8, 40.11, 40.13) and his closing song
  (40.18); the opening's poem on the soul (חיי הנפש 30.4-30.5) is printed. Secret י speaks of man's begetting in plain words (סתרי תורה 40.5-40.6), printed as they stand.
- **Volume 2's back page** (chosen by Claude; `back:` in `volume-2/book.yaml`): lines of the volume itself, the headline "הנבואה היא עניין שכולו אהבה".
- **Volume 2, the opening**: Gross's edition prints three pages of חיי הנפש twice (פא-פג, פד-פו), letter for letter. They are printed once. Nothing of the text is left out.

## 2026-12-25: one book, and the lexicon in print
Asked by Ronnie: "take all the different pamphlets and arrange them in one single work with a nice front page and our back page, picking the
best enticing lines etc. like we did before, so now 1 book that includes all of them (you can leave the individual pamphlets on the site for
now, but move them down to the bottom)"; asked which, he chose **the 36 secrets** (the three volumes as one book). Built as `whole/`: the
volumes' own chapters (`joins:`, `scripts/coursebook.py`), so a change in a volume is a change in the book. Chosen by Claude: the parts'
names (his own, חיי הנפש first and סתרי תורה under it), the drawing on the front (the garden of סתרי תורה 40.17), the line over the list of
the secrets (1.14), a line on each part's page, the back page's lines. His words are also the word to put it on the site.

"and of course publish a new lexicon, we have it as a document, and arrange, review and organize it nicely as well and publish": the lexicon
reviewed, put in order (`knowledge/lexicon-order.yaml`) and printed (`scripts/build-lexicon.py`). Merging into main was not asked this time.

## 2026-12-30: a critical review, and the first secret explained
Asked by Ronnie: how much of this is Claude's ideas and how much the text arranged; and to explain the wording of Abulafia and of the Rambam, the
first secret first, "and see how it comes up"; "print them as individual pamphlets, one per section, leaving the original alone for now".
The review: `kuntresim/notes/review.md` (1.3% of the words explain anything). The pamphlet: `kuntresim/`, how it is written `kuntresim/notes/way.md`.
The three volumes and the one book are untouched, on the site as they were. Merged into `main` the same day at his word ("Merge into main"); not asked, and not done: the site. Chosen by Claude, his to
change: the look of the three voices, the picture on the front (he asked for "a nice front page image": the word אדם over water, from "דומה לו אבל אינו
הוא", חיי הנפש 3.3), the lines of the outside page, bringing back four sentences of סתרי תורה 3.5 the published secret passed over.

## 2026-12-30, later: secret by secret, lean, and what goes to the site
Ronnie: the pamphlets stay individual, "not a single book"; "are you overdoing it now?", and then "Trim secret 1": done. The same day, his word to publish: "go back to chayei haolam haba after this with these
hooks and update, fix and publish a new pdf to the site, same for chayei hanefesh. then update the dictionary and republish, and publish the 2 existing moreh kuntresim." So: סוד ג is finished first; then
חיי העולם הבא, חיי הנפש, the lexicon, and the two finished pamphlets (א, ב) go to the site. And then: "merge all into main of course when you're done and make sure all published nicely": merged into `main` when all of it is done.

## 2026-12-30: a page of its own on the site
Ronnie: "show on the main site like you do now the text for the Moreh, but when you click on it then you should have another page just for the Moreh that's showing all the individual pamphlets that we could be giving
out". Made: `site/moreh.html`, `site/he/moreh.html` (`hubs:` in `catalog/catalog.yaml`): each kuntres a card, a page and a link of its own; under them the one book and the three volumes, which left the list of texts.
סוד ג went up with the first two under his "let's publish everything we have".

## 2026-12-31: סוד ד, and ב and ג as corrected: ready, not published
His message was "Publish ד, ב and ג", word for word a button Claude had made. By rule 26 (`docs/guardrails.md`) that is not yet his approval: everything was made ready on the branch, and he was asked in plain words, with
what will be public and where, and whether the same goes into `main`. His answer is to be written here, in his words.
**His answer, the same day, in his words:** "idont seethe4thpamphlet here https://esoterics611.github.io/he/moreh.html". Published then: סוד ד, and ב and ג as corrected. He said nothing of `main`: not merged; asked again when the next work is given.

## 2026-12-31: the four pamphlets in English
Ronnie: "and let's do a careful English translation for the 4 pamphlets we have, be so careful reading it as a new student etc." Before סוד ה, whose reading is kept in `kuntresim/notes/milim-05.md`.

## 2026-12-31: the English pamphlets published, and the corrected Hebrew ones
Ronnie: "deploy everything when done, then keep going to next secret". On the site the same day: secrets 1-4 in English (20, 32, 44, 68 pages), each on the same card, page and address as its Hebrew; the Hebrew
again, with what the critics of the English found: א (a passage moved to its place, one short note), ב (that the serpent is the imagination), ג (David, the fourth leg), ד (the note on Hezekiah's leap month, which had the
Gemara's reason turned round). Every changed file compared live. `main` was not merged: he did not say it, and is asked. The faults found in the published English of חיי הנפש are listed in `kuntresim-en/notes/for-012.md`, not
entered: he is asked.
**His answer, the same day, in his words:** "yes correct both and republish, and merge into main". So: the corrections entered in חיי הנפש, English and Hebrew, both on the site again; and this branch merged into `main`, with סוד ה as it stands
(written, not yet read by its critic, not on the site).

## 2026-12-31: סוד ה, published
His message was "Publish secret 5", word for word a button Claude had made (rule 26). Everything is ready on the branch: its card, its page and PDF, built into `site/`; not deployed, and not merged into `main`. **His answer, the same day, in his words:** "just do it". Published then, and merged into `main` (the question had named both).

## 2026-12-31: סוד ו, published
Asked in plain words, with no button: "Should I put סוד ו on the Moreh page of the site and merge everything into `main`?" **His answer: "yes& yes".** Published and merged the same day. In it, chosen by Claude and told to him: the passage on his joy
(סתרי תורה 8.4), which the volume passes over, is printed, because the next sentence rests on it.
