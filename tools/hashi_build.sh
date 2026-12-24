#!/bin/bash
# One-command build for a comedy reel (rules/hashi-series.md): tools/hashi_build.sh <n> <work folder> <YYYY-MM-DD>
# needs in the work folder: l0.mp3+l0.json … (run tools/tighten.py first), music.mp3, the sfx files named in mix.json, mix.json
set -e; cd "$(dirname "$0")/.."; F=videos/$3-hashi-$1.mp4
python3 scripts/specs/H$1-spec-maker.py "$2"; python3 tools/cartoon_reel.py "$2/cartoon.json" "$2/raw.mp4"
python3 tools/watermark.py apply "$2/raw.mp4" "$2/wm.mp4"; python3 tools/soundtrack.py "$2/mix.json" "$2/cartoon.json" "$2/wm.mp4" "$F"
python3 tools/qc.py "$F" --hashi; python3 tools/retention_check.py "$F" --hashi
ffmpeg -v error -y -i "$F" -vf "fps=2/3,scale=216:-2,tile=10x3" -frames:v 1 "$2/look.png"; echo "LOOK at $2/look.png before posting"
