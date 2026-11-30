# Go-to-market across the media channels: a prompt for a clean session

> Written 2026-11-30 at Ronnie's request ("I need a go-to-market plan, which is the next scope ... taking Chayolei into
> all the other media channels"). Paste everything below the line into a new Claude Code session on the `sefer-forge`
> environment. It is self-contained.

---

You are planning the go-to-market for **Sefer Forge** and **Chayolei** across the media channels: WhatsApp (channel),
YouTube, Instagram, TikTok, Facebook, Reddit and X, and any channel the research shows matters more than these. The
deliverable is a plan Ronnie can follow week by week and that Claude sessions can carry out. Do the research first,
ask Ronnie only what only he can answer, and do not create accounts, post, or contact anyone: this session plans.

## 1. Read first

Attach and read (the `add_repo` tool; read-only is enough except for sefer-forge):

- **Esoterics611/sefer-forge** (this repo): `CLAUDE.md` (all of it: how the work is made, and the rules on what may be
  published), `docs/VISION.md`, `docs/sefer-forge-overview.md`, `docs/youtube-publishing.md` (the YouTube pipeline that
  already publishes narrated episodes), `prompts/narration-rules.md`, `booklets/narration/youtube.yaml` (what is up),
  `docs/onboarding.md` (the readers' group the booklet's QR opens, and §6: the research on what brings readers back),
  `docs/backlog.md`, `site/` (the website: Give, The texts, How it is made), `dedications/dedications.yaml` (what a
  supporter can dedicate).
