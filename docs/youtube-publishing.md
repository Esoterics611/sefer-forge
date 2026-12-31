# Publishing the narration videos to YouTube

The narrated episodes (skill `narrate-video`, `prompts/narration-rules.md`) go
up on the user's YouTube channel through `scripts/youtube-publish.py`: six a
day, private, one English episode then one French, each language in the
order of the rules' tables. The record lists every video not yet up under
the day it is planned for (`# planned for <date>`), so a session knows what
to upload; a missed day moves the plan on. The record of what is up, and of what goes up next, is
`booklets/narration/youtube.yaml`. A session picks up from it, so it is
committed and merged into `main` after every publishing session.

Settled with the user on 2026-10-30: English and French alternating; private for now (they make videos public
by hand in YouTube Studio), six a day, every new episode published as part of
making it. The workflow grows in small steps; upgrades are at the end.

## One-time setup (the user, about 15 minutes)

The channel's Google account is the one the user signs in to Claude with.

1. **Google Cloud project.** At console.cloud.google.com, signed in with that
   account, make a new project, e.g. `sefer-forge`.
2. **The APIs.** APIs & Services → Library → "YouTube Data API v3" → Enable,
   (and "Google Drive API", for the Drive copies once they have a sign-in of
   their own).
3. **Consent screen.** Google Auth Platform (OAuth consent screen):
   - user type External, an app name, your email;
   - Audience → Test users: add the channel's Gmail address;
   - leave it in Testing.
4. **The client.** Credentials → Create credentials → OAuth client ID.
   Choose the application type **TVs and Limited Input devices**: it signs in
   with a code typed on a phone, so it works from a cloud session. Keep the
   Client ID and Client secret it shows.
5. **Give them to Claude.** In the Claude cloud environment's settings (the
   environment menu in the session's title bar → Edit), add them under
   Network secrets (or as environment variables) as `YOUTUBE_CLIENT_ID` and
   `YOUTUBE_CLIENT_SECRET`. Never paste them into a chat. A new session
   picks them up.
6. **Home page and privacy policy** (asked for by the consent screen's
   Branding page, and needed to publish the app out of Testing):
   `site/` holds them, served by GitHub Pages from the repo
   Esoterics611/Esoterics611.github.io at https://esoterics611.github.io/
   (`privacy.html`, `terms.html`). After a change to `site/`, run
   `bash scripts/deploy-site.sh`. Authorized domain: `esoterics611.github.io`,
   verified in Search Console as the URL prefix `https://esoterics611.github.io/`
   by the tag in `site/index.html`. The old `/sefer-forge/` addresses (the
   `gh-pages` branch here) redirect to it.
7. **The Hebrew voice** (Google Cloud Text-to-Speech, free within its monthly
   allowance; `prompts/narration-rules.md`, Voice):
   - in the sefer-forge project, APIs & Services → Library → "Cloud
     Text-to-Speech API" → Enable;
   - Billing: Google asks for a billing account (a card) even for the free
     allowance. Set a budget alert at $1 (Billing → Budgets & alerts). The
     build stops at 900,000 characters a month, below the 1,000,000 free;
   - Credentials → Create credentials → API key → Edit API key → API
     restrictions: "Cloud Text-to-Speech API" only;
   - add it to the environment's secrets as `GOOGLE_TTS_API_KEY` (never in
     a chat). A new session picks it up.
   Until then the Hebrew episodes stay in the queue and each day's run skips
   them for the next videos.

8. **A sign-in that lasts** (recommended; without it every new session, and
   the daily run once its machine is recycled, needs a new code). On your
   own computer, once:
   - Google Auth Platform → Audience → **Publish app** (In production). An
     app in Testing has its sign-ins expire after 7 days. Your own unverified
     app is fine: Google warns at sign-in, and you continue.
   - Credentials → Create credentials → OAuth client ID → application type
     **Desktop app** → Create → **Download JSON**.
   - Enable "Google Drive API" too (APIs & Services → Library) if the Drive
     copies are wanted.
   - Run `python scripts/youtube-signin-local.py client_secret_XXXX.json`
     (Python 3.8 or newer, nothing to install; take the file from the repo if
     there is no clone). It opens Google's sign-in in the browser, asks for
     YouTube, the subtitles permission (`youtube.force-ssl`) and Drive
     (`drive.file`; `--youtube-only` leaves those two out), names the channel
     it reached, and prints three lines.
   - Put the three lines in the environment's settings under Environment
     variables, in place of the old `YOUTUBE_CLIENT_ID` and
     `YOUTUBE_CLIENT_SECRET` (the Desktop client replaces the TV one):
     `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`.
     Never in a chat. A new session picks them up and signs itself in;
     `auth` is then not needed (it works only with the TV client).
   If Google later says the sign-in was revoked or expired, run the script
   again and replace `YOUTUBE_REFRESH_TOKEN`.

