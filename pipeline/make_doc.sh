#!/bin/sh
# Build a documentary from $WORK/script.py  ->  $WORK/out.mp4
# usage: WORK=/path sh make_doc.sh
set -e
PIPE=$(cd "$(dirname "$0")" && pwd); cd "$WORK"
[ -s music.wav ] || python3 "$PIPE/music.py"
python3 "$PIPE/tts.py"
N=$(python3 -c "import sys; sys.path.insert(0,'.'); import script; print(len(script.B))")
# render in 4 parallel ranges (photo/clip beats are slower than graphic beats)
Q=$(( (N + 3) / 4 ))
for k in 0 1 2 3; do
  LO=$((k * Q)); HI=$(( (k + 1) * Q )); [ $HI -gt $N ] && HI=$N
  [ $LO -lt $N ] && python3 "$PIPE/render.py" full $LO $HI > "render_$k.log" 2>&1 &
done
wait
for k in 0 1 2 3; do [ -f "render_$k.log" ] && grep -E "WARNING|Error|Traceback" "render_$k.log" || true; done
i=0; while [ $i -lt $N ]; do [ -s "$(printf 'video/b%03d.mp4' $i)" ] || { echo "beat $i missing"; exit 1; }; i=$((i+1)); done
: > list.txt; i=0; while [ $i -lt $N ]; do printf "file 'video/b%03d.mp4'\n" $i >> list.txt; i=$((i+1)); done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video_only.mp4
python3 "$PIPE/mixaudio.py"
ffmpeg -y -loglevel error -i video_only.mp4 -i final_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out.part.mp4
mv out.part.mp4 out.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4
