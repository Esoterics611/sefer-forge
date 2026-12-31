# The Life of the Soul, part one: the video (brief, 2026-12-31)

Ronnie: "let's make a youtube video from the first part of chayei hanefesh in english ... check how we did it before. I want it even better: include illustrations and text in the video, and put them in the right place, after making the
English text for narration perfect ... make sure the narration gets to the point and captures attention ... some of the illustrations are lame, maybe there are new ones, make them meaningful, if not it's not worth it." Length: 42 minutes.

## What fits, measured
The voice (`am_michael`, speed 0.95) was timed on two passages of this book: 167 and 170 words a minute, pauses in; the long read-along of פדה בשלום came to 156. Counted here at 163.
- **The author's introduction, the opening of part one and secret 1 (Image and Likeness), read whole as printed: 6,820 words, 41.8 minutes.** Alone they fill the video. (The introduction and all fourteen secrets of part one: about 5 hours 50. The whole book: about 11 hours 50.)
- But read whole it loses the listener: `check-listen.py` stops at 93 places in it, a third of it is explanation, and 3.9 minutes are the bare list of the thirty-six secrets.
- **Cut to what holds, the same 42 minutes take also the strongest part of secret 2**, the story of Cain, Abel and Seth, the serpent and its rider, and the son; and so the video has an end: "And you who cleave to the LORD are alive, all of you, today."
- To aim at: 6,680 words of narration at most, and a minute for the title, the end and the pictures left alone.

## The way through (proposed; Ronnie decides on it before the writing)
| minutes | what | from | its strongest line |
|---|---|---|---|
| ¾ | the opening | 1.17 | "I have seen the main thing forgotten and the lesser remembered" |
| 3½ | gold | 1.2 | "for I did not make gold my trust and did not call it my brother" |
| 3 | the one who said "He is not" | 1.16 | "a man who is alive today and tomorrow we will bury him" |
| 2½ | the fruit that holds the tree | 1.17 | "a fruit in act and a root in potential" |
| 2 | to reveal and to cover | 1.17 | "The two extremes are bad: to reveal what ought to be covered, and to cover what can be revealed" |
| 3 | the soul is a whole, the body a part | 3.2 | "the soul is a whole and not a part" |
| 3 | the serpent and Mount Sinai | 3.3 | "if it bites him it will not kill him, for he has taken from the tree of life" |
| 2 | three joinings | 3.3 | "once it is joined, never comes apart" |
| 4½ | the man in the water, the man in the mind | 3.3 | "the man engraved in a mirror is like a man, and without doubt is not a man" |
| 3½ | chashmal, and the lightning | 3.3, Guide 0.10 | "at times the truth flashes to us until we think it day" |
| 1½ | the true and the false | 3.4 | the life that is true, "grasped in what the intellect knows" |
| 2 | the one who weighs as much as all | 3.4 | "Moses weighs as much as all Israel" |
| 3½ | Cain, Abel and Seth | 4.5 | "neither of them is called 'son'; Seth alone" |
| 3 | the serpent and its rider | 4.5 | "And his Maker laughs and is glad at his work, for it is He who sent him" |
| 3½ | the son | 4.6 | "alive, all of you, today" |

Left out, for him to confirm: the list of the 36 secrets; how the book is divided and why chapters are skipped; the words on why the Rambam wrote; the three days; the passage on male and female in one man, with "women are light of mind" (3.2: it needs a
page to be understood rightly, and a video has none); most lines of ours that say where a verse stands. The addresses in the table are to be checked again on the sheet.

## Pictures: these, and only if each passes the mute test of the skill
The printed figures (the tree of fruits, the three columns of boxes, the wheel of the secrets) are diagrams for a page and are not used (Claude's choice, not Ronnie's; corrected by him the same day: the next video uses the book's diagrams, all but the lame ones). New ones, drawn by code, moving, light lines on the dark ground:
1. **The man in the water** (3.3): the letters אדם stand; under them their reflection; a ripple, and the reflection breaks, and the letters have not moved. (The front picture of the English pamphlet of secret 1 is its seed.)
2. **The lightning** (Guide 0.10): the screen goes quite dark; for a blink all is seen, bright as day; and dark again, "until we are back in a dark night". Twice, unevenly.
3. **חש · מל** (3.3; Guide 3.7.7): the word חשמל comes apart: חש runs, מל stops. An Englishman cannot hear this; he can see it.
4. **איננו** (1.16): the one word in the middle, a small light beside it. "He is not", said the man; the light goes out; the word is still there, and now it is said of him.
5. **The fruit** (1.17): a fruit opens; in it a whole tree; the eye goes in to one of its fruits, and in it a tree. No labels, no end.
6. **בנים אתם → מתנבאים** (4.6): the eight letters of "you are sons" move, and are "prophesying".
7. **The one and the many** (3.4): a balance: many small lights in one pan, one in the other; it stands level.

Seven are the most; three good ones are better than seven. A passage with no picture has its words, large, on the dark.

## The screen
As the read-along of פדה בשלום (`booklets/narration/he-redeemed-my-soul-in-peace.yaml`): every word on the screen as it is said, light on warm near-black, the text's own words gold, ours ivory; the Rambam's to be told apart from Abulafia's at a glance.
While a picture is up the words stand under it. Hebrew letters are shown, never read out as letters.

## The work, in order
1. Read: `CLAUDE.md`, `docs/guardrails.md`, the skill **`hold-the-listener`** whole, `prompts/narration-rules.md` ("Read-along videos"), `docs/youtube-publishing.md`; then the chapters: `../en/01-hakdamah.md`, `02`, `03`, `04` with the Hebrew beside them
   (`../he/`), and `../notes/found/` for 01-04. The task list, a task for each step here.
2. **The way through** to Ronnie: the table above as the reading leaves it, what goes out, the pictures in a line each. His word on it before the writing.
3. **The narration**, `part-1.md` here, chapter by chapter, in the form `scripts/check-listen.py` reads. The author's words put for the ear from the Hebrew at their address: what they say is not changed. After every three chapters: read back, check, a line to him.
4. **Two outside readings**: one hears it (`part-1.listener.md`, skill step 5); one holds every line A and R to its Hebrew (`part-1.critic.md`, `prompts/critic-reading.md`). Every row answered.
5. **Names and terms** (`--names`, `booklets/narration/say-en.yaml`): Shechinah, Kohelet, chashmal, Samael, Seth and the rest, each heard.
6. **A sample to Ronnie: the first two minutes, finished**, voice, words and one moving picture, and the narration whole to read. His word before the rest.
7. **The builder**: `scripts/build-narration.py` learns a plan with `script:` (this file), its voices' colours and its pictures (each a small module that draws its frames; at least 24 frames a second while it moves). Its checks and a planted error with it.
8. Each picture shown to him; then the recording, the video, the captions, the chapters, the title card.
9. **Watched whole**, with the sound, before it goes to him: is every picture on its word, every word on the screen while it is said, is there a stretch where one would leave.
10. To him: `video.mp4`, the thumbnail, the captions, the description. Then, asked once in plain words: YouTube (private first, as the rules say). Nothing is published without his own words.
