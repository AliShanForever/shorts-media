#!/bin/bash
# usage: sheet.sh out.jpg cols img1 img2 ...   (tiles scaled to 270x480)
out=$1; cols=$2; shift 2; n=$#; rows=$(( (n+cols-1)/cols ))
args=(); for f in "$@"; do args+=(-i "$f"); done
ffmpeg -y -loglevel error "${args[@]}" -filter_complex "$(i=0; for f in "$@"; do echo -n "[$i:v]scale=270:480[s$i];"; i=$((i+1)); done)$(i=0; for f in "$@"; do echo -n "[s$i]"; i=$((i+1)); done)xstack=inputs=$n:layout=$(for ((i=0;i<n;i++)); do echo -n "$(( (i%cols)*270 ))_$(( (i/cols)*480 ))|"; done | sed 's/|$//')" -frames:v 1 "$out"
