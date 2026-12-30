# Reverse Engineer Video: where it comes from

Source: https://github.com/Bajanpunkw/reverse-engineer-video @ 0ab3741 (MIT, see LICENSE). The 37 MB of example previews are left out.

## Changes made here
- `scripts/render.cjs` finds three.js through `require.resolve('three')`. The original lookup hung every 3D render.
- `scripts/render.cjs` uses a 15 minute protocol timeout, because heavy pages are slow on a machine without a GPU.

## Setup, once per machine or cloud session
    cd .claude/skills/reverse-engineer-video && bash scripts/setup.sh

In a Claude cloud session the Chrome download is blocked, so use the browser that is already there, and keep CHROME set for every render:

    export CHROME=/opt/pw-browsers/chromium PUPPETEER_SKIP_DOWNLOAD=1; bash scripts/setup.sh

## House rules
Copy a reference's style and pacing, never its footage, characters, script, music or sounds. The rules in CLAUDE.md win over the skill.
