# Voices

**Free, no key:** `npm run -s setup -- --voice` once, then `.claude/kit/.venv/bin/python tools/free_takes.py script.json out/takes`. It speaks slowly, so start at `speed` 1.3. Clear, a little flat. Good for drafts and explainers.

**fish.audio (needs `FISH_API_KEY` as a repository secret):**
1. Find voices: start the `voice` workflow with `find = "narrator,old man,kid"`.
2. Fetch the result: `git fetch origin voice-out && mkdir -p out/takes && git archive FETCH_HEAD | tar -x -C out/takes`. Send the samples to the owner and let them choose. Put the chosen ids in `voice.md`.
3. Make takes: start `voice` with `script = videos/<name>/script.json`, fetch again, then `python3 tools/voice_build.py`.

Start a workflow with `gh api -X POST repos/OWNER/REPO/actions/workflows/voice.yml/dispatches -f ref=main -f "inputs[script]=videos/<name>/script.json"`. The script must be pushed to that branch first.
Models change: `s3-pro-free` was the free one at the end of 2026. The `model` input picks another.
Use one voice per character and keep it for good. Never clone a real person's voice without their permission.
