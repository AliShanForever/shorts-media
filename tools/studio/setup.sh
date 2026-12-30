#!/bin/bash
# usage: bash tools/studio/setup.sh WORKDIR   run after tools/avatar/setup.sh on the same WORKDIR (it shares that kit's voices, synth and renderer)
set -e;here="$(cd "$(dirname "$0")" && pwd)";cp "$here"/studio.js "$here"/r.js "$here"/pack.sh "$1"/;mkdir -p "$1"/examples;cp "$here"/examples/* "$1"/examples/;cd "$1";npm i --silent @fontsource/manrope @fontsource/instrument-serif >/dev/null 2>&1;echo "studio kit ready in $1"
