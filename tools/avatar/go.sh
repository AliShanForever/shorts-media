#!/bin/bash
# usage: bash go.sh NAME [NAME ...]   renders each video in two halves, adds NAME.mix.wav, checks the length, writes NAME.mp4 and NAME.check.jpg
for n in "$@";do F=$(python3 -c "import json;print(int(json.load(open('$n.json'))['total']*30))");H=$((F/2));rm -f $n.1.mp4 $n.2.mp4;npx esbuild $n.js --bundle --minify --outfile=$n.b.js --log-level=error
node r.js $n v 0 $H $n.1.mp4 & node r.js $n v $H $F $n.2.mp4 & wait
printf "file $n.1.mp4\nfile $n.2.mp4\n">$n.txt;ffmpeg -y -loglevel error -f concat -safe 0 -i $n.txt -i $n.mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart $n.mp4
G=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 $n.mp4);ffmpeg -y -loglevel error -i $n.mp4 -vf "select='not(mod(n,$((F/16))))',scale=220:-1,tile=8x2" -frames:v 1 -fps_mode vfr $n.check.jpg;[ $((F-G)) -le 2 ] && echo "$n OK $G frames" || echo "$n BAD $G of $F frames";done
