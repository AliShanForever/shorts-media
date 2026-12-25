#!/usr/bin/env bash
# One-time setup per session: Python packages + Kokoro voice model (~350 MB from GitHub releases).
set -e
pip install -q --break-system-packages cairocffi opencv-python-headless kokoro-onnx soundfile numpy 2>&1 | grep -v -i warning || true
M=~/.cache/story-shorts; mkdir -p $M
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s $M/kokoro.onnx ] || curl -sSL -o $M/kokoro.onnx $B/kokoro-v1.0.onnx
[ -s $M/voices.bin ] || curl -sSL -o $M/voices.bin $B/voices-v1.0.bin
fc-list : family | grep -qi montserrat || echo "WARNING: Montserrat font missing (captions fall back to default font)"
fc-list : family | grep -qi lora || echo "WARNING: Lora font missing"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
