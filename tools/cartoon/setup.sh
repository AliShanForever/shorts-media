#!/bin/bash
# usage: bash tools/cartoon/setup.sh WORK   after the avatar and styles set-ups (styles/setup.sh runs it). npm registry only.
set -e; h="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; cp "$h"/*.js "$h"/examples/* "$1"/; cd "$1"
[ -d node_modules/matter-js ] && [ -d node_modules/animejs ] && [ -d node_modules/@fontsource/pacifico ] || npm i --silent --ignore-scripts animejs@4.5.0 matter-js@0.20.0 @fontsource/pacifico >/dev/null 2>&1; echo "cartoon kit ready in $1"
