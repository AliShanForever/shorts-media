#!/bin/bash
# usage: bash pack.sh NAME [NAME ...]   after go.sh: the film grain makes big files, so this writes a compact NAME.post.mp4 (about 25 MB) for upload
for n in "$@";do ffmpeg -y -loglevel error -i $n.mp4 -c:v libx264 -preset fast -crf 21 -maxrate 12M -bufsize 24M -pix_fmt yuv420p -c:a copy -movflags +faststart $n.post.mp4 2>/dev/null;echo "$n $(du -m $n.post.mp4|cut -f1) MB";done
