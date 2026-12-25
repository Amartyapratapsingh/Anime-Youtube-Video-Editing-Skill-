#!/bin/bash
# ./prep.sh : downloads trailers.txt, reads the writing in each trailer three times a second, cuts them into clean shots -> work/shots/SHOW-p*.jpg
cd "$(dirname "$0")"; mkdir -p trailers work/text work/fr; K=~/.cache/anime-top10-video
grep -vE '^#|^$' trailers.txt | xargs -P 6 -I{} bash -c 'n=${1%%=*}; id=${1#*=}; [ -s trailers/$n.mp4 ] || yt-dlp -q --no-warnings --socket-timeout 20 -N 4 -f "bv*[height<=1080][vcodec^=avc1]+ba[ext=m4a]/bv*[height<=1080]+ba" --merge-output-format mp4 -o "trailers/$n.mp4" "https://www.youtube.com/watch?v=$id" || echo "FAILED $n"' _ {}
ls trailers/*.mp4 | grep -v "/own-" | xargs -P 5 -I{} bash -c 'n=$(basename $1 .mp4); [ -s work/text/$n.tsv ] && exit; mkdir -p work/fr/$n; ffmpeg -v error -y -threads 2 -i $1 -vf "fps=3:round=down,scale=960:-2" -q:v 4 work/fr/$n/%05d.jpg; ls work/fr/$n/*.jpg | ~/.cache/anime-top10-video/textscan > work/text/$n.part && mv work/text/$n.part work/text/$n.tsv; rm -r work/fr/$n' _ {}
for f in trailers/own-*.mp4; do [ -e "$f" ] && touch work/text/$(basename $f .mp4).tsv; done  # our own clip: its signs may stay
ls trailers/*.mp4 | sed -E 's|trailers/(.*)-[0-9]+\.mp4|\1|' | sort -u | xargs -P 5 -I{} ./py shots.py {}
