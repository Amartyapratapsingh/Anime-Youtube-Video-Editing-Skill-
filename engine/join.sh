#!/bin/bash
# ./join.sh LANG : joins the sections, adds the sound, writes the subtitles -> final/
cd "$(dirname "$0")"; ./py join.py $1
