#!/bin/bash
# bash tools/thumbs/setup.sh WORK     copies the thumbnail kit and the C++ kit it draws with
h="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; cp "$h"/../cpp/*.hpp "$h"/../cpp/film.py "$h"/../cpp/LilitaOne.ttf "$h"/../cpp/fight/fightkit.hpp "$h"/../styles/Anton-Regular.ttf "$h"/*.py "$h"/*.cpp "$h"/*.hpp "$1"/; python3 -c "import cv2,PIL,numpy" 2>/dev/null || pip install -q --break-system-packages opencv-python-headless pillow numpy 2>/dev/null; echo "thumbnail kit ready in $1"
