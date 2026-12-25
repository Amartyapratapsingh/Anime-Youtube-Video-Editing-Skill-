#!/bin/bash
# Once per computer: Python packages, fonts, the free orchestra recordings (about 900 MB) and the text reader -> ~/.cache/anime-top10-video
set -e; cd "$(dirname "$0")"; K=~/.cache/anime-top10-video; mkdir -p $K/fonts $K/sfx
[ "$(uname)" = Darwin ] || { echo "This needs a Mac: writing in trailers is found with Apple's Vision reader."; exit 1; }
for t in ffmpeg yt-dlp uv swiftc curl; do command -v $t >/dev/null || { echo "missing: $t   (brew install ffmpeg yt-dlp uv fribidi; swiftc comes with xcode-select --install)"; exit 1; }; done
[ -x $K/venv/bin/python ] || uv venv -q --python 3.12 $K/venv
uv pip install -q --python $K/venv/bin/python opencv-python-headless numpy pillow scipy
G=https://raw.githubusercontent.com/google/fonts/main/ofl
for f in anton/Anton-Regular barlowcondensed/BarlowCondensed-Bold barlowcondensed/BarlowCondensed-SemiBold; do o=$K/fonts/$(basename $f).ttf; [ -s $o ] || curl -fsSL --retry 3 -o $o $G/$f.ttf; done
[ -x $K/textscan ] || swiftc -O engine/textscan.swift -o $K/textscan
$K/venv/bin/python samples.py
echo "ready: ./start.sh FOLDER makes a new video folder"