**Where it stands (2026-12-31):** `YOUTUBE_CLIENT_ID` and `YOUTUBE_CLIENT_SECRET` (the TV client) are in the environment **Default**; none is in `sefer-forge`. So a publishing session is started on
Default and signs in with a code (`auth`). The voice's model can be fetched there since the same day (huggingface.co and its hosts allowed by Ronnie). On a new machine, before a plan with
`script:` is built: `apt-get update` before the graphics libraries (the builder fetches the voice's two files itself). The app is now "In production"
(Ronnie, the same day), so a sign-in no longer ends after a week; step 8 is only for doing without a code. The channel's phone is verified. By a search of the same day, Google's revision history of the YouTube
Data API says that since 2026-11-02 videos sent by an unverified project are no longer held to private; the page itself could not be opened from here.

## A publishing session (each day)

Say "publish to YouTube" or "next uploads". Then:

1. `python scripts/youtube-publish.py queue`: what is up, and which episodes
   go up on which day.
2. `python scripts/youtube-publish.py auth`: Claude shows a code. Open
   google.com/device on your phone, enter it, choose the channel's account,
   and allow access. The app is your own and unverified, so Google warns
   first: Continue. Once per session.
3. `python scripts/youtube-publish.py publish --build`, in the background:
   - builds the day's videos first, because a new session's `output/` is
     empty (about 10 minutes each, from the plans in git);
   - uploads up to six;
   - adds each to its language's playlist, made on the first upload.

   The record is rewritten after every video. A quota or day's limit
   reached stops it cleanly; the rest go up on the next run.
4. Commit `booklets/narration/youtube.yaml` and get it into `main` (a pull
   request, merged): the next session starts from `main`.
5. In YouTube Studio, the user:
   - looks over the videos;
   - adds the subtitles: Subtitles → Add language → Upload file → "With
     timing" → that episode's `narration.srt`, from the files Claude sends;
   - changes the visibility when ready.

**Copies in Google Drive.** `python scripts/youtube-publish.py drive <name> ...`
copies each episode's video, thumbnail, subtitles and chapters to My Drive →
"Shivchei HaBesht narration" → a folder per episode. It needs the lasting
sign-in of setup step 8 with Drive granted: Google refuses the sign-in by
code (400 invalid_request, "Access blocked") when it asks for Drive and
YouTube together, so that one asks for YouTube only and `drive` has no
permission under it.

If the record is lost, or a session ended before it was merged,
`python scripts/youtube-publish.py sync` rebuilds it from the channel: every
video carries the tag `sefer-forge-<plan name>`.

`publish --dry-run` prints the next videos' titles, descriptions and settings
without signing in or uploading anything.

## What each video gets

(An episode of shiurim in English, a plan with `parts:`, is published by name
once built: `publish --extra <name>` (beyond the day's count); its description is the plan's `about:` with the
chapters, its tags the plan's, and it goes in a playlist named after its
`series:`. It is not in the daily queue: it waits for Ronnie's approval,
`prompts/render-english.md`.)

- **Title:** the plan's title and the series, e.g. "The Boy Who Was Not
  Afraid | In Praise of the Baal Shem Tov".
- **Description:**
  - a line on the series;
  - the chapters (`chapters.txt`), which YouTube turns into chapters when
    there are three or more;
  - the story numbers, and what the book is;
  - the credits (a synthetic voice, an original drawing);
  - the link to the Sefer Forge site, https://esoterics611.github.io/ (how
    the videos are made);
  - three hashtags (YouTube shows them above the title).
- **Thumbnail:** the episode's `thumbnail.jpg`, the plain title card with
  בס"ד (dark ink on warm off-white), the same for every video and the same
  as the picture in the video (`prompts/narration-rules.md`, The
  thumbnail). `publish` sets it after the upload; `update [<name> ...]`
  puts the current description and thumbnail on videos already up.
- **Tags, language and playlist:** the series' tags, the episode's language,
  category Education, and the playlist "In Praise of the Baal Shem Tov
  (English)" or "Les louanges du Baal Chem Tov (en français)".
- **Settings:** public (Ronnie, 2026-12-31: "make all videos public"), and not made for kids. The stories include death,
  demons and Gehinnom, and the MATURE ones are not narrated at all. Change
  `made_for_kids` in the record if the user decides otherwise: YouTube asks
  it of every video.

## The details of a video, and the links both ways

Ronnie, 2026-12-31: "optimize the video description and include a link to the work on Esoterics611, and add on Esoterics611 a link to the YouTube video as well". For every video made from a work:

1. **Title:** the name of the video first, then `series:`, then `search:`, the words people search by ("Kabbalah in English"). YouTube shows only its beginning on a phone, so what matters stands first.
2. **The first lines** are all that shows before "more": the text's strongest line, then the work itself and its link. `read: {work: <slug>, line: "..."}` in the plan; the page `site/read/<slug>.html` must be there, or the upload stops.
   The one or two main words stand in both the title and these lines.
3. Then what it is in a sentence, the chapters (from 0:00, three or more), the other videos of the same work that are public, the sources, the voice, the site, three hashtags. Tags matter little (YouTube: for misspellings); they stay few and true.
4. **On the site:** `videos: [<plan>, ...]` on the work in `catalog/catalog.yaml` puts them on its page, in English and Hebrew. Only a public video is shown, for a private one opens for nobody.
5. **When Ronnie makes a video public:** `python scripts/youtube-publish.py sync` (writes `public:` and the length in the record), `python scripts/build-catalog.py`, commit, `bash scripts/deploy-site.sh`,
   and `python scripts/youtube-publish.py update <its sisters>`, so that they link to it.

From YouTube's own pages, by a search of 2026-12-31: [descriptions](https://support.google.com/youtube/answer/12948449), [titles](https://support.google.com/youtube/answer/12340300), [chapters](https://support.google.com/youtube/answer/9884579).
A link in a description can be pressed only when the channel has "advanced features" (Studio, Settings, Channel, Feature eligibility: [links](https://support.google.com/youtube/answer/13748639)).

6. **The thumbnail is one of the video's own pictures** (Ronnie, 2026-12-31: "Picture thumbnails"), its strongest moment, the title large under it and nothing else: `thumb: {picture: <name>, at: <seconds from its start>}` in the plan,
   made with the video or by `build-narration.py <plan> --thumbnail`; looked at small, as on a phone, before it goes up. The plain title card stays inside the video, and on the plans with no `thumb:`.
7. **Only the videos in the record are ever touched.** The channel also holds Ronnie's own private videos from years ago, of the family too: "all videos" means the episodes made here (`uploaded:` in the record), never the channel whole.

## Limits, and the upgrades for later

- **No longer locked** (seen 2026-12-31): videos sent by this script were made public in Studio by hand. What follows is how it was before.
- **Private, maybe locked.** Google restricted videos uploaded through an
  unverified API project (one made after 28 July 2020) to private. YouTube
  Studio may show them as "Locked (private)", which the user cannot change
  by hand. Check this on the first day's videos.
  - **Lifting it:** Google's YouTube API Services audit (the "Audit and
    Quota Extension Form", free, days to weeks). After it, set `privacy:`
    in the record to `public` or `unlisted`.
  - **Videos already locked** may have to be uploaded again: delete them in
    Studio, remove them from `uploaded:`, and run `publish`.
- **Five a day.** A project has 10,000 quota units a day, reset at midnight
  Pacific time. An upload costs 1,600, the thumbnail 50 and the playlist
  entry 50: 1,700 a video, so five a day (8,500); a sixth does not fit. The audit form also asks for more quota; raise `per_day` and
  `daily_units` in the record when it is granted.
- **Subtitles by hand.** Uploading captions needs the `youtube.force-ssl`
  scope, which the sign-in by code does not grant. The lasting sign-in of
  setup step 8 asks for it; what is left is a `captions.insert` step in the
  script (400 units a video, so four a day instead of five).
- **YouTube only, no Drive, with the sign-in by code.** Google refuses it
  ("Access blocked: Authorization Error", Error 400 invalid_request) when it
  asks for `drive.file` together with `youtube`, so it asks for YouTube alone.
  The lasting sign-in (setup step 8) has no such limit.
- **Sign-in each session, with the sign-in by code.** Its token stays in the
  container (`~/.config/sefer-forge/youtube-token.json`), so each new session
  signs in again with a new code. The lasting sign-in (setup step 8) puts the
  refresh token in the environment as `YOUTUBE_REFRESH_TOKEN`, which the
  script reads first; the consent screen must then be "In production",
  because tokens of an app in Testing expire after 7 days.
- **Scheduled publishing.** Once uploads may be public, YouTube's
  `publishAt` can space them out, e.g. one a day at a set hour, uploaded in
  advance.
- **The synthetic-content label** (`containsSyntheticMedia`) is not set.
  YouTube asks for it on realistic altered content, such as a real person
  seeming to say something; a narrator's voice reading a book is not that.
  Set it in `metadata()` if the user wants it shown.

## Going forward

Every new episode is published as a step of making it (skill
`narrate-video`, step 8): `python scripts/youtube-publish.py publish <name>`
adds it to the end of the queue, and uploads it at once if the day has room.
