#!/bin/sh
# One-time setup per fresh session: voice model + python deps.
set -e
pip install --break-system-packages -q kokoro-onnx soundfile >/dev/null 2>&1 || pip install --break-system-packages kokoro-onnx soundfile
mkdir -p /home/claude/tts
cd /home/claude/tts
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$f" ] || curl -sSL -o "$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
ls -la /home/claude/tts
