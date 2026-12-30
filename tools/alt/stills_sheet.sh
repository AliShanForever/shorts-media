#!/bin/bash
# usage: stills_sheet.sh dir prefix N_SCENES out.jpg  -> renders stills at 3 fractions per scene, tiles one contact sheet
D=$1; P=$2; N=$3; OUT=$4; R=/home/claude/shorts-media/tools/director_render.js
for i in $(seq 1 $N); do
 ( dur=$(grep -o 'window.DURATION *= *[0-9.]*' $D/${P}$i.html | grep -o '[0-9.]*$'); ts=$(python3 -c "d=$dur;print(','.join(str(round(d*f,2)) for f in (.12,.45,.85)))")
   node $R $D/${P}$i.html $D/st$i stills $ts > $D/st$i.log 2>&1 ) &
done; wait
python3 - "$D" "$OUT" <<'PY'
import sys,glob,re
from PIL import Image
D,OUT=sys.argv[1:3]; fs=sorted(glob.glob(D+"/st*_*.jpg"),key=lambda f:[int(x) for x in re.findall(r"st(\d+)_",f)]+[float(re.findall(r"_([\d.]+)\.jpg",f)[0])])
ims=[Image.open(f).resize((270,480)) for f in fs]; W=Image.new("RGB",(810,480*((len(ims)+2)//3)))
for k,im in enumerate(ims): W.paste(im,((k%3)*270,(k//3)*480))
W.save(OUT,quality=80); print(len(ims))
PY
