#!/bin/bash
# vol.sh <vol> <last>: the volume whole: build, same pages, contents, proof, coverage, passed-over list
S=${S:-/tmp/sefer-work}; cd /home/user/sefer-forge; V=discourses/011-sodot-hamoreh/volume-$1; P=$V/pdf/sodot-hamoreh-$1.pdf
timeout 115 python3 scripts/build-course-he.py --book $V 2>&1 | grep -v "note:"
(python3 $S/same.py $V sodot-hamoreh-$1 $2 > $S/vo1.txt) & (python3 $S/toc.py $P > $S/vo2.txt 2>&1) & (timeout 110 python3 scripts/proof-pdf.py $P --profile course-volume 2>&1 | grep "error(s)\|✗\|!" > $S/vo3.txt) & (timeout 110 python3 scripts/check-coverage.py $V > $S/vo4.txt 2>&1) & wait
cat $S/vo1.txt $S/vo2.txt $S/vo3.txt $S/vo4.txt
