#!/bin/bash
# usage: bash setup.sh WORKDIR   copies the kit there and installs the renderer (npm registry only). Run once per session.
set -e; here="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; cp "$here"/*.js "$here"/*.py "$here"/go.sh "$here"/sheet.sh "$1"/; mkdir -p "$1"/examples; ex="$here/examples"; [ -d "$ex" ] || ex="$here/../examples"; cp "$ex"/* "$1"/examples/; cd "$1"
[ -d node_modules/three ] || { npm init -y >/dev/null; npm i --silent three@0.170.0 playwright-core esbuild @fontsource/lilita-one @fontsource/noto-nastaliq-urdu >/dev/null 2>&1; }; echo "kit ready in $1"
