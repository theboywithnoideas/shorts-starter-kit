#!/usr/bin/env bash
# Gets the newest engines, tools, sounds and guides from the public kit. The owner's own files are never touched:
# videos/, CLAUDE.md, everything in .claude/, docs/LESSONS.md, .github/ and anything that exists only here.   npm run -s update
cd "$(dirname "$0")/.." || exit 1; src=https://github.com/theboywithnoideas/shorts-starter-kit; tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
[ -z "$(git status --porcelain)" ] || { echo "Commit your changes first, so an update can be undone."; exit 1; }
git clone -q --depth 1 "$src" "$tmp/kit" || { echo "Could not reach $src"; exit 1; }
for d in engines tools assets docs SETUP.md package.json; do
  [ -d "$tmp/kit/$d" ] && { mkdir -p "$d"; tar -C "$tmp/kit/$d" --exclude=LESSONS.md -cf - . | tar -C "$d" -xf -; } || cp "$tmp/kit/$d" "$d"; done
git add -A; git diff --cached --stat | tail -15; echo "Nothing is committed yet. Read the changes (git diff --cached), run npm run check, then commit. To undo: git reset --hard"
