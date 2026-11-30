# From the QR to the group: onboarding with no sign-in

> 2026-11-30, Ronnie: "we are asking for too much for people to authenticate with Google. Just want an open, not
> authenticated place for someone to write a comment, say they joined or just check in, and have an open discussion
> ... they get the QR code, scan, and somehow just touch the group."

The printed codes cannot change, so their addresses stay; what they open is new.

| Code | Printed on | Address (fixed) | Opens |
|---|---|---|---|
| `templates/qr-padah-he.svg` | the back of פדה בשלום | `esoterics611.github.io/padah` | **the group itself** (`site/padah/index.html`), no forward |
| `templates/qr-sefer-forge-he.svg` | the back of a printed ביאור | `esoterics611.github.io/he/` | the home page, whose first band leads to the group |

Before: QR → a forwarding page → the חיילי app (a large app to load) → "join" → Google, or an email and a link to
open in the mail app → a name, wellsprings to follow, two checkboxes → only then a question, which waited for the
teacher. Five screens and a mailbox between the reader and the first word.

After: **QR → the group, open on the first screen → one tap.**

## 1. The path

1. **Scan.** The page is a plain static page on the site (no app to load), phone first, Hebrew. On top: the booklet's
   cover, "הגעתם מהחוברת? ברוכים הבאים לחבורה", and the people already here, live ("12 קוראים כבר כאן", their names).
2. **Touch the group: ✋ אני כאן.** One tap and they are on the wall ("קורא/ת הצטרף/ה"). Nothing is asked first.
3. **Then, if they want, a name and a place** ("איך לקרוא לך? מאיפה?"), both optional, changing their check-in in place.
4. **Write.** One box: a question on the discourse, a thought, what moved them, or just hello. It appears at once.
   Anyone can answer anyone (one level of replies); the teacher's answers carry a mark and stand out.
5. **Stay close.** Share the page with a friend (WhatsApp share, the same address); a WhatsApp group button if one is
   set (`GROUP_WHATSAPP` in the page, empty for now); add to the home screen. Then the way on: the whole booklet
   (PDF), the other texts, dedicating a part.
6. **Come back.** The browser remembers them: "שמחים שחזרת, משה", and ✋ again marks today's visit (one check-in per
   person, moved to the top, so the count is people, not visits).

No email, no password, no account screen. The page does keep a quiet anonymous identity per browser (Firebase
Anonymous Auth, never shown) so that a person can delete what they wrote, the rules can pace a flood, and the count
is of people.

## 2. The teacher

`/padah?teacher` shows a "כניסת המלמד" button (Google, the same account as the wellspring's teacher: `maayanMembers/{uid}.teacher`).
Signed in, the teacher's posts and replies carry the mark, and every post has "הסתרה" (hidden from all but the
teacher; nothing is lost). There is no queue: everything appears at once, and the teacher clears what does not belong.

## 3. Guarding an open wall

- Sizes held by the rules: text up to 1000 characters, name 40, place 40.
- One post every 15 seconds per browser (a `pace` document the rules check in the same write).
- Text is shown as text: no links made, no markup.
- The teacher hides; an author deletes their own.
- If spam ever comes: Firebase App Check (reCAPTCHA, invisible) on the same project; then a first post that waits, as
  the wellspring had. Neither now.

## 4. Data (the same Firebase project, free plan)

`groups/{groupId}/posts/{postId}`: `kind` (`here` | `msg`), `uid`, `name`, `place`, `text`, `parentId`, `teacher`,
`hidden`, `at`; later `also` (the count of "גם אני תהיתי" / "תודה") and `hideReason`. A check-in's id is `here_<uid>`.
`groups/{groupId}/pace/{uid}`: `last`. `groups/{groupId}/also/{postId}_{uid}`: `post`, `uid`, `at` (one per reader
per post, written with the counter).
Rules: `docs/onboarding-firestore.rules` (to paste into chayolei's `firestore.rules`), and one composite index
(`posts`: `hidden` ↑, `at` ↓).

**To go live, in this order** (the page must not be published before the rules, or the QR opens a wall that cannot be
written to):
1. Firebase console → Authentication → Sign-in method → **Anonymous → enable**.
2. Paste the rules block into `chayolei/firestore.rules`, the index into `firestore.indexes.json`;
   `firebase deploy --only firestore` (or a `[deploy]` commit there).
3. Try `https://esoterics611.github.io/padah` on a phone after `bash scripts/deploy-site.sh`.

Before that, `site/padah/index.html?demo` runs the whole page in one browser with sample posts.

## 4a. Tested (2026-11-30)

- The rules: `docs/onboarding-rules.test.ts` (14 tests: reading, checking in, pacing, sizes, replies, deleting,
  hiding), to go into `chayolei/src/lib/server/groups-rules.test.ts` with the rules; run with chayolei's `npm test`
  (the Firestore emulator). All pass, with chayolei's own 10 wellspring-rule tests beside them.
- The page against the emulators (`?emu=local`, Firestore on 8080, Auth on 9099): two phones, one checks in, names
  herself and writes, the second message at once is refused by the pace, the other sees her in the count, checks in
  and replies, and the first sees it live; each can delete only their own.
- Not tested here: the teacher's Google sign-in (the rules for the teacher are), and the composite index (the
  emulator does not require one; production does, so deploy it with the rules).

