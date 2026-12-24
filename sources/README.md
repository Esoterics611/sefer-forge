# sources/ — the books our texts cite

Reference works kept in the repo, so that every citation in a session's text can
be looked up and quoted from a known copy: in the reading pack built before a
lesson is recorded (`prompts/references-pack.md`), and in anything printed later.

| Work | File | From |
|---|---|---|
| עץ חיים | `arizal/etz-chaim.he.json` | Sefaria, "Sefer Etz Chaim" (hebrew.grimoar.cz), Public Domain |
| פרי עץ חיים | `arizal/pri-etz-chaim.he.json` | Sefaria, "Pri Etz Chaim" (hebrew.grimoar.cz), Public Domain |
| שער הגלגולים | `arizal/shaar-hagilgulim.he.json` | Sefaria, "Sha'ar HaGilgulim" (hebrew.grimoar.cz), Public Domain |
| שער הכוונות | `arizal/shaar-hakavanot.he.json` | Sefaria (hebrew.grimoar.cz), Public Domain |
| שער המצוות | `arizal/shaar-hamitzvot.he.json` | Sefaria, Jerusalem 1872, Public Domain |
| זוהר | `zohar/zohar.he.json` | Sefaria, "Vocalized Zohar, Israel 2013"; licence unknown |
| מקדש מלך | `zohar/mikdash-melekh.he.json` | Sefaria, Zholkva 1864, Public Domain |
| תניא | `chabad/tanya.he.json` | Sefaria (Kehot); licence not stated |
| תורה אור; הערות לתורה אור | `chabad/torah-or.he.json`, `chabad/torah-or-notes.he.json` | Sefaria (Kehot); licence not stated |
| פדה בשלום (שערי תשובה); שער היחוד, אדמו"ר האמצעי | `chabad/padah-beshalom.he.json`, `chabad/shaar-hayichud.he.json` | chabadlibrary.org, as taken into discourses 006 and 007 (their sessions' `ocr.md`); JSON by `scripts/chabadlibrary-import.py` |
| נהר שלום (with הקדמת רחובות הנהר), the Rashash | `sharabi/nahar-shalom.he.json` | hebrew.grimoar.cz, kept as downloaded in `sharabi/nahar-shalom.grimoar.htm`; JSON by `scripts/grimoar-import.py` |
| קונטרס חסדי דוד, R. David Magar | `sharabi/chasdei-david.he.json` | the same, `sharabi/chasdei-david.grimoar.htm` |
| R. Abraham Abulafia: חיי העולם הבא, וזאת ליהודה, אור השכל, ספר החשק, אמרי שפר, גן נעול, שבע נתיבות התורה, אוצר עדן הגנוז, גט השמות | `abulafia/<id>.he.json` | hebrew.grimoar.cz, kept as downloaded in `abulafia/<id>.grimoar.htm`; addressed by heading (`abulafia/README.md`) |
| R. Abraham Abulafia, all 23 works in Amnon Gross's edition (שומר מצוה, נר אלהים, ספר המלמד, חיי הנפש, סתרי תורה, the מפתחות, ...) | `abulafia/gross/<id>.he.json` | archive.org's OCR of the edition, kept as downloaded in `abulafia/gross/gross-complete.djvu.txt`; JSON by `scripts/abulafia-gross.py import`; addressed by line (`abulafia/README.md`) |
| R. Abraham Abulafia, from Gross's later PDFs: ספר הצירוף, אוצר עדן גנוז, מפתח החכמות, מפתח השמות; his school: שערי צדק, סולם העליה (R. Yehuda Albotini) | `abulafia/pdf/<id>.he.json`, `abulafia/school/<id>.he.json` | read from the PDFs' own type by `scripts/pdf-font-decode.py` (raw copy `<name>.decoded.txt`, never edited; corrections in `<name>.corrections.yaml`); JSON by `scripts/edition-import.py`; addressed by heading, printed pages marked (`abulafia/README.md`, skill `decode-pdf-edition`) |
| מורה נבוכים, the Rambam's Guide in Ibn Tibbon's Hebrew | `rambam/moreh-nevuchim.he.json` | Sefaria (mobile.tora.ws), Public Domain; whole; the version Abulafia quotes |
| Abulafia's חיי הנפש and סתרי תורה on the Guide, exact text | `abulafia/gross/chayei-hanefesh-pdf.he.json`, `abulafia/gross/sitrei-torah-pdf.he.json` | the text of Gross's PDF itself, by `scripts/pdf-text-extract.py` (raw copy `abulafia/gross/pdftext/`); JSON by `scripts/edition-import.py`; a secret has the same section number in both |
| שערי קדושה (R. Chaim Vital): parts 1-3; part 4 whole | `arizal/shaarei-kedusha.he.json`; `arizal/shaarei-kedusha-4.he.json` | Sefaria (hebrew.grimoar.cz), Public Domain; part 4 read from Gross's vocalized PDF like the above |
| ספר יצירה (common recension and the Gra's) and the commentaries of רס"ג, ראב"ד, רמב"ן, הגר"א, פרי יצחק | `yetzirah/<id>.he.json` | Sefaria, Warsaw 1884, Public Domain |
| פרדס רמונים (R. Moshe Cordovero) | `ramak/pardes-rimonim.he.json` | Sefaria (hebrew.grimoar.cz, Koretz 1780), Public Domain |
| שערי אורה (R. Yosef Gikatilla) | `gikatilla/shaarei-orah.he.json` | Sefaria (hebrew.grimoar.cz), Public Domain |

`sources.yaml` is the catalog: each work's file, how our texts abbreviate it
(`cite_as`), where it was downloaded and when, and its `numbering:` notes.

**Never edit a file here.** Each is a Sefaria export exactly as downloaded (or a raw copy: a page, an OCR, a decoded PDF); a
correction goes in a plan's `note:`, not in the source. Errors found in a file
(e.g. Etz Chaim 49.2.1 reads "השמ"ל" for "החשמ"ל") are noted where they are quoted.

## The same texts as markdown: `md/`

`python scripts/source-export.py` writes every work as markdown under `sources/md/<work>/`, one file per gate
or parashah, each paragraph headed by its address (`**[49.5.1]**`), the Zohar with its printed pages marked
(`⟦דף רכ"ט ע"ב⟧`). These files are for reading, searching and linking; they are generated (`--check` reports
stale ones), so never edit them. A work that exists only as a scan or a web page is kept there as a
**transcription**, written by hand with front matter saying what it was read from, by whom, and whether a
person has proofread it (`md/torah-or/chayei-sarah-15c-17b.md`, from chabadlibrary.org;
`md/torah-or/tzemach-tzedek-biur-al-hahagaha.md`, from photographs). Page images stay in `sources/scans/`,
which is not in git.

**Works from hebrew.grimoar.cz** (the site Sefaria's Etz Chaim and Pri Etz Chaim came from)
are kept as the HTML page downloaded (`raw:` in `sources.yaml`, stored byte for byte:
`.gitattributes` marks it binary); `python scripts/grimoar-import.py` turns it into the JSON the
scripts read, addressed by the printed page the site marks (`27a.7` = דף כ"ז ע"א, seventh
paragraph). Their markdown is one file per work (`md: one-file`).

## Looking things up

    python scripts/source-lookup.py 'ע"ח שמ"ט פ"ה'           # a citation as our texts write it
    python scripts/source-lookup.py etz-chaim 39.11            # a Sefaria address
    python scripts/source-lookup.py --find 'גלות השכינה'       # a phrase, anywhere
    python scripts/source-lookup.py --gates etz-chaim          # the gates and their names
    python scripts/source-lookup.py --page zohar 2 229b        # a printed page of the Zohar (volume, page)

Addresses are Sefaria's: `gate.chapter.paragraph` (`49.5.1`), or the gate's name
for Pri Etz Chaim (`Gate of Prayer.7.3`). A paragraph is often a whole chapter.
`--find` ignores niqqud, quote marks and punctuation.

**Numbering.** The editions our texts cite (the Alter Rebbe's, the Shklov print)
number some gates, chapters and derushim differently from these files. The
quoted words decide where a citation points. `sources.yaml` lists every
difference found so far under each work's `numbering:`; add new ones there.

## Adding a work

Sefaria's export is public at `https://storage.googleapis.com/sefaria-export/`;
list a category with `?prefix=json/<Category>/&delimiter=/`. For a Hebrew text:

    curl -sS -o sources/<group>/<id>.he.json \
      "https://storage.googleapis.com/sefaria-export/json/<Category>/<Sub>/<Title>/Hebrew/merged.json"

Then add it to `sources.yaml` (title, file, `cite_as`, `gates`, `from`, `version`
with its license from the version file next to `merged.json`, `fetched`), and
check a known citation with `source-lookup.py`. Available from the same export:
שער הכוונות, שער הפסוקים, שער מאמרי רשב"י, שער המצוות and more under
`json/Kabbalah/Arizal and Chaim Vital/`; the Zohar under `json/Kabbalah/Zohar/`.
שער הגלגולים (here since 2026-11-09) is not the ספר הגלגולים our texts cite by
chapter: it is the other redaction of the same teachings, arranged in הקדמות
(address = הקדמה.paragraph), and the words the Alter Rebbe quotes from
"גלגולים פ"א" are not in it. Its teaching is, and a narration that explains
those citations quotes it from here: the souls' rise from the kelipot by
others' prayers, יחודים and mitzvot (13.1, 39.7), their עיבור in the מלכות
before they come down into a body (12.5, 12.7, 39.6). `sources.yaml` lists the
correspondences found.
