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
# German voice (Piper, thorsten) – only needed for the German channel, cheap to fetch
pip install --break-system-packages -q piper-tts scipy >/dev/null 2>&1 || true
mkdir -p /home/claude/tts_de/thorsten
if [ ! -s /home/claude/tts_de/thorsten/de-thorsten-low.onnx ]; then
  curl -sSL https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-de-thorsten-low.tar.gz | tar xz -C /home/claude/tts_de/thorsten
fi
