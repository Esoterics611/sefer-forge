# Narration rules: the Shivchei HaBesht videos

Applies when Claude makes a narrated video from the booklet stories: a plan
in `booklets/narration/<name>.yaml`, built by `scripts/build-narration.py`
into `output/narration/<name>/` (procedure: skill `narrate-video`). Settled
with the user on 2026-10-29 and 30; a change the user asks for is written here.

**The goal (2026-10-30): every story narrated**, in English, then French.
The first five English episodes were chosen by hand. From there on the
episodes follow the themed booklets (`booklets/booklets.yaml`), in order:
- **One episode per booklet**, with its stories that are not MATURE and
  not yet narrated, in the booklet's order.
- **Title:** the booklet's English title, shortened where it would not
  fit on one line.
- **Length:** a booklet over about 3,100 words splits into parts ("…, Part
  One"); one under about 1,000 words joins a neighbouring booklet of a like
  theme, or stands alone when neither neighbour shares its theme (Fit and
  Unfit, 5 minutes).
- **Coverage:** the table at the end shows which booklets are done.

**Since 2026-12-31 every new narration goes through the skill `hold-the-listener` before it is recorded** (Ronnie: "gets to the point and captures attention ... not academic, complete"). The booklet stories
are read as they stand in the booklet and hold a listener by themselves; what is written or cut for the ear is not left as it was written for the page.

## An episode

- Two to four stories that belong together: a stretch of his life (birth and
  youth, the hidden years, his passing) or a theme (the Days of Awe,
  journeys). 7–15 minutes: 1,300–2,600 words read, at about 175 a minute.
- Read in English or French by the free Kokoro voice, in Hebrew by a Google
  Cloud voice kept inside its free allowance (Voice, below).
- The video is one picture for the whole reading: the plain title card
  (series line, the episode's title, "Retold in Modern English"; below, The
  picture and the thumbnail). The subtitles go up beside it as `narration.srt`, not burned in. No music.

## Choosing the stories

- A story that holds a listener: one clear event, a few people, a turn at
  the end. Long teachings and lists of names are for the booklets.
- Never a story flagged MATURE in the booklet text (`<!-- MATURE: ... -->`).
- A story goes in one episode only. The table at the end lists every story
  narrated; check it first, and add each new episode to it.
- Order: the strongest story first or last. The book's order can change when
  one story refers back to another (161 recalls the ark in 17, so 17 first);
  say why in the plan.
- The episode's title is its central story's title, shortened if needed
  ("The Locked Gate"), or for a booklet episode the booklet's title.
- Words that open a story by pointing back to the one before it are made to
  stand alone (Edits, below): "Another time", "I also heard", "that preacher".

## What is read

- The `intro:`, which is the series line only: "In Praise of the Baal Shem
  Tov, retold in modern English." **No list of the stories (no contents), no
  glossary.**
- Each story's title, then its paragraphs. Not the `**Summary:**` paragraph,
  not the book's closing line.
- The `outro:`: "Here end these stories from In Praise of the Baal Shem Tov."

## Cuts (`cut:`)

Leave out a whole paragraph only when it stops the story for a listener:
- a printer's note,
- a second version ("in the manuscripts it is written like this", "some tell
  it like this"),
- a long explanation of a verse or a saying,
- an afterword once the story has ended (the anger with the guests after the
  gate opened, in 17).

Never cut to shorten or to soften. Comment each cut in the plan, and tell the
user what was cut.

## Brackets (`drop:` and `edits:`)

- **A bracket that explains** a word, a name, a phrase or a reference (the
  booklet's glossing) **is dropped**, with the space before it. Examples:
  "(the king's chief adviser)", "(Elisha ben Abuyah)", "(for his sermons)",
  "(that he was ready to die in his place)", "(what is called in Yiddish
  *hinerplet*)", "(Morocco)". List it under the story's `drop:` by its
  opening words, bracket included (`"(a punishment in which the soul"`): the
  build removes it to its closing bracket.
- **A narrator's note inside someone else's quoted words is dropped too**:
  which festival it was, which wording was said. Read aloud, it would sound
  like the speaker's own words ("(Rabbi Falk was not sure whether…)" inside
  the Baal Shem Tov's speech in 20; "(I do not know whether it was the first
  day of Passover…)" inside the Maggid's in 15).
- **A bracket that names who or where** is folded into the sentence:
  "the rabbi (of Nemirov)" → "the rabbi of Nemirov"; "I heard from him (from
  Rabbi Pinchas)" → "I heard from Rabbi Pinchas".
