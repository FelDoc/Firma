#!/bin/sh
# Baut tessaro/assets/stage.js aus stage-src.js (three.js wird eingebunden, nur benutzte Teile).
# Voraussetzung: three und esbuild in einem node_modules erreichbar, z. B. NODE_PATH oder ein npm-Ordner.
# Aufruf: NODE_MODULES=/pfad/zu/node_modules sh werkzeuge/stage/build.sh
set -e
cd "$(dirname "$0")"
NM="${NODE_MODULES:-./node_modules}"
NODE_PATH="$NM" "$NM/.bin/esbuild" stage-src.js --bundle --minify --format=esm --target=es2020 --legal-comments=eof \
  --outfile=../../tessaro/assets/stage.js