## 5. What becomes of the wellspring app

The חיילי wellspring (`/maayan/...`, sign-in by email) stays where it is for now, out of the reader's path: the site's
"join" links point to the group. The group is the door; if a reader later wants answers by email or to join the
work, that is a step they choose, not one in front of the first word.

## 6. What brings them back (research, 2026-11-30)

Ronnie: "make the experience smarter ... research how the top networks do it ... don't do things without reason."
A research pass (communities, forums, study groups, with sources) found one lever above the rest: **a newcomer whose
first post is answered comes back** (Usenet, 2,777 newcomers: 56% posted again with a reply against 44% without,
Joyce & Kraut 2006; on Wikipedia, rejection of a first good-faith edit predicts leaving, Halfaker et al., across 740
wikis). A teacher's mere presence did not move participation in a randomized MOOC test (Tomkin & Charlevoix 2014); the
reply does. With no email and no push, the work is to let the answer reach the reader.

Built, by Ronnie's choice:

| What | Why | On the page |
|---|---|---|
| The answer reaches the reader | the reply effect | a returning reader whose question was answered sees first "משה, המלמד ענה על שאלתך ↓"; one tap opens the answer (marked חדש), then the banner is gone; after sending: when the answer comes and how to find the page again |
| A fixed weekly time | a known time is a reason to return without notifications; weekly fits Shabbos (Daf Yomi, the Rambam cycle) | "המלמד עונה על השאלות בכל יום ראשון בערב." under the title |
| One-tap "גם אני תהיתי" | most readers never post (90-9-1), mostly from shyness; GitHub's reactions replaced "+1" noise | on a reader's question; "תודה" on the teacher's words; once per reader; also shows the teacher what to answer first |
| A specific prompt | posts with a clear request get answered more (Burke et al. 2007) | "איזה עמוד עצר אתכם? מה הייתם שואלים את המלמד?" |
| Hide with a reason | silent removal drives newcomers away; removals with an explanation do better (Jhaver et al. 2019) | the teacher's hide asks for one line; the author alone sees it |
| WhatsApp as the way back only | WhatsApp reaches nearly all Israelis; Torah projects use admin-only links (Hadran, Mizrachi); a channel hides numbers | `WHATSAPP_CHANNEL` in the page: once set, buttons after check-in, after sending, and under "להישאר קרובים" |
| Opening posts, under Ronnie's name | no one posts into an empty room; founders' early posts predict a community's first contributors (951 subreddits, 2024); never fake readers | `docs/onboarding-seed-padah.md`, a draft for him to approve |

Not built, on purpose: daily streaks (Shabbos breaks them), "N online now" (shows an empty room; the count stays
cumulative), badges and trust levels (nothing to delegate with one teacher), multi-question onboarding, an open
WhatsApp discussion group (numbers exposed, spam, the teacher buried), push and add-to-home-screen (wrong first step
for older readers), chavrusa matching (needs coordinators and contact details). Later, once the wall is busy: readers
taking chapters toward a shared siyum, kept apart from dedications; and on the next booklet, the address in plain text
under the QR for readers who cannot scan.

Tested on the emulators with two phones (`?emu=local`): A asks, the teacher answers, B taps "גם אני תהיתי" (a second
tap does nothing), B's off-topic post is hidden with a reason B alone sees, A returns to "שרה, המלמד ענה על שאלתך ↓",
opens it, and the banner does not come back. Rules: 19 emulator tests.

### Publishing the opening posts

1. Ronnie reads `docs/onboarding-seed-padah.md`, changes what he wants, and sets `status: approved` in its front matter.
2. `python scripts/group-seed.py docs/onboarding-seed-padah.md` writes `site/padah/seed.json` (it refuses a draft, and
   any post over 1000 characters); commit, then `bash scripts/deploy-site.sh`.
3. Ronnie opens `esoterics611.github.io/padah?teacher` on his phone, signs in (כניסת המלמד), and taps
   "לפרסם את הפוסטים הפותחים". They go up one every 16 seconds (the rules' pace holds the teacher too), last first,
   so the welcome ends on top; about two minutes with the page open. A post already on the wall is skipped, so the
   button can be tapped again after a stop; it disappears once all are up. No reader ever sees it.

