#!/bin/bash
# ./film.sh LANG [sections] : draws the sections four at a time, then only what you name
cd "$(dirname "$0")"; L=$1; shift; S=${@:-$(./py -c 'import show; print(*show.ORDER)')}
printf '%s\n' $S | xargs -P 4 -I{} ./py render.py $L {}
