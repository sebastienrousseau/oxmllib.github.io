#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# The README's screenshot: the homepage of the site built from this
# checkout, served on loopback and drawn by headless Chrome. Publish the
# result to cloudcdn.pro under a new name; never replace a published one.
#
#   scripts/demo.sh [output.png]     default .github/demo.png
set -euo pipefail
cd "$(dirname "$0")/.."
out="${1:-.github/demo.png}"
chrome="${CHROME_PATH:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
[ -f public/index.html ] || { echo "run make build first" >&2; exit 1; }

python3 -m http.server 8765 --bind 127.0.0.1 --directory public >/dev/null 2>&1 &
server=$!
trap 'kill "$server"' EXIT
curl -q -fsS --retry 10 --retry-connrefused -o /dev/null http://127.0.0.1:8765/
"$chrome" --headless=new --hide-scrollbars --user-data-dir="$(mktemp -d)" \
  --window-size=1280,800 --virtual-time-budget=5000 \
  --screenshot="$PWD/$out" http://127.0.0.1:8765/ >/dev/null 2>&1
echo "wrote $out"
