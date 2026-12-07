# Notes — chochmat-hatzeruf (חכמת הצירוף)

## The aim (Ronnie, 2026-12-07)
After ברכת כהנים (008): the ways of knowing the Holy Name, R. Abraham Abulafia's science of
combining the letters and the secrets of the Name. "Not a regular discourse - it will be an
entire textbook, and before that it will be MY training method for understanding and practicing
and building this ... like teaching someone to program all the way to systems architect."
Mathematics and code that show the teachings, web apps to practise them, a rigorous academic
textbook encompassing all the sources; ספר יצירה the mother text; the images, charts and
illustrations critical, the sources' own forms kept, marked and reused. All of it, with what
the texts say about their own shape, is in `docs/name-course.md` (read it first).

The name: Ronnie chose חכמת הצירוף (2026-12-07), from מפתח התוכחות: "כן אי אפשר לדעת דבר מדרך
זו עד שילמוד התלמיד חכמת הצירוף" (`mafteach-hatochachot L49643`).

## Where things stand
- **Two tracks:** `course/` (the main one: Abulafia, to Ronnie's mastery; `course/outline.md`,
  `course/understanding.md`, `course/notes/`) and `survey/` (the introductory survey of all the
  background, `survey/outline.md`, to print as a PDF; not the main deliverable).
- **The library:** `sources/sources.yaml` (the Abulafia block; Gross's editions of שערי צדק,
  סולם העליה, ספר הצירוף, אוצר עדן גנוז, the מפתחות and שערי קדושה ח"ד read from their PDFs; ספר
  יצירה and five commentaries; פרדס רמונים; שערי אורה). Look up with
  `python scripts/source-lookup.py`.
- **The self-check:** `scripts/namelib.py`, `python scripts/method-checks.py -v --write` →
  `knowledge/methods/CHECKS.md`. The houses, the repeated letters, the square of 462, the
  divisions, composition and אי"ק all agree with the sources' tables but for slips of the
  print, each seen on the page and registered.
- **The figures:** `sources/figures.yaml`; crops in `sources/abulafia/school/figures/`.

## Found on the way (to carry into the sources map)
- ספר הצירוף's manuscript breaks off ("עד כאן מכתב היד וחבל על דאבדין", `sefer-hatzeruf-pdf
  16.3`): of the way of חשבון (eleven parts, 1.50) the edition has ten; the way of תמורה (four
  parts, 1.51) is lost.
- פרדס שער כ"ה ("שער התמורות") is on the shells, by the book's own index: not part of the lineage
  of exchanging letters.
- שערי קדושה ח"ד 2.21: in seclusion the palms are turned upward, "הפך מהכהנים המברכים" (a tie to
  008).
