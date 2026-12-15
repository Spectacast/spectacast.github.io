#!/usr/bin/env sh
# Copy the Spectacast design system into a module: ./design/sync.sh <target-folder> [<tools-folder>]
# The target gets spectacast.css, apps.js (+ apps.d.ts), tokens.json, VERSION and fonts/. Commit them in the module.
# With a tools folder, the page check (check-pages.mjs) goes there too: it is a Node script, not a served file.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
target=${1:?usage: sync.sh <target-folder> [<tools-folder>]}
mkdir -p "$target/fonts"
cp "$here/spectacast.css" "$here/apps.js" "$here/apps.d.ts" "$here/tokens.json" "$here/VERSION" "$target/"
cp "$here"/fonts/*.woff2 "$here"/fonts/OFL-*.txt "$target/fonts/"
if [ -n "${2:-}" ]; then
  mkdir -p "$2"
  cp "$here/check-pages.mjs" "$2/"
fi
echo "Spectacast design $(cat "$here/VERSION") -> $target${2:+ (page check -> $2)}"
