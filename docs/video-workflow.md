# Making a video: from the book to YouTube

The way the five videos of Rabbi Abraham Abulafia were made, in the order that works, with what went wrong on 2026-12-31 and what now prevents it. Ronnie: "this workflow is key, document it"; "prioritize deployment to YouTube. You wasted way too much time doing things over and over"; "publish everything as you get it"; "don't stop to show me". Read this first, then the skill `hold-the-listener`; the voice is `docs/narration-voice.md`, the pictures `animation/README.md`, the channel `docs/youtube-publishing.md`.

## The steps

| | step | how | done when |
|---|---|---|---|
| 1 | Choose the stretch and the one thing the listener waits for | from the book's own printed English; `way.md` in the video's folder | it can be said in a line |
| 2 | Write the narration | `<video folder>/<name>.md`: `A addr:` Abulafia, `R addr:` the Rambam, no mark = ours, `[picture: name \| what it shows]` … `[dark]` | `python scripts/check-listen.py <file>`: 0 errors |
| 3 | **Two readers at once**: a critic with the Hebrew open, a listener who hears it once | two agents; their tables `<name>.critic.md`, `<name>.listener.md` | every row answered |
| 4 | Enter both, **one round**; the critic looks once more at the changed lines only | | the text is **frozen**: no word changes after this |
| 5 | Pictures, from the library | `python scripts/animation.py find <words>`; new ones on `animation/parts.py`; `animation.py still <plan>` | every picture looked at in twelve moments, no `NOT DRAWN` |
| 6 | The plan | `booklets/narration/<name>.yaml`, copied from `the-life-of-the-soul-part-three.yaml`: voice, respellings, holds, `thumb:`, `search:`, `read:`, `verses:` | `build-narration.py <plan> --names` read once |
| 7 | **One build, in the background** | `python -u scripts/build-narration.py booklets/narration/<name>.yaml` (voice, then film, then thumbnail) | `video.mp4` |
| 8 | **One check** | loudness about -17; one frame of each picture on one sheet; the thumbnail; `youtube-publish.py publish --dry-run --extra <name>`, details under 5,000 bytes | looked at once |
| 9 | Up, public | `youtube-publish.py publish --extra <name>`, `sync`, `update <the sister videos>` | the record says `public: true` |
| 10 | The site, both ways | the video's name under `videos:` in `catalog/catalog.yaml`; `build-catalog.py`; commit; `bash scripts/deploy-site.sh` | the link is on the book's page |
| 11 | The library and the branch | `animation.py index --stills`; push; `main` brought up at Ronnie's word | `animation.py --check` |

**How long it takes** (4 processors, nothing else running): the voice about a third of the film's length; the drawing about two thirds of it. A film of an hour: an hour of machine time, and two if anything else runs beside it. While one is drawn, only writing is done.

## A pamphlet read word for word
Ronnie, 2026-12-31: "1 video per each of the English pamphlets on the Guide of the Perplexed ... word for word, same high standards, no getting stuck, no approvals". Steps 1 to 4 are replaced by a script; the words are the pamphlet's, read by its critics before it was printed.

1. `discourses/011-sodot-hamoreh/video/<name>.yaml`: `of:` the pamphlet. `python scripts/pamphlet-narration.py <that yaml>` writes the narration, the sources, and by themselves the pictures of its Hebrew words, sums and tables (`Words`, `Sums`, `Table` in `animation/parts.py`).
2. `LEFT` lines are places where Hebrew stands with no English beside it: `as:` pairs say them (`⟦Hebrew|caption⟧` before the word at which it comes). `gloss:` mends a caption.
3. The hand pictures: `pictures:` with `at:` / `to:` (words of the pamphlet), a `class:` of `video/hand.py`, or `again: [file, class, {old cue: new cue}, {label: label}]` for one of another video. 900 is a cue that never comes.
4. `check-listen.py` asks one thing of it: that it is the pamphlet, word for word (`mode: pamphlet`). Then from step 5 of the table above. `videos:` stands on the pamphlet's own doc in the catalog.
   Then `python scripts/check-word-for-word.py <narration.md> ...`: the same question by another road, which does not trust the script that made the narration. Every line it prints is read. (2027-01-01: three sums of the fourth pamphlet
   were lost under a hand picture and the voice said "sums 462"; the first check, made of the same script, passed it. It was seen only in the finished film.)
