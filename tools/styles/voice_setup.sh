#!/usr/bin/env bash
# One-time setup per session: Python packages + voice models from GitHub releases: Supertonic 3 (~130 MB, the default voices) and Kokoro (~350 MB, songs and fallback).
set -e
pip install -q --break-system-packages cairocffi opencv-python-headless kokoro-onnx sherpa-onnx scipy soundfile numpy 2>&1 | grep -v -i warning || true
M=~/.cache/story-shorts; mkdir -p $M
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s $M/kokoro.onnx ] || curl -sSL -o $M/kokoro.onnx $B/kokoro-v1.0.onnx
[ -s $M/voices.bin ] || curl -sSL -o $M/voices.bin $B/voices-v1.0.bin
if [ ! -s $M/supertonic3/voice.bin ]; then
  N=sherpa-onnx-supertonic-3-tts-int8-2026-05-11
  curl -fsSL -o $M/st.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$N.tar.bz2 && tar xjf $M/st.tar.bz2 -C $M && rm -rf $M/supertonic3 && mv $M/$N $M/supertonic3 || echo "WARNING: Supertonic missing, use Kokoro voice recipes this run"
  rm -f $M/st.tar.bz2
fi
fc-list : family | grep -qi montserrat || echo "WARNING: Montserrat font missing (captions fall back to default font)"
fc-list : family | grep -qi lora || echo "WARNING: Lora font missing"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
