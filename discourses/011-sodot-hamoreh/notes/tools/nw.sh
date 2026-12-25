#!/bin/bash
# nw.sh <vol> <n> <chapter file>: a new woven chapter from its written source wv/VNN/a.src: check, build, coverage, proof, sheets
S=${S:-/tmp/sefer-work}; cd /home/user/sefer-forge; D=discourses/011-sodot-hamoreh; export VOL=$1; NN=$(printf %02d $2); V=$D/volume-$1; K=$S/wv/$1$NN
$S/mk.sh $K $V/$3 2>&1 | grep -v "^ending\|^starting\|^0 line" | cut -c1-700 > $K/mk.txt; cat $K/mk.txt; grep -q "NOT FOUND\|OVER 60\|not at\|not found" $K/mk.txt && exit 1
rm -rf $K/p $K/sh*.png; $S/pr.sh $2 $NN $K p; k=1; n=$(ls $K/p/s*.png | wc -l); for a in 1 5 9 13 17 21; do [ $n -ge $a ] && python3 $S/sheet.py $K/p $K/sh$k.png $a $((a+3)); k=$((k+1)); done; true