5. The next pamphlets (secrets 5 and 6 are in Hebrew only as yet) go the same way as soon as their English is there.

## What went wrong on 2026-12-31, and what holds it now

| what happened | what it cost | from now on |
|---|---|---|
| Narrations were read aloud three times: a new voice, then the old one again, then once more for a clock that was .4 s late | about two hours | The voice is settled (`am_michael`, .92, whole passages). The word times are tested against Whisper on **one** long passage before a whole reading (`--sample 1 --heard`), never after it |
| A build that was stopped left its four workers drawing the old version | everything else at half speed for half an hour | A stopped build takes its workers with it (`_die_with_parent`) |
| Every stopped build began drawing from the first minute | most of a film, twice | Finished parts are kept and used again as long as nothing they were made from changed |
| "Read the voice" was run as a `--sample` of all the chapters, and it drew the whole film too, beside the real build | a wrong report of an hour still to go; the film was ready and was used as it was | `--read` is the voice alone; all the chapters are never a sample; a second build of the same plan is refused; the hook counts a long sample as a recording |
| Two films and a third voice were run at once | none was finished sooner; all came late | One heavy job at a time, the one nearest to YouTube first |
| Words were still changed after the pictures were drawn; cues broke | redrawing, lookups, three rounds of readers for one film | The text is frozen at step 4. `animation.py still` finds a broken cue in a minute, before the build |
| Ronnie was told "drawing" for half an hour while the film was ready | had to ask | The files are looked at, not the job's last line; a job that ends in silence is looked at after its time |
| An evening's uploads used the day's 10,000 units of YouTube; the sixth waited for midnight Pacific (08:00 UTC) | a night | About five films a day. A heavy day is planned so; what is ready waits with `send_later` for 08:04 UTC |
| A speaker with no color stopped a film after half an hour of drawing | an hour | `faults()` draws three moments of every picture and a line of every speaker before the drawing starts |

Single doubtful words are not a reason to build again (Ronnie: "optimize for speed and execution over getting these three words correct").

## On YouTube
The record is `booklets/narration/youtube.yaml`. All are public, each with its picture thumbnail, the sources in its details, and a link both ways with the book's page.

## Where it stands, and what comes next
2026-12-31, evening.

| video | state |
|---|---|
| The Life of the Soul (37:40) | public, https://youtu.be/p8-htfEvkNU |
| Prophecy (23:46) | public, https://youtu.be/ds-KFBJY9lk |
| The Explicit Name (23:46) | public, https://youtu.be/j2mdPpnSPjk |
| The Life of the Soul: Part Two (43:06) | public, https://youtu.be/OXh_eDIKwyE |
| The Life of the Soul: Part Three (59:42, to the end of the book) | public, https://youtu.be/QdHi7D2-jYw |
| The Guide, secret 1: Image and Likeness (29:30) | public, https://youtu.be/71Fi-0fC92U |
| The Guide, secret 2: The Shared Name “Son” (46:34) | public, https://youtu.be/gK4g_cK1PD4 |
| The Guide, secret 3: The Throne (62:57) | public, https://youtu.be/0lSsGYnG0gI |
| The Guide, secret 4: Visiting and Remembering (1:44:31) | public, https://youtu.be/IdHAYcv4SxA |

The four pamphlets of the Guide that are in English are all up (2027-01-01), word for word. Secrets 5 and 6 are in Hebrew only: their English first (`discourses/011-sodot-hamoreh/kuntresim-en/notes/way.md`), then "A pamphlet read word for word" above.

**The Life of the Soul is finished** (Ronnie: "if the Life of the Soul is done, we can rest for now"). Not read in any video: five short chapters, 2, 7, 11, 22 and 23, about 3% of the book; told to Ronnie, who can ask for them.

**Next**, each for Ronnie to say:
1. The shorts for Instagram and TikTok: `docs/shorts-plan.md`, "Start here". Ronnie wanted this in a new session.
2. The next long video. Texts already in English in the repo: the pamphlets on the secrets of the Guide (`discourses/011-sodot-hamoreh/kuntresim-en/`), the booklet of חיי העולם הבא (`discourses/009-chochmat-hatzeruf/kitzur/`).
3. The subtitles by hand in YouTube Studio: each film's `.srt` is in its video folder.
