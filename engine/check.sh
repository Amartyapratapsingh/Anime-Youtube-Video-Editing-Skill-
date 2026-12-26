#!/bin/bash
# ./check.sh LANG [sections] : reads the finished picture twice a second and lists writing that is not ours; also finds frozen or black stretches and measures the loudness
cd "$(dirname "$0")"; L=$1; shift; S=${@:-$(./py -c 'import show; print(*show.ORDER)')}
printf '%s\n' $S | xargs -P 4 -I{} bash -c 'n=$1-$2; d=work/chk/$n; mkdir -p $d; find $d -name "*.jpg" -delete; ffmpeg -v error -y -threads 3 -i work/out/$n.mp4 -vf "fps=2:round=down,scale=960:-2" -q:v 4 $d/%05d.jpg; ls $d/*.jpg | ~/.cache/anime-top10-video/textscan > work/chk/$n.tsv; ffmpeg -hide_banner -threads 3 -i work/out/$n.mp4 -vf "scale=480:-2,freezedetect=n=0.0003:d=1.2,blackdetect=d=0.25:pix_th=0.04" -an -f null - 2>&1 | grep -oE "freeze_(start|duration): [0-9.]+|black_start:[0-9.]+ black_end:[0-9.]+" | tr "\n" " " | sed "s/^/$n still or black: /;s/$/\n/"' _ $L {}
./py - $L $S <<'P'
import re, sys
import show as V
flat = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def every(x):  # every piece of writing in show.py
    if isinstance(x, str): yield x
    elif isinstance(x, (list, tuple, dict)):
        for y in (x.values() if isinstance(x, dict) else x): yield from every(y)
O = flat(" ".join(every([V.RANK, V.NEAR, V.STATS, V.SHORT, V.TITLE, V.OUTRO, V.BONUS, V.SCENES])) + " BONUS SUBSCRIBED ENGLISH DUB: YES ENGLISH DUB: NO " + V.OWN_SIGNS)
for s in sys.argv[2:]:
    for l in open(f"work/chk/{sys.argv[1]}-{s}.tsv"):
        p = l.rstrip("\n").split("\t"); bad = [q for q in p[2].split(" / ") if (re.search(r"[\u3040-\u30ff\u4e00-\u9fff\u0900-\u097f]{2,}", q) or len(flat(q)) >= 4 and flat(q) not in O and not any(flat(q)[i:i + 5] in O for i in range(max(1, len(flat(q)) - 4))))]
        if bad: print(s, f"{(int(p[0][-9:-4]) - 1) / 2:.1f}s", bad)
P
ffmpeg -hide_banner -nostats -i work/out/$L.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:"
