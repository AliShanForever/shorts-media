#!/bin/bash
# usage: bash tools/cpp/setup.sh WORK   after the avatar and styles set-ups. Copies the examples and checks the tools.
set -e; h="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; cp "$h"/examples/* "$1"/; command -v clang++ >/dev/null || command -v g++ >/dev/null || { echo "no C++ compiler: use the other styles this run"; exit 1; }
python3 -c "import cv2,PIL,numpy" 2>/dev/null || pip install -q --break-system-packages opencv-python-headless pillow numpy 2>/dev/null; echo "cpp kit ready in $1"
