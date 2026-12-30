# neon-race
Glowing stick figures do reps in stacked lanes. They quit one by one with an excuse, the last one collapses too, then gets up and goes wild. No voice needed, loops well, renders in under a minute. Inspired by the "which trait wins" format: write your own traits, excuses and payoff.

Plan: `{fps, duration, title?, move, music?, lanes: [...]}`. Times are seconds, 3 to 5 lanes fit.
- `move`: `pushup`, `squat` or `run`, for everyone or per lane. Add one in `MOVES`.
- Lane: `name`, `color`, `rate` (reps a second), `start`, `quitAt`, `quit` (big word), `why` (the excuse).
- The one `hero: true` lane: `pauseAt` (falls), `resumeAt` (gets up), `surgeTo` (final count), `surgeEnd`, `callouts: [{at, to, text, size}]`. Keep callouts to about 8 characters.

Pacing that works: first quit by 4 s, then one every 2.5 to 3 s. Leave 1.5 to 2 s of near silence between `pauseAt` and `resumeAt`, because that fake-out is the whole video.
Excuses carry the comments, so make each one something people have really said.

    python3 engines/neon-race/cues.py plan.json out/cues.json && python3 tools/mix.py out/cues.json out/mix.wav
    node tools/render.js neon-race plan.json out/video.mp4 --audio out/mix.wav

This format usually rides on a famous phonk track. Don't bake one into the file: render with the free music, or without music, and add the track from YouTube's own Shorts sound picker when posting.
