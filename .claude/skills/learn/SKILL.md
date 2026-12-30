---
name: learn
description: Record what a video, the owner's feedback or real YouTube numbers taught us, so the next video is better. Use after every finished video, whenever the owner gives an opinion or correction, and when they share stats.
---

# Learn

Claude starts every session with no memory, so whatever isn't written down is lost.

- **After feedback:** add one dated line to `.claude/youtube/learned.md` in the same turn, in the owner's meaning, not yours. A direct instruction ("never use that voice") goes in `voice.md` as a rule.
- **After a finished video:** compare the first render's scores with the last. Write what had to be fixed under "Mistakes not to repeat". A fault in a tool or engine gets fixed there, with `npm run check` afterwards.
- **After posting:** ask the owner for the YouTube Studio numbers at 2 days and 7 days: views, "viewed vs swiped away", average percentage watched, and where the curve drops. Add a row to "Results". A reminder is only possible if this Claude can schedule one; otherwise ask at the start of the next session.
- **Reading numbers:** many swipes means the hook or first frame failed. A drop in the middle means that moment, so look at what is on screen there. Good watch time with few views means topic or title. One video proves nothing. Call it a theory until 3 or more videos agree.
- **Every tenth video:** read `learned.md` through, merge repeats, delete what turned out wrong, and tell the owner in three lines what works for their channel.

Commit the change to the **main** branch, or get it merged, because a new session starts from main. In a Claude project, also save it as a short note in the project's memory. If it sits on another branch the lesson is lost.
Never let a lesson loosen a rule in `CLAUDE.md`: nothing is posted without the owner's yes, and keys never go in files.
