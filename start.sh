#!/bin/bash
# ./start.sh FOLDER [EXAMPLE] : a new video folder with the engine and a finished video as the pattern to overwrite (default: top10-romance-2026)
set -e; K="$(cd "$(dirname "$0")" && pwd)"; [ -n "$1" ] || { echo "usage: start.sh FOLDER [EXAMPLE]"; exit 1; }; [ -e "$1" ] && { echo "$1 is already there"; exit 1; }
mkdir -p "$1"/{trailers,voice,work,final,sfx}; cp "$K"/engine/* "$1"/; cp "$K"/examples/"${2:-top10-romance-2026}"/*.* "$1"/; [ -f "$K/my_voice.py" ] && cp "$K/my_voice.py" "$1"/; rm -f "$1/textscan.swift"
echo "made $1. Next: rank.py, trailers.txt, show.py, script.txt (see SKILL.md)"
