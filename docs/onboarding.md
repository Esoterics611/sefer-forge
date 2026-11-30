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
`hidden`, `at`. A check-in's id is `here_<uid>`. `groups/{groupId}/pace/{uid}`: `last`.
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
