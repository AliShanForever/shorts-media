#!/bin/bash
# bash episode.sh prep NAME      voices, timing, sound and the Urdu copy (NAME and NAMEur), then the hit check
# nohup bash episode.sh render NAME > NAME.log 2>&1 &     both languages, about 8 minutes each
set -e; n=$2
if [ "$1" = prep ]; then python3 voices.py ${n}_lines ${n}ur_lines 2>&1 | tail -2 | cut -c1-60
 sed "s/\"$n\.talk\.hpp\"/\"${n}ur.talk.hpp\"/;s/\"$n\.fight\.hpp\"/\"${n}ur.fight.hpp\"/" $n.cpp > ${n}ur.cpp
 for x in $n ${n}ur; do python3 timeline.py $x; python3 $n.sfx.py $x; done; python3 film.py still $n night 1; bash check.sh $n
else for x in $n ${n}ur; do python3 film.py video $x night; ffmpeg -y -loglevel error -i $x.mp4 -c:v libx264 -crf 21 -preset fast -pix_fmt yuv420p -c:a copy -movflags +faststart $x.final.mp4; done; echo ALLDONE; fi
