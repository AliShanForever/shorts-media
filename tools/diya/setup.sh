#!/bin/bash
# bash tools/diya/setup.sh WORK   copies the kit and installs its two npm packages. Run tools/styles/voice_setup.sh once as well.
set -e; h="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; cp "$h"/*.js "$h"/*.py "$h"/make.sh "$h"/examples/* "$h"/../avatar/voices.py "$1"/; cd "$1"; [ -d node_modules/@napi-rs ] || { npm init -y >/dev/null; npm i --silent @napi-rs/canvas @fontsource/mukta @fontsource/poppins >/dev/null 2>&1; }; echo "diya kit ready in $1"
