#!/bin/bash
# nohup bash make.sh NAME [NAME ...] > make.log 2>&1 &     needs NAME.json NAME.js NAME.music.py. Writes NAME.mp4 (1080x1920, 30 fps, about 40 MB for 75 s) and NAME.check.jpg
for n in "$@"; do rm -f $n.p?.mp4 $n.mp4; python3 pauses.py $n && python3 $n.music.py || { echo "FAILED $n sound"; continue; }
T=$(python3 -c "import json;print(round(json.load(open('$n.json'))['total']*24))"); M=$((T/2)); node engine.js $n render p1 0 $M & node engine.js $n render p2 $M $T & wait
[ -s $n.p1.mp4 ] && [ -s $n.p2.mp4 ] || { echo "FAILED $n picture"; continue; }
printf "file $n.p1.mp4\nfile $n.p2.mp4\n" > $n.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $n.txt -i $n.mix.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart $n.mp4 || { echo "FAILED $n join"; continue; }
R=$(python3 -c "print(48/($T/24))"); ffmpeg -y -loglevel error -i $n.mp4 -vf "fps=$R,scale=180:-1,tile=12x4" -frames:v 1 $n.check.jpg
echo "done $n $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $n.mp4)"; done
