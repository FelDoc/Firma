#!/bin/sh
# Baut nalvo/assets/stage.js (Ruftakt-Hero „Telefon“) aus ruftakt-stage-src.js; three.js wird eingebunden, nur benutzte Teile.
# Voraussetzung: three 0.187 und esbuild in einem node_modules.
# Aufruf: NODE_MODULES=/pfad/zu/node_modules sh werkzeuge/stage/build-ruftakt.sh
# Danach die Standbilder neu rendern, falls sich Szene oder Kamera geändert haben: werkzeuge/stage/ruftakt-standbild.mjs
set -e
cd "$(dirname "$0")"
NM="${NODE_MODULES:-./node_modules}"
NODE_PATH="$NM" "$NM/.bin/esbuild" ruftakt-stage-src.js --bundle --minify --format=esm --target=es2020 --legal-comments=eof \
  --outfile=../../nalvo/assets/stage.js
