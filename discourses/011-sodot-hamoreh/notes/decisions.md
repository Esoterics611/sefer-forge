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
| 2026-12-24 | **The form, for every secret, and going back over all of tonight's** | "I want to bring the Abulafia explanation following the Rambam section that you brought ... I don't need any prefaces or any extra things about the Abulafia explanation. I want the Abulafia explanation to follow the Rambam's words, and I don't need all this academic extra information around Abulafia or even the introduction ... make this throughout this repo, you cut to the chase ... I actually want to go back now and change it for all of the parts that we did tonight" | Ronnie |
| 2026-12-24 | The same, said again | "fix all the previous outputs you did in this session, all of them should be in this new form" | Ronnie |
| 2026-12-24 | How Claude read it (told to him with the model, כח ופועל; his to correct) | Woven, topic by topic; our prefaces, summaries, glosses of apparatus and closing notes gone; figures, tables and reckonings that open the teaching stay; Abulafia's own lists of chapters, remarks about his book and his two introductions passed over, each listed (`check-coverage.py --passed`), every other word of his printed | Claude |

## Waiting for him
- Nothing to decide now ("keep working autonomously ... dont ask me", 2026-12-24).
- **The site and main still carry secrets א-ו in the old form** (put up at his word before the new form). The new form is finished for all of volume 1 (the opening, א-יד, the volume whole)
  and for all of volume 2 (the opening, א-יב, the volume whole); none of it is on the site or in main, by "Only when I say". His word is needed to replace them.
- **What is passed over** of Abulafia's words is listed chapter by chapter in `volume-1/notes/passed-over.md`; any of it goes back if he wants it. The opening keeps the teachings of the two
  introductions only (11 pages): his two songs, the lists, how he came to write and his students are passed over. If he wants no opening at all it comes out.
- **Secret יד before it is published**: סתרי תורה 16.10 speaks at length, by name, against the founder of Christianity. It is printed whole, as he decided ("every word"), with no word of
  mine on it, and one reckoning of it left out of the box. Whether it goes to the public site as it stands is his to say. So too volume 2, secret יא: סתרי תורה 28.3 on the nations ("גופם ערל ואינם כי אם גולם ועפר"), printed whole, no word of mine on it.
- **Volume 1's back page** (chosen by Claude, he was away; `back:` in `volume-1/book.yaml`): two of its lines stood in the introductions that are now passed over, and were replaced by lines
  printed inside. The front page is plain: a figure on it, as he asked for חיי העולם הבא, is his to ask for.
- **Volume 3** is written whole in the new form (the opening, א-י, the volume whole), 2026-12-25; not on the site or in main. Its back page (chosen by Claude; `back:` in `volume-3/book.yaml`): lines of the
  volume itself, the headline "האוהב והאהוב קיימים לעד". Passed over in it, besides the lists and what he says of his books: his defence against his critics (סתרי תורה 40.8, 40.11, 40.13) and his closing song
  (40.18); the opening's poem on the soul (חיי הנפש 30.4-30.5) is printed. Secret י speaks of man's begetting in plain words (סתרי תורה 40.5-40.6), printed as they stand.
- **Volume 2's back page** (chosen by Claude; `back:` in `volume-2/book.yaml`): lines of the volume itself, the headline "הנבואה היא עניין שכולו אהבה".
- **Volume 2, the opening**: Gross's edition prints three pages of חיי הנפש twice (פא-פג, פד-פו), letter for letter. They are printed once. Nothing of the text is left out.
