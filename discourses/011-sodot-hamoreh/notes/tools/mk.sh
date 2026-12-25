#!/bin/bash
# mk.sh <dir> <chapter file>: join the parts, expand, check
S=${S:-/tmp/sefer-work}; cd /home/user/sefer-forge
cat $1/[a-z].src > $1/all.src; python3 $S/gen.py $1/all.src > $1/all.md && cp $1/all.md $2 && { python3 scripts/check-section.py $2; python3 $S/pieces.py $2; python3 scripts/check-self-description.py $2 | tail -1; }
