---
name: make-short
description: Make a complete YouTube Short with this repo's own engines (neon elimination race, inside-the-body macro 3D, product teardown, blocky character story, 2D cartoon battle), from idea to approved upload. Use when the user asks for a Short or video, names one of those styles, or says "like the obsession always wins video".
---

# Make a Short

Read `CLAUDE.md` for the rules first. Everything for one video lives in `videos/<name>/`.

1. **Idea and style.** Use the `pick-style` skill. If they have no idea yet, offer three, each with a hook line and an engine, and recommend one. `/yt-script` scores hooks, `/yt-viral` finds angles. Check that facts are true and keep the sources.
2. **Script.** Write `videos/<name>/script.json`:
   `{"voices": {"narrator": "<fish id>"}, "free_voices": {"narrator": "am_michael"}, "speed": {"narrator": 1.1}, "lines": [["narrator", "curious", "One sentence per line."]]}`
   Show the owner the script before spending time on the video. A neon race needs no voice, so skip to step 4.
3. **Voice.** Free: `.claude/kit/.venv/bin/python tools/free_takes.py`. Better: the `voice` workflow with fish.audio (see `docs/VOICES.md`). Then `python3 tools/voice_build.py videos/<name>/script.json <takes> videos/<name>` writes `voice.wav` and `timing.json`.
4. **Plan.** Copy the engine's `example.json` to `videos/<name>/plan.json` and take every time from `timing.json`. Each `engines/<engine>/README.md` has the schema. New look or new object: extend the engine, or copy it to a new folder.
5. **Look first.** `node tools/render.js <engine> <plan> out/sheet.jpg --stills 0,1.5,3,...` with at least one still per shot. Open the sheet and fix what is wrong before any full render.
6. **Sound.** `cues.json`, then `python3 tools/mix.py cues.json out/mix.wav`. Every visible action gets a recorded sound from `assets/sfx`. For a neon race, `engines/neon-race/cues.py` writes the cues.
7. **Render.** `node tools/render.js <engine> <plan> out/<name>.mp4 --audio out/mix.wav`.
8. **Judge and redo** with the `judge-video` skill and the list in `docs/STYLE.md`. Send the owner the video only when it passes, or after 3 rounds with what is still weak.
9. **Publish** only after a clear yes to that exact file. See "Publishing" in `CLAUDE.md`.
10. **Learn.** Use the `learn` skill after their feedback, and again when the numbers come in.
