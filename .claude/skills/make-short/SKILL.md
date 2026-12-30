---
name: make-short
description: Make a complete YouTube Short with this repo's own engines (neon elimination race, inside-the-body macro 3D, product teardown, blocky character story, 2D cartoon battle, promo), from idea to approved upload. Use when the user asks for a Short or video, names one of those styles, or says "like the obsession always wins video".
---

# Make a Short

Read `CLAUDE.md` for the rules first. Everything for one video lives in `videos/<name>/`.

1. **Idea and style.** Use the `pick-style` skill. If they have no idea yet, offer three, each with a hook line and an engine, and recommend one. `/yt-script` scores hooks, `/yt-viral` finds angles. Check that facts are true and keep the sources.
2. **Script.** Write `videos/<name>/script.json`:
   `{"voices": {"narrator": "<fish id>"}, "free_voices": {"narrator": "am_michael"}, "speed": {"narrator": 1.3}, "lines": [["narrator", "curious", "One sentence per line."]]}`
   Show the owner the script before spending time on the video. A neon race needs no voice, so skip to step 4.
3. **Voice.** Free: `npm run -s setup -- --voice` once, then `.claude/kit/.venv/bin/python tools/free_takes.py`. Better: the `voice` workflow with fish.audio (see `docs/VOICES.md`). Then `python3 tools/voice_build.py videos/<name>/script.json <takes> videos/<name>` writes `voice.wav` and `timing.json`.
4. **Plan.** Copy the shape of the engine's `example.json` (or `videos/example-sleep-shop/plan.json` for a voiced story) to `videos/<name>/plan.json`. Use `"duration": "voice"`, `"lines": "timing.json"` and times like `"L3"` or `"L3.end+0.2"`, so they come from the voice by themselves. The engine's `README.md` has the schema. New look or object: extend the engine, or copy it to a new folder.
5. **Look first.** `npm run -s stills -- <engine> <plan> out/sheet.jpg --stills 0,1.5,3,...`, one still per shot. Fix everything on the sheet in one go before the full render.
6. **Sound.** Voice, music, swishes and footsteps are placed for you. Add the sounds that belong to this story under `"sfx"` in the plan (`{"t": "L4", "file": "pop/plop-01.wav", "gain": 0.6}`, files from `assets/sfx`), and silence before the payoff with `"music": {"file": ..., "gain": 0.15, "mute": [["L8", "L9"]]}`. Every visible action gets a sound.
7. **Render.** `npm run -s short -- <engine> <plan> out/<name>.mp4` mixes, renders and measures. A 20 s Short takes about 20 s in 2D and 2 minutes in 3D.
8. **Judge and redo** with the `judge-video` skill and the list in `docs/STYLE.md`. Send the owner the video only when it passes, or after 3 rounds with what is still weak.
9. **Publish** only after a clear yes to that exact file. See "Publishing" in `CLAUDE.md`.
10. **Learn.** Use the `learn` skill after their feedback, and again when the numbers come in.
