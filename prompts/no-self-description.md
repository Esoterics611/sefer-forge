# A document never describes itself

Set by Ronnie on 2026-12-15, on the VaYigash booklet, whose opening paragraph ended "שלשה רעיונות
מתורה אור ומדברי הרבי, כל אחד מבואר מתחילתו ועד סופו, ולשון המאמרים בתוכו": "this is ai slop ...
a normal person would never explain the deliverable to match the original prompt". And: "we always
have this in one or few places in every doc."

## The rule

A printed document says things. It does not say what it is, how it was made, or how well it meets
the request it was made for. Cut every line that:

- **describes its own method**: "each explained from beginning to end", "the discourses' words, with
  an explanation", "in its own words", "explained and elucidated", "laid out clearly";
- **vouches for itself**: "every quotation exact", "checked against the sources", "nothing from
  memory", "faithful to the original";
- **names its reader to match the request**: "for a reader who does not know Chassidus",
  "understandable to a newcomer", "למי שאינו מכיר";
- **announces its contents**: "in this booklet", "here are three ideas", "לפניך ליקוט", "a collection
  of the best quotes".

The request's words (Ronnie's "explain to completion", "understandable to an uninitiated student",
"a collection of the best quotes") are instructions for the writing. They are carried out in the
text, never repeated in it. What a document is shows in what it says.

A title and a subtitle say what the document is about ("שלשה רעיונות על הפרשה מתורת חסידות חב"ד"),
not how it treats it. The kedusha line and the pointer to the full source at the foot stay.

## Where it hides

The subtitle; the last sentence of the opening paragraph; the first sentence of a section; the cover
and back-cover lines; the caption under a figure; the line before a quotation ("in the discourse's
own words:"); a translation's opening; a brand page.

## The check

- `python scripts/check-self-description.py [file ...]` finds the known forms in a document's source
  (Markdown or YAML) or in a PDF; with no file, in every handout, ביאור, קיצור and selection. The
  words of the texts (quotations, `>` blocks, `he=` attributes) are not checked.
- `scripts/proof-pdf.py` runs it on every PDF and reports each find as an error: no PDF goes out with one.
- A project hook runs it after every edit of a document's source and reports what it finds.
- The forms are in `prompts/self-description.yaml`. When Ronnie flags a new one, add its pattern
  there, with the date and his words, so it is caught from then on.
- The check catches forms it knows. The student read (`prompts/student-read.md`, item 8) reads the
  places above for the ones it does not know.
