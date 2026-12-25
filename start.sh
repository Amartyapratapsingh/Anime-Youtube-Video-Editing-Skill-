#!/bin/bash
# ./start.sh FOLDER : a new video folder with the engine and the finished "Top 10 new anime of 2026" as the pattern to overwrite
set -e; K="$(cd "$(dirname "$0")" && pwd)"; [ -n "$1" ] || { echo "usage: start.sh FOLDER"; exit 1; }; [ -e "$1" ] && { echo "$1 is already there"; exit 1; }
mkdir -p "$1"/{trailers,voice,work,final,sfx}; cp "$K"/engine/* "$1"/; cp "$K"/examples/top10-new-2026/* "$1"/; [ -f "$K/my_voice.py" ] && cp "$K/my_voice.py" "$1"/; rm -f "$1/textscan.swift"
echo "made $1. Next: rank.py, trailers.txt, show.py, script.txt (see SKILL.md)"
