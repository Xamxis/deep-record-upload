#!/bin/sh
# Build a documentary from $WORK/script.py  ->  $WORK/out.mp4
# usage: WORK=/path sh make_doc.sh
set -e
PIPE=$(cd "$(dirname "$0")" && pwd); cd "$WORK"
[ -s music.wav ] || python3 "$PIPE/music.py"
python3 "$PIPE/tts.py"
N=$(python3 -c "import sys; sys.path.insert(0,'.'); import script; print(len(script.B))")
python3 "$PIPE/render.py" full 0 "$N"
: > list.txt; i=0; while [ $i -lt $N ]; do printf "file 'video/b%03d.mp4'\n" $i >> list.txt; i=$((i+1)); done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video_only.mp4
python3 "$PIPE/mixaudio.py"
ffmpeg -y -loglevel error -i video_only.mp4 -i final_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out.part.mp4
mv out.part.mp4 out.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4
