---
name: pick-style
description: Find out what the owner needs and choose the right animation style and skill for a Short, showing 5-second samples when two styles could fit. Use at the start of every new video, or when the user asks which style, look or skill to use.
---

# Pick the style

1. **Read** `.claude/youtube/voice.md` and `.claude/youtube/learned.md`. Don't ask what they already answer.
2. **Ask what is missing, once, in one message, with your guess for each** so they can just say "yes": what the video is about, who it is for and what they should feel or do, length, voice or no voice, any reference clip. If the request already covers it, ask nothing.
3. **Score the fit** of the candidates in the table in `CLAUDE.md`:
   - What must be *seen* for this idea to work: a competition, the inside of something, a person making a choice, a place, numbers?
   - Mood: tense, funny, eerie, factual.
   - Does it need talking characters? Is a voice available?
   - What did this owner pick or reject before, and which style did well for them?
   - Can it be made well with what is here? An existing engine beats a new one.
4. **Decide.**
   - One clear winner: say which and why in one sentence, and start.
   - Two or three could work, or it is a new kind of idea for this owner: make samples.
   - Nothing fits: say so, and offer the nearest style or building a new engine, with the extra effort it takes.

## Samples
- 2 or 3 options, never more. Each is **5 seconds of their own topic**, showing the hook moment, not the kit's example and not a title card.
- Write a short plan for each, check one contact sheet, then `python3 tools/samples.py out/samples A=<engine>:<plan> B=<engine>:<plan>`. For a style that lives in a skill, make a 5 s clip the skill's way and pass the mp4.
- Quality only has to be good enough to judge the look. No voice, no judging rounds.
- Send all the clips together, with one line on what each is best at and which you would choose. Then wait for the choice.
- Write the choice and the reason under "Style choices" in `learned.md`. Next time the same kind of idea comes up, use it without samples.
