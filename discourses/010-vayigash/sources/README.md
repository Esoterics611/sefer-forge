# Sources for discourse 010 (VaYigash)

The VaYigash maamarim of the Rebbeim after the Alter Rebbe, taken from chabadlibrary.org
(ספריית ליובאוויטש) through its own API (`/books/api/main?path=<id>`) on 2026-12-14, one file per
maamar, one `## Source: <url>` section per printed page or column, the page as the site heads it
in the comment under it. Kept exactly as the site gives them (its markup `[cup]`, `[ftnref_…]`
included; the Rebbe's footnotes are not in the site's page text): never edit them.

| File | Maamar |
|---|---|
| `torat-chaim-vayigash.md` | אדמו"ר האמצעי, תורת חיים, בראשית ח"ב, ד"ה ויגש אליו יהודה (רל ע"א ואילך) |
| `mitteler-kuntres-maamarei-hazohar-vayigash.md` | אדמו"ר האמצעי, קונטרס מאמרי הזהר, ויגש תקע"ח (זוהר ר"ה ע"א) |
| `tzemach-tzedek-5615-vayigash.md` | מאמרי אדמו"ר הצמח צדק, תרט"ו, ד"ה ויגש אליו יהודה |
| `maharash-5627-vayigash.md` | תורת שמואל, תרכ"ז, ד"ה ויגש אליו |
| `maharash-5629-vayigash-a.md` | תורת שמואל, תרכ"ט, ד"ה ויגש (קיצור מד"ה ויגש אליו יהודה) |
| `maharash-5629-vayigash-b.md` | תורת שמואל, תרכ"ט, ד"ה ויגש אליו יהודה (on the Tzemach Tzedek's 5615 almost word for word) |
| `rashab-ayin-beis-vayigash-5670.md` | המשך תער"ב, ח"ב, ש"פ ויגש תר"ע |
| `rebbe-5725-vayigash.md` | מאמרים מלוקטים, ח"ב, ד"ה ויגש אליו יהודה, תשכ"ה |
| `rebbe-5732-vayigash.md` | מאמרים מלוקטים, ח"ב, ד"ה ודוד עבדי נשיא להם, תשל"ב |
| `rebbe-5736-vayigash.md` | מאמרים מלוקטים, ח"ב, ד"ה ויגש אליו יהודה, תשל"ו |
| `rebbe-5746-acharon-shel-pesach.md` | מאמרים מלוקטים, ח"ג, ד"ה ועבדי דוד מלך עליהם, אחרון של פסח תשמ"ו |
| `rebbe-asara-beteves-vayechi.md` | מאמרים מלוקטים, ח"ב, אור ליום ג' פ' ויחי, עשרה בטבת |
| `rebbe-likkutei-sichos-35-vayigash-3.md` | לקוטי שיחות, חל"ה, ויגש, שיחה ג (מלך ונשיא) |
| `rebbe-5729-vayigash-tm.md` | תורת מנחם, חנ"ה, ד"ה ויגש אליו יהודה, ש"פ ויגש תשכ"ט (בלתי מוגה) |
| `rebbe-5725-vayigash-tm.md` | תורת מנחם, חמ"ב, ד"ה ויגש אליו יהודה, ש"פ ויגש תשכ"ה |
| `rebbe-5732-vayigash-tm.md` | תורת מנחם, חס"ז, ש"פ ויגש תשל"ב (the maamar as said) |
| `rebbe-5711-vayigash-sicha-tm.md` | תורת מנחם, ח"ב, שיחת ש"פ ויגש תשי"א |
| `rebbe-5725-vayigash-sicha-tm.md` | תורת מנחם, חמ"ב, שיחת ש"פ ויגש תשכ"ה |
| `rebbe-5729-vayigash-sicha-tm.md` | תורת מנחם, חנ"ה, שיחת ש"פ ויגש תשכ"ט |
| `rebbe-5732-vayigash-sicha-tm.md` | תורת מנחם, חס"ז, שיחת ש"פ ויגש תשל"ב |

Torah Or itself is in `sources/chabad/torah-or.he.json` (`sources/md/torah-or/11-vayigash.md`).

Not on the site, so not here: אור התורה בראשית (the site has only במדבר and דברים); the
Rayatz's VaYigash maamarim (the site has only ספר המאמרים תרפ"ט, תרצ"ב–תרצ"ג); the Rashab's
ד"ה ויגש that the Rebbe cites in 5725; מאמרי אדמו"ר הזקן beyond Torah Or (the site's four
volumes have no VaYigash maamar).

Not yet here, wanted for the spine "ועבדי דוד / ודוד עבדי" (the Rebbe's maamarim from 5752 back): the Dvar
Malchut of ש"פ ויגש תשנ"ב (he.chabad.org, not fetched); the two ד"ה ועבדי דוד of תשמ"ב and the talk of אחרון של
פסח תשמ"ח, on which לקוטי שיחות חל"ה rests; the Rayatz's ד"ה ועבדי דוד itself (known here only as the Rebbe
brings it, תשל"ב).
