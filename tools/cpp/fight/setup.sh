#!/bin/bash
# bash tools/cpp/fight/setup.sh WORK   after the avatar, styles, voice and cpp set-ups
h="$(cd "$(dirname "$0")" && pwd)"; cp "$h"/../*.hpp "$h"/../film.py "$h"/../LilitaOne.ttf "$h"/*.hpp "$h"/*.py "$h"/*.sh "$h"/examples/* "$1"/ && echo "fight kit ready in $1"
