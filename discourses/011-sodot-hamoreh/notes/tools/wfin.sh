#!/bin/bash
# wfin.sh <vol> "<n n n>" "<message>": woven chapters: tracker checks, sources kept, reading written down (from wv/<vol>NN.read), commit, push
set -e; S=${S:-/tmp/sefer-work}; cd /home/user/sefer-forge; D=discourses/011-sodot-hamoreh; V=$D/volume-$1
grep -q "^## New form" $V/notes/read-through.md || printf '\n## New form (Ronnie, 2026-12-24): Abulafia under the words of the Rambam\nEach woven from the chapter as it was read before, its texts read whole again, and every page of the new print read, by the one who wrote it. Not done: a reading by someone who did not write it.\n\n| Secret | Pages | Found, and done |\n|---|---|---|\n' >> $V/notes/read-through.md
for n in $2; do NN=$(printf %02d $n); P=$(pdfinfo $V/pdf/sodot-hamoreh-$1-$NN.pdf | awk '/Pages/{print $2}'); echo "| $n | $P (sodot-hamoreh-$1-$NN.pdf) | $(cat $S/wv/$1$NN.read 2>/dev/null || echo nothing to change after the first print) |" >> $V/notes/read-through.md; cp $S/wv/$1$NN/all.src $V/src/$NN.src; done
python3 $D/notes/tools/mark.py volume-$1 $2
git add -A; git commit -q -m "$3

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Dc2LeCG9vN9epf6JULPxHF"; git push -q origin claude/trusting-turing-k3wdb5; git status -sb | head -2
