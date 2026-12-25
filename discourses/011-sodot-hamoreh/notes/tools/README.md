# Tools for writing and checking a chapter of סודות מורה הנבוכים

The scripts work in a scratch folder: `export S=<folder>; cp *.py *.sh $S/; chmod +x $S/*.sh`, and a chapter's source in `$S/wv/<vol><NN>/a.src` (kept after in `volume-N/src/NN.src`).

- `rd.py n|s <section>`: a section of חיי הנפש or סתרי תורה, whole, for reading.
- `chk.py <src>`: every end named in a source is in the text, in order; pieces over 60 words. `gen.py <src>`: the Guide's words set in.
- `nw.sh <vol> <n> <chapter.md>`: check, build, letters, proof, sheets of the pages to read. `wfin.sh <vol> "<n …>" "<message>"`: tracker, source, reading (`$S/wv/<vol><NN>.read`), commit, push. `vol.sh <vol> <last>`: a volume whole.
- `passed.py volume-N`: what is passed over, chapter by chapter. Read it whole before a volume is sent.
- `gm.py`, `ent.py`: reckonings; lexicon entries. `fig.py`: the figures as one picture.
