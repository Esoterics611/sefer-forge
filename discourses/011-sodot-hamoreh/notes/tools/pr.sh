#!/bin/bash
# pr.sh <n> <NN> <dir> <out>: build one chapter, coverage, proof, spreads
S=${S:-/tmp/sefer-work}; cd /home/user/sefer-forge; V=discourses/011-sodot-hamoreh/volume-${VOL:-1}
(timeout 115 python3 scripts/build-course-he.py --book $V --chapter $1 2>&1 | grep "→\|half\|Error\|not ")
python3 scripts/check-coverage.py $V --chapter $2
python3 scripts/proof-pdf.py output/course/sodot-hamoreh-${VOL:-1}-$2.pdf --profile course-he 2>&1 | grep "error(s)\|✗\|!"
mkdir -p $3/$4; python3 $S/spreads.py output/course/sodot-hamoreh-${VOL:-1}-$2.pdf $3/$4