- **Any other bracket is part of the telling** (the narrator's aside, a
  detail, someone else's report). It loses its brackets and becomes a
  sentence or a clause:
  - "(I heard that he slept only two hours)" → "; I heard that he slept only two hours."
  - "(whose name I have forgotten)" → ", whose name I have forgotten,"
- **Words that point into the book** are made to stand alone:
  - "I also heard from him (from Rabbi Falk)" → "I heard from Rabbi Falk"
  - "as is explained above in the story of Yom Kippur" → "as is told in the story of Yom Kippur"
  - "Rabbi Pesach also told me" → "Rabbi Pesach told me"
- **Nothing is added.** No explanation of Claude's own: an early "many
  kilometers off" after "parsahs" was taken out at the user's word.
- The build stops on any bracket left in what is read, and on a `cut` or an
  `edit` that no longer matches the story exactly once.

## How names are said (`say:`)

- `booklets/narration/say-en.yaml` (and `say-fr.yaml`) is shared by every
  plan in that language. Before recording, run `<plan> --names`: it prints
  every capitalised word as the voice will say it. Respell what comes out
  wrong, checking the respelling with
  `python scripts/build-narration.py --say Gershon Ghershon` (French:
  `--say --lang fr …`), and add it the first time a story uses the word. A
  lowercase entry (tzaddik) also covers the capitalised word (Tzaddik), but
  not the other way round. A plan's own `say:` is for a one-off.
- Check the glossary too (`booklets/glossary-en.yaml`, and the italic words
  in the stories): `--names` only lists capitalised words.
- English traps found so far:
  - "ch" reads as in "church": Chana, Nachman and Pinchas are respelled with h.
  - G before e or i reads as j: Gershon, Gedaliah and Gemara are respelled with "Gh".
  - "Tzvi" is spelled out letter by letter.
  - "Mishnah" loses its "sh".
  - "kh" comes out as plain k.
  - Many names starting with two consonants are spelled out letter by letter:
    Chmielnik, Shmeril, Sde, Tluste, Shmuel, Shneur.
  - Listen for English words a name sounds like (Bitchov → Bee-chov).
- French: the build reads `'h` (Na'hman, Pessa'h, 'hazan, the Hebrew ח) as the
  French r, the nearest sound, but leaves the elisions l'h d'h t'h m'h n'h
  j'h s'h c'h (l'homme, d'habitude, aujourd'hui) alone. `--names` marks a word
  that espeak reads as English (Falk, Kolomea); respell it the French way
  (Falque). Silent final letters need respelling too: Chabbat → Chabbate,
  Kamenets → Kaménètse, Eliézer → Eliézère, Souccot → Souccote.
  - A Hebrew or Yiddish -an, -on, -in or -en- becomes a French nasal vowel
    (Guershon like *garçon*, Na'hman, Mendel): Guershone, Na'hmane, Mèndel.
  - A final -ach or -ech is read k ('Houmach, 'Hodech): 'Houmache, 'Hodèche.
  - Chn and chr are read kn and kr (Chnéour, Achré): Chenéour, Acheré.
  - Ei and eï are read è (Leib, Meïr, Neïla): Leïb, Méïr, Néïla.
- The English voice says "Tov" as "tahv". The user does not like it, but
  accepted it until there is a better voice (`docs/backlog.md`). The French
  voice says it right.

## Voice

English: `am_michael` (an American man), speed 1.0, in every episode so
far. To change it, give the user samples first:
`--sample am_michael,am_fenrir,bm_george,bm_fable,af_heart`.
French: `ff_siwis` (a woman), Kokoro's only French voice, with the French
titles (series and subtitle from `booklets.yaml`). Every English episode has a French one, with
the same stories, cuts and dropped brackets, written from the English plan by
`scripts/narration-french-plan.py` and finished by hand. Its title is the
booklet's French title, made to fit on one line: "…, partie 1" rather than
"première partie", and shorter wording where that is not enough ("Des fils
aux couples sans enfants").

Hebrew: Google Cloud Text-to-Speech, Chirp 3 HD (`he-IL-Chirp3-HD-Charon`, a
man, until the user picks another from samples), read from the Hebrew booklet
text (`shivchei-habesht-simple.md`). Chosen 2026-11-02, at no cost: Kokoro has
no Hebrew; the free Edge voices are not licensed for published videos; the
open Phonikud voices are non-commercial only. Chirp 3 HD is free up to 1
million characters a month, the whole Hebrew book is about 626,000: the build
counts each month in `booklets/narration/tts-usage.yaml` and refuses an
episode past 900,000 (`TTS_MONTHLY_LIMIT`). Needs `GOOGLE_TTS_API_KEY`
(docs/youtube-publishing.md, setup 7).
- Every English episode has a Hebrew one, the same stories, cuts and brackets,
  written from the English plan by `scripts/narration-french-plan.py <english
  plan> <name> "<כותרת>" --lang he` (names transliterated, `hayeled-shelo-pachad`).
  The Hebrew text has glosses of Yiddish words the English leaves out
  (`(שפענער)`, `(סטיוול)`): drop them, or keep a gloss the listener needs as
  part of the sentence (`מארדער, סוג של חיית פרווה`). A plan with a `# TODO`
  left does not build; `--script` stops on any bracket left.
- Titles: the booklet's Hebrew title, "…, חלק א / ב" for parts.
- `booklets/narration/say-he.yaml` says the abbreviations (ה' → השם, ר' →
  רבי, חז״ל); the subtitles keep the written form.
- The title card is set in Frank Ruhl Libre (`templates/fonts`, OFL).

## Episodes of shiurim in English

Besides the booklet stories, an episode can read Ronnie's shiurim in English:
a plan with `parts:` (English renderings beside the Hebrew), its own
`series:`, `subtitle:`, `about:`, `tags:`, `hashtags:`, and `approved:`
once Ronnie has read the English and heard the pronunciation samples. The
procedure and its tracking: `prompts/render-english.md`,
`python scripts/narration-status.py`. The Hebrew terms these shiurim use are
in `say-en.yaml`, "Chassidus and Kabbalah".

## Read-along videos of a ביאור

Asked for 2026-11-20 (פדה בשלום in English): a written explanation read whole,
long, **every word on the screen as it is read**, light letters on a dark
ground, to read along and to fall asleep by. A plan with `biur:` (a built
`biur.md`) and `read:` (the stretches read, from one heading to another; a
stretch's `chapter:` names it, else each `###` in it is a chapter). Once Ronnie
asks for the video, the ביאור is deployed (CLAUDE.md): no byline, nothing of how
it was made.
- **What is read:** the prose of the stretches named; not tables, not a
  summary of chapters that are then read whole, not the back page. Each
  footnote is read after its paragraph, shown as a NOTE. Citations in
  brackets ("(Psalms 92:10)") are left out of voice and screen alike; a
  quotation inside one stays. Nothing is added.
- **The screen** (burned in, `readalong.ass`, EB Garamond): ground (26, 23,
  20), a warm near-black; the explanation in ivory (226, 218, 202); the words
  of the text itself (bold in the print) in a soft gold (226, 196, 138); a note
  in a dimmer italic (172, 163, 148) under a small NOTE; the section read
  named small at the top. A cue at most three lines, faded in and out, up until
  the next comes. The title card in the same colours for the opening words
  and as the thumbnail. `narration.srt` goes up beside it as captions.
- **The voice** a little slower (`speed: 0.95`). A long sentence is said in
  parts at its `;` and `:`, each part a cue or more, so the words on the
  screen keep with the voice.
- `--preview <seconds>` makes one still of the screen without the video.

## A narration written for the ear

Asked for 2026-12-31 (חיי הנפש in English): not a book read aloud but a text cut and put for a listener (skill `hold-the-listener`), every word
lit as it is said, and many moving pictures, the book's own diagrams among them (the skill, "Pictures"). The model: `booklets/narration/the-life-of-the-soul.yaml`, its folder
`discourses/012-chayei-hanefesh/video/`.
- **The plan** has `script:` (the narration, in the form `scripts/check-listen.py` reads), `pictures:` (a folder), `speakers:`, `gaps:` (the silences),
  `holds:` (how long a picture stands before the words and alone after them), `say:`. Built by `scripts/narration_ear.py`, called by `build-narration.py`.
- `--sample 1,5` these chapters only → `sample.mp4`; `--sample 5 --clip` each moving picture of them by itself, with its words; `--preview 12,40` stills;
  `--names`; `--heard` the times against Whisper. The whole is recorded only when the listening check is clean (the hook).
- **The time of every word** comes from the voice: the timed export of the Kokoro model gives a length to each sound. The first word of a
  sentence begins with its sound (measured on 72 sentences); Whisper opens most words about a fifth of a second sooner, in the silence before them. A word is dim before it is said and full from then on.
- **The screen**: the ground of the read-along; the text gold, the Rambam a pale blue, ours ivory; the speaker's name small below, the chapter's above (not
  over a picture). Up to four lines; the shorter the words, the larger. Under a picture two lines.
- **The voice**: Qwen3-TTS, every passage read whole (`reader:` in the plan; `docs/narration-voice.md`; Ronnie, 2026-12-31: the first video was "a bit choppy").
- **The sources** stand in the video's details, chapter by chapter, with the printed pages (`scripts/narration_sources.py`, from the address of each line; the verses are the plan's `verses:`; Ronnie, 2026-12-31).
- **The opening**: the title card, silent, three seconds, there from the first frame of all (Ronnie, 2026-12-31: "nothing fancy but it should have the title"): the
  title and the author's name in the colours of the text, בס״ד above. Then the strongest line, with nothing else before it. The card returns after the last words, so that the
  end is heard as the end, and it is the thumbnail.
- **A picture** is a module with `Picture(film, said, length)` and `draw(canvas, t)`; `said.at("the words")` is when they are spoken, so each movement stands on
  its word, and a word that is changed in the text stops the build. Light on the dark ground; Hebrew letters first; nothing lights up more than twice in a second.
- **What the builder refuses** (`faults()`; planted errors: `python scripts/plant-errors.py films`): a word said and not on the screen, screens over one another,
  words in the middle of a picture, a picture that is missing, ends too soon or stands on words nobody says, a line that goes before its last word has stood. (That last was in the first whole drawing in
  85 places, unseen in every clip looked at: the line went as its last word ended, with half a second of silence after it. **One frame of every screen, taken as its last word ends, shows it at once.**)
- **The way it was written**: words from the Hebrew at their address; two listeners who did not write it, one after the other (the second hears the rewritten
  text); a critic with the Hebrew open, who reads again only what changed. On חיי הנפש: 37 and 25 places where a listener left, 64 findings of the critic, 26 of them of meaning, most in
  the lines that had been rewritten to please the ear. **After a change for the ear, the critic; after a change for the critic, the ear.**
- The pace is measured, not guessed: `wpm:` in the narration's front matter.

## The picture and the thumbnail

- **One plain title card, the same for every episode**, as the picture shown
  for the whole video (`frame.png`) and as its thumbnail (`thumbnail.jpg`):
  - warm off-white paper (239, 232, 218), the title in dark brown ink
    (47, 42, 36), the rest in a muted bronze (128, 100, 62);
  - בס"ד top right; the series in spaced capitals over a short rule; the
    title in large EB Garamond SemiBold, one line or two even lines; the
    series' subtitle in italic;
  - no drawing, no border, no gradient, nothing that moves.
- **Why these colours** (the user asked for something easy on the eyes,
  clear and not distracting): dark letters on a light ground read best;
  neither pure black nor pure white, which glare; light letters on a dark
  ground blur for many eyes. The title is 11.7:1 against the paper, the
  bronze 4.5:1. Chosen 2026-11-02 over a soft slate and a pale sage.
- Made by every build (`title_card()` in `scripts/build-narration.py`);
  `--frame` or `--thumbnail` makes it alone, `--video` remakes the video
  from the reading made. Look at it before publishing: the title readable at
  a glance, בס"ד reading right to left.
- `youtube-publish.py` uploads the thumbnail with each video; `update
  <name>` puts it on a video already up. A video's own picture cannot be
  changed after the upload.
- The plans' `image:` drawings (`booklets/narration/images/`) are no longer
  used.

## Before handing over

- `--script`, then read `script.txt` whole: each story starts and ends where
  it should, and no aside or gloss is left.
- After the build:
  - The last subtitle cue ends with the audio.
  - `chapters.txt` starts at 0:00, with every chapter at least 10 seconds.
  - The audio is levelled (mean volume about −18 dB, peak below −1 dB, by ffmpeg's volumedetect).
  - `frame.png` (the title card) has been looked at.
- Hand over `video.mp4`, `thumbnail.jpg`, `narration.srt` and `chapters.txt`.
  In a cloud session, send them as files: `output/` is not in git, so they
  are gone when the session ends. Each one rebuilds with one command.

## Episodes made

English, `lang: en`, in the order they were made: the first five chosen by hand, then the
booklets in order (192 stories, every one not flagged MATURE). Length: of the video, filled in
once it is built.

| Plan | Stories | Length | Picture |
|---|---|---|---|
| `the-boy-who-was-not-afraid` | 1, 12, 70, 33 | 14:29 | a moonlit forest, the boy with his stick on the path |
| `the-locked-gate` | 17, 161, 179 | 10:37 | the gate in the heavens, locked, with the prayers rising |
| `the-frog-in-the-wilderness` | 10, 11, 3 | 7:24 | the great frog in the wilderness at dusk, before the lone figure |
| `the-speech-of-the-birds` | 101, 26, 197 | 10:08 | a wagon on a road at dawn, birds rising over the fields |
| `the-passing-of-the-baal-shem-tov` | 207, 210 | 10:27 | a candle burning down at dawn, its flame rising blue toward an open window |
| `the-authors-introduction` | 0 | 6:27 | an open book on a lectern by lamplight, a quill in the inkwell |
| `the-hidden-years-and-the-revelation` | 4, 5, 9 | 12:17 | the rock like a small house on the mountain across the river Prut, at dawn, a lone figure on the way |
| `rabbi-gershon-of-kitov` | 7, 20, 66, 79, 111 | 12:11 | a wooden synagogue at dusk, the souls coming to it like a great flock of lights |
| `the-land-of-israel-and-the-way-there` | 28, 29, 30, 92, 93, 155, 191, 202 | 17:14 | a sailing ship at dusk off the coast of the Land of Israel, a walled city on the hills |
| `in-prayer` | 15, 16, 76, 95, 147 | 12:02 | a man wrapped in his prayer shawl, seen from behind, before the holy ark, its lamps and the light |
| `his-ways-and-customs` | 53, 63, 68, 134, 149, 156, 164, 169 | 7:35 | a pipe and a cup of wine on a table by the window, the Sabbath candles lit |
| `the-rabbi-of-polonne` | 21, 22, 23, 65, 103, 104, 150, 162, 166, 167 | 17:07 | the Rabbi of Polonne's study by night, a letter with its seal on the table, rain at the window |
| `the-mokhiach-of-polonne-part-one` | 84, 85, 96 | 14:56 | the great synagogue of Lvov, the preacher in borrowed silk at its door |
| `the-mokhiach-of-polonne-part-two` | 123, 125, 160 | 6:43 | the house in Kitov at night, the jester's dark shape at the window, one candle |
| `the-maggid-of-mezritch` | 34, 45, 47, 130, 200 | 14:47 | a night of thunder and lightning over a small house, one window lit |
| `the-maggids-household-and-disciples` | 40, 41, 42, 43, 46, 109 | 17:56 | a sukkah at night, its lamp lit, the stars through its roof of branches |
| `rabbi-nachman-of-horodenka` | 73, 74, 75, 91, 94, 102, 131, 186 | 9:35 | a study house on the water at dawn, the mikveh beside it, one window lit |
| `rabbi-yitzchak-of-drohobych` | 36, 37, 57, 58, 59 | 10:12 | a pair of tefillin and their open box on a table, a thaler beside them, lamplight |
| `tzaddikim-of-his-generation-part-one` | 24, 25, 35 | 9:54 | the schoolchildren's psalms rising over Nemirov by night, the Tatars' fires far off on the plain |
| `tzaddikim-of-his-generation-part-two` | 61, 78, 116, 135, 144, 145 | 10:04 | a wagon stopped on a dark road on Friday night, the stars, the first Sabbath candles in a far window |
| `opponents-and-testers` | 48, 87, 99, 188, 189, 190 | 17:09 | two wagons facing each other in a forest clearing, the robbers' shadows fleeing among the trees |
| `opponents-who-drew-close-part-one` | 13, 14, 112 | 10:58 | a splendid palace in a dream, its windows lit, a man looking in from the dark |
| `opponents-who-drew-close-part-two` | 113, 114, 115, 185, 203 | 8:15 | an open Gemara in the moonlight at a window, the night outside |
| `seeing-from-afar` | 18, 19, 38, 89, 118, 128, 129, 141, 143 | 11:13 | a man on a hilltop at dusk looking out over a wide plain, a covered wagon on the road far below, a town on the horizon |
| `wonders-on-the-road` | 8, 142, 148, 177, 178, 180 | 10:54 | a wagon on a snowy road under the moon, a long pipe stem trailing smoke from it |
| `leaseholders-and-noblemen-part-one` | 67, 110, 159 | 7:29 | a nobleman's castle on a hill above a village, its tower lit, a river below |
| `leaseholders-and-noblemen-part-two` | 172, 173 | 12:39 | a covered wagon under a low gateway, the lintel lifted above its hood, a lamp in the yard |
| `charity-and-money` | 86, 120, 121, 122, 138 | 9:23 | an empty purse and a last gold coin on a table by a candle, the door open to the night |
| `simple-jews-and-hidden-tzaddikim` | 51, 52, 126, 163, 194, 196 | 7:46 | a craftsman's small house at dawn, wool stockings drying on a line, the synagogue beyond |
| `fit-and-unfit` | 39, 100, 108, 139, 140, 151 | 5:35 | a shochet's long knife on its cloth by a whetstone, a turnip set aside at the end of the table, lamplight |
| `healings-part-one` | 31, 56, 69 | 9:11 | a sickroom at night, a bed by the window, a small bottle of medicine and a candle on the sill |
| `healings-part-two` | 80, 82, 83, 117, 192, 205 | 11:13 | a tavern in a snowstorm at night, its door shut fast, a rider coming through the snow |
| `sons-for-the-childless-part-one` | 71, 165, 182, 183 | 8:21 | a cradle by the window at dawn, a pair of small shoes beside it |
| `sons-for-the-childless-part-two` | 184, 204 | 10:48 | a small house alone in a dark forest, candles burning in its window, a loaded wagon on the road |
| `demons-sorcerers-and-harmful-spirits` | 6, 62, 88, 119, 124, 157, 158 | 9:59 | a dark spirit rolling like a whirlwind out of a tollkeeper's house at night, amulets on the table inside |
| `false-accusations-and-dangers` | 32, 97, 133, 136, 154, 171 | 13:21 | a ford across a wide river at sunset, people crossing with their bundles before the Sabbath |
| `the-garden-of-eden-and-gehinnom` | 54, 55, 64, 127, 152, 153, 168, 176 | 16:00 | a pillar of fire standing over a grave in a cemetery at night, the road passing by |
| `sin-repentance-and-reincarnation` | 193, 49, 72, 175, 201, 209 | 11:26 | a dog swimming in a dark river at dusk, a fisherman's boat with its net, the far bank |
| `his-last-days` | 77, 90, 105, 106, 107 | 4:09 | a bell on a string in a quiet house at dusk, the string running out through the door to a small house |

French, `lang: fr` (the English episode's stories and drawing), in the English table's order:

| Plan | Stories | Length | As |
|---|---|---|---|
| `le-garcon-qui-n-avait-pas-peur` | 1, 12, 70, 33 | 12:57 | the-boy-who-was-not-afraid |
| `la-porte-verrouillee` | 17, 161, 179 | 9:33 | the-locked-gate |
| `la-grenouille-dans-le-desert` | 10, 11, 3 | 6:37 | the-frog-in-the-wilderness |
| `le-langage-des-oiseaux` | 101, 26, 197 | 9:07 | the-speech-of-the-birds |
| `la-mort-du-baal-chem-tov` | 207, 210 | 9:11 | the-passing-of-the-baal-shem-tov |
| `l-introduction-de-l-auteur` | 0 | 5:35 | the-authors-introduction |
| `les-annees-cachees-et-la-revelation` | 4, 5, 9 | 10:59 | the-hidden-years-and-the-revelation |
| `rabbi-guershon-de-kitov` | 7, 20, 66, 79, 111 | 11:02 | rabbi-gershon-of-kitov |
| `la-terre-d-israel-et-le-chemin-qui-y-mene` | 28, 29, 30, 92, 93, 155, 191, 202 | 15:13 | the-land-of-israel-and-the-way-there |
| `dans-la-priere` | 15, 16, 76, 95, 147 | 10:45 | in-prayer |
| `ses-vertus-et-ses-coutumes` | 53, 63, 68, 134, 149, 156, 164, 169 | 6:44 | his-ways-and-customs |
| `le-rav-de-polonne` | 21, 22, 23, 65, 103, 104, 150, 162, 166, 167 | 15:19 | the-rabbi-of-polonne |
| `le-mokhiah-de-polonne-premiere-partie` | 84, 85, 96 | 13:07 | the-mokhiach-of-polonne-part-one |
| `le-mokhiah-de-polonne-deuxieme-partie` | 123, 125, 160 | 5:56 | the-mokhiach-of-polonne-part-two |
| `le-maguid-de-mezritch` | 34, 45, 47, 130, 200 | 13:12 | the-maggid-of-mezritch |
| `la-maison-du-maguid-et-ses-disciples` | 40, 41, 42, 43, 46, 109 | 16:05 | the-maggids-household-and-disciples |
| `rabbi-nahman-de-horodenka` | 73, 74, 75, 91, 94, 102, 131, 186 | 8:34 | rabbi-nachman-of-horodenka |
| `rabbi-itshak-de-drohobytch` | 36, 37, 57, 58, 59 | 9:11 | rabbi-yitzchak-of-drohobych |
| `les-tsaddikim-de-sa-generation-premiere-partie` | 24, 25, 35 | 8:42 | tzaddikim-of-his-generation-part-one |
| `les-tsaddikim-de-sa-generation-deuxieme-partie` | 61, 78, 116, 135, 144, 145 | 8:48 | tzaddikim-of-his-generation-part-two |
| `opposants-et-examinateurs` | 48, 87, 99, 188, 189, 190 | 15:29 | opponents-and-testers |
| `des-opposants-qui-se-sont-rapproches-premiere-partie` | 13, 14, 112 | 10:00 | opponents-who-drew-close-part-one |
| `des-opposants-qui-se-sont-rapproches-deuxieme-partie` | 113, 114, 115, 185, 203 | 7:16 | opponents-who-drew-close-part-two |
| `voir-de-loin` | 18, 19, 38, 89, 118, 128, 129, 141, 143 | 10:01 | seeing-from-afar |
| `prodiges-en-chemin` | 8, 142, 148, 177, 178, 180 | 9:51 | wonders-on-the-road |
| `fermiers-et-seigneurs-premiere-partie` | 67, 110, 159 | 6:40 | leaseholders-and-noblemen-part-one |
| `fermiers-et-seigneurs-deuxieme-partie` | 172, 173 | 11:23 | leaseholders-and-noblemen-part-two |
| `charite-et-argent` | 86, 120, 121, 122, 138 | 8:37 | charity-and-money |
| `juifs-simples-et-tsaddikim-caches` | 51, 52, 126, 163, 194, 196 | 7:06 | simple-jews-and-hidden-tzaddikim |
| `valide-et-invalide` | 39, 100, 108, 139, 140, 151 | 4:59 | fit-and-unfit |
| `guerisons-premiere-partie` | 31, 56, 69 | 8:25 | healings-part-one |
| `guerisons-deuxieme-partie` | 80, 82, 83, 117, 192, 205 | 10:09 | healings-part-two |
| `des-fils-pour-les-sans-enfants-premiere-partie` | 71, 165, 182, 183 | 7:31 | sons-for-the-childless-part-one |
| `des-fils-pour-les-sans-enfants-deuxieme-partie` | 184, 204 | 9:48 | sons-for-the-childless-part-two |
| `demons-sorciers-et-esprits-malfaisants` | 6, 62, 88, 119, 124, 157, 158 | 9:02 | demons-sorcerers-and-harmful-spirits |
| `fausses-accusations-et-dangers` | 32, 97, 133, 136, 154, 171 | 11:56 | false-accusations-and-dangers |
| `le-jardin-d-eden-et-la-gehenne` | 54, 55, 64, 127, 152, 153, 168, 176 | 14:18 | the-garden-of-eden-and-gehinnom |
| `faute-repentir-et-reincarnation` | 193, 49, 72, 175, 201, 209 | 10:26 | sin-repentance-and-reincarnation |
| `ses-derniers-jours` | 77, 90, 105, 106, 107 | 3:47 | his-last-days |

Read-along videos of a ביאור (Read-along videos, above):

| Plan | Reads | Length |
|---|---|---|
| `he-redeemed-my-soul-in-peace` | `discourses/006-padah-beshalom/biur-en/biur.md`: Introduction, sections 1–43, Summary (45 chapters, 38 notes) | 2:25:24 |

Ideas for the next episodes are in `docs/backlog.md`.
