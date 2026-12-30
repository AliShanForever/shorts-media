#!/bin/bash
# usage: rend.sh scenedir prefix N outdir  (FPS=15, 3 parallel)
D=$1;P=$2;N=$3;O=$4; mkdir -p $O
seq 1 $N | xargs -P 3 -I{} bash -c "FPS=15 node /home/claude/shorts-media/tools/alt/director_render_fps.js $D/$P{}.html $O/{}.mp4 > $O/{}.log 2>&1"
echo done > $O/DONE
