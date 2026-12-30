#!/bin/bash
# usage: bash tools/avatar/setup.sh WORK && bash tools/styles/setup.sh WORK    adds the Drive-style kit to a work folder
set -e; h="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1/examples"; cp "$h"/*.js "$h"/worlds/* "$h"/*.py "$h"/*.ttf "$h"/styles.json "$1"/; cp "$h"/examples/* "$1"/examples/; echo "styles ready in $1"
[ -f "$h/../cpp/setup.sh" ] && bash "$h/../cpp/setup.sh" "$1" || true
[ -f "$h/../cartoon/setup.sh" ] && bash "$h/../cartoon/setup.sh" "$1" || true
