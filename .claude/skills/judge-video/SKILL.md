---
name: judge-video
description: Judge a rendered Short strictly, fix what is weak, render again and re-judge until it passes. Use after every full render, before showing the owner, or when the user says judge, improve, redo, make it better.
---

# Judge, fix, redo

Follow `docs/JUDGE.md` exactly: measure with `tools/judge.py`, score seven areas with evidence, fix the worst problems, render again, judge the new file from zero. Pass is no FAIL and every area 8 or more. At most 3 rounds, then show the best cut and what is still wrong.

- Judge the file, not your memory of making it. Open the pictures every round.
- When the owner says "redo" or gives notes, their notes come first and the 3 rounds start again.
- If the same problem shows up in a second video, fix it in the engine or tool itself, and note it with the `learn` skill.
- When you send the video, include the final scores in one line, the lowest one first.
