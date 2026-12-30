#!/usr/bin/env bash
# Quiet setup for a new session.  npm run -s setup            packages only, a few seconds
#                                 npm run -s setup -- --voice  also the free voice, about 2 minutes and 1 GB
cd "$(dirname "$0")/.." || exit 1; mkdir -p out; log=out/setup.log; : > "$log"
fail() { echo "SETUP FAILED: $1. Last lines of $log:"; tail -15 "$log"; exit 1; }
command -v ffmpeg >/dev/null || (apt-get update && apt-get install -y ffmpeg) >>"$log" 2>&1 || fail ffmpeg
[ -d node_modules/three ] && [ -d node_modules/playwright ] || npm install --no-audit --no-fund >>"$log" 2>&1 || fail "npm install"
python3 -c 'import numpy' 2>/dev/null || pip install -q numpy >>"$log" 2>&1 || pip install -q --break-system-packages numpy >>"$log" 2>&1 || fail numpy
if [ "$1" = --voice ] && [ ! -d .claude/kit/models ]; then bash .claude/kit/setup.sh --voice >>"$log" 2>&1 || fail "free voice"; fi
echo "ready$([ -d .claude/kit/models ] && echo ', free voice installed')"