- **Esoterics611/chayolei**: `CLAUDE.md` (the economic model and positioning, decided by the owner), `docs/MARKETING_BRIEF.md`
  (positioning, audiences, message pillars, claims we don't make), `docs/DECISIONS.md`, `docs/MAAYAN.md` (the
  wellsprings, and §9 the open readers' groups). Older docs that the CLAUDE.md marks superseded are not to be built on.
- **Esoterics611/sefer-forge-atlas** (private, the donor CRM): `CLAUDE.md`, `plans/directions.md`, `case/messaging.md`,
  `case/mission.md`, `case/evidence.md`, `case/objections.md`, `campaigns.yaml`, `plans/website-review.md`. Read for the
  messaging and what has been decided; **nothing from it is copied into a public repo or onto the site**.
- The live site, https://esoterics611.github.io/ (and `/he/`, `/padah`), and the YouTube channel it links.

## 2. What is fixed (do not plan against it)

- **Two brands, kept apart.** Sefer Forge is the texts: booklets explaining Chassidus and Kabbalah from their sources,
  translations (Hebrew, English, French), narrated episodes, shiurim, handouts, and the readers' groups. Chayolei is the
  platform: small teams organizing work, decisions and money in its own coin (TMIM), **crypto only, no fiat, no
  donations through it** (chayolei CLAUDE.md). Donations to Sefer Forge go through the Sefer Forge site only. Decide,
  with evidence, how the two appear on each channel (one presence, two, or Chayolei not yet public), and say why.
- **Contact everywhere: esoterics611@gmail.com, never a phone number** (Ronnie, 2026-11-25).
- **A ביאור** goes out only after Ronnie has commanded that one deployed, under his name, with no mark of how it was
  made (sefer-forge CLAUDE.md). Check before planning to post from one.
- **Exact quotations.** Every quotation in a post comes from the sources as the repo holds them; nothing from memory.
- **The audience keeps Shabbos and Yom Tov.** Nothing is scheduled to go out on them, in any audience's time zone
  (Israel, New York, Paris, and others the research finds); plan around it.
- **What the readers' group learned** (`docs/onboarding.md` §6): an answer to a first post is what brings people back;
  a fixed weekly time; WhatsApp as the way back, not a discussion room; no streaks, no "online now", no fake readers.
- Hebrew stays Hebrew; translations follow the repo's translation rules.

## 3. Ask Ronnie first (one AskUserQuestion round, at most four questions)

Only what changes the plan and only he knows, for example: the hours a week he (and anyone helping) can give; whether
he appears on camera or in his voice only (the episodes use synthetic narration today); which languages first; a
monthly budget for ads or tools, if any; whether Chayolei should be public now. Recommend an answer for each.

**The phone number question** (he asked; answer it in the plan, from sources): a WhatsApp channel is created from an
existing WhatsApp account and its followers do not see the admin's number; channels can have more admins later. A
dedicated number (a second SIM or eSIM, or the WhatsApp Business app on its own number) separates the project from his
personal account, lets others help run it, and is what several platforms ask for to verify a business account.
Verify each point on the platforms' own help pages and recommend.

## 4. Research (with a URL for every claim; primary sources first)

Use web search; read the platforms' own documentation and creator guides, published research, and what comparable
projects do. Budget about 40 searches; say what you could not open.

1. **Each channel, for our audiences** (religious Hebrew speakers in Israel; Chabad and the wider observant world in
   English, in the US and elsewhere; French speakers in France and Israel; people new to Chassidus and Kabbalah; donors):
   who is there and in what numbers, what formats work (short video, carousel, long video, text thread, channel
   posts), how often, what the ranking favors in 2026, the account type to open (business, creator), and the rules on
   religious content, self-promotion (Reddit's community rules, for example) and AI-generated media and narration
   (labeling).
2. **Automation**: for each channel, whether and how a script can publish (Instagram's content publishing API, TikTok's
   Content Posting API, Facebook Pages, X's API and its price, Reddit's API, WhatsApp Channels), the review or app
   approval each needs, the limits, and their terms; what is better done by hand. The repo already publishes to YouTube
   by script (`scripts/youtube-publish.py`); build on it.
3. **Comparable projects**: Chabad.org, Sefaria, TorahAnytime, JLI, Hadran, Mizrachi's daf, Kabbalah and Chassidus
   channels and creators in Hebrew, English and French. What they post where, how often, what grew them, what they
   don't do. Numbers only from sources.
4. **The funnel**: how a viewer on each channel becomes a reader (the booklet, the PDF, the readers' group at `/padah`
   and its successors), a returning reader (the WhatsApp channel, the weekly answers), and a supporter (dedicating a
   part on the site). How to measure each step without accounts or tracking the readers (for example a `?from=` mark on
   links, the platforms' own analytics).

## 5. What the plan holds

Write it to `docs/gtm-plan.md` in sefer-forge (anything that names donors or private strategy goes to
`sefer-forge-atlas/plans/` instead), then publish it as a private Artifact and give Ronnie the link.

1. **The strategy in a page**: who we reach first, where, with what, and why; the brands per channel.
2. **The content we already have, mapped to formats**: the 211 Shivchei HaBesht stories in three languages, the narrated
   episodes, the booklets and their pages, the shiurim, the handouts, the lexicon of terms, the readers' group's
   questions and answers. Count from the repo. Which become short videos, carousels, quotes, threads; which can be made
   by the existing pipelines (`scripts/build-narration.py` and the booklets) and what new script each needs.
3. **Channel by channel**: its purpose in the funnel, audience and language, the content pillars, formats, cadence (with
   Shabbos and Yom Tov left out), what is automated and what is by hand, the accounts and verification it needs, and the
   first 10 posts named concretely.
4. **A 90-day calendar**, week by week, and the hours each week takes, within the time Ronnie gave.
5. **Measures**: what success looks like at 30, 60 and 90 days for each step of the funnel, and where each number is read.
6. **Risks and what not to do**: impersonation of Ronnie or the project, comments on an open channel, a sensitive
   quotation taken out of context, AI-labeling rules, burnout of one teacher; and the channels or tactics to skip, each
   with its reason.
7. **Decisions for Ronnie**, each with a recommendation.
8. **The build backlog** for later sessions, in order: each script or page change, what it does, and what it needs
   (keys, approvals), sized.

## 6. How to work

- Start with the steps in the task list (TaskCreate), one per section above, and mark them as you go.
- Every fact has a source (URL and the date read). Never raise a claim beyond its source.
- Don't build features or open accounts; propose them in the backlog.
- Commit `docs/gtm-plan.md` on your branch and push; give Ronnie the Artifact link and a five-line summary: the first
  three things to do this week, and the decisions he has to make.
