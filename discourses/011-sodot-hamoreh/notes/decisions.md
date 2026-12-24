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
- Nothing to decide now ("keep working autonomously ... dont ask me", 2026-12-24). Finished and not on the site or in main, waiting for his word: secrets ז to יד, the opening (פתח הספר), and volume 1 whole. (Before that, told him that "done" is read as the whole work, or a whole volume if he says so; he can have the finished secrets go up sooner.)
- **Secret יד before it is published**: סתרי תורה 16.10 speaks at length, by name, against the founder of Christianity. It is printed whole, as he decided ("every word"), with no word of
  mine on it, and one reckoning of it left out of the box. Whether it goes to the public site as it stands is his to say.
- **Volume 1 as a book** (2026-12-24, chosen by Claude, he was away): a back page of the text's own lines, by his standing rule for every printed work; which lines, Claude's choice (`back:` in
  `volume-1/book.yaml`). The front page is plain: a figure on it, as he asked for חיי העולם הבא, is his to ask for.
- **Volume 2, the opening**: Gross's edition prints three pages of חיי הנפש twice (פא-פג, פד-פו), letter for letter. They are printed once (Claude, 2026-12-24; to be told to him). Nothing of the text is left
  out.
