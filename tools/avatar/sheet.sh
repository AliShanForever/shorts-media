n=$1;c=${2:-5};w=${3:-360};k=$(ls s_${n}_*.jpg|wc -l);ffmpeg -y -loglevel error -framerate 1 -i s_${n}_%02d.jpg -vf "scale=$w:-1,tile=${c}x$(( (k+c-1)/c ))" -frames:v 1 sheet_$n.jpg
