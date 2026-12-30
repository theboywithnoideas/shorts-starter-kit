# Judging a video

Judge every finished render before the owner sees it. Be the bored stranger with a thumb on the screen, not the person who made it.

## 1. Measure
`npm run -s short` already did this and wrote `out/judge/` (for any other file: `python3 tools/judge.py out/<name>.mp4 out/judge`). Any FAIL goes straight to fixing. For each "look" line, decide whether it is on purpose.

## 2. Look and score
Open `sheet.jpg` and `opening.jpg`, plus at most three larger stills side by side, of the hook, the payoff and the most doubtful moment (`ffmpeg -ss T -i video -frames:v 1 still.png`). Claude can't hear, so judge sound from the cue times, the loudness report and the word match in `voice_build.py`, and say so to the owner.

Score 1 to 10, and write **the time and the evidence** for each score. A score without a frame to point at doesn't count.
| Area | 9 or 10 means |
|---|---|
| Hook | Someone who knows nothing stops within 2 seconds, and the question is clear |
| Story | Every beat raises the stakes, nothing could be cut, the ending pays off the hook |
| Picture | Objects are recognisable at phone size, colours are right, nothing floats, clips or looks broken |
| Motion | Always something moving with a purpose, camera and poses vary, hits have weight |
| Text | Short, spelled right, readable, never over a face or other text, clear of YouTube's buttons |
| Sound | Every action has its sound on its frame, voice leads, music sits below, silence is used on purpose |
| Fit | Matches what the owner asked for, `voice.md` and `learned.md` |

**Pass: no FAIL, every area 8 or more.** Usual scores for a first render are 5 to 7. If everything is a 9 on the first try, look again, more strictly.

## 3. Fix and redo
1. List the problems, worst first. Fix the cause in the script, plan or engine, at most three per round. Don't patch over it.
2. Fix everything you found in this round together, check it on one contact sheet of only the changed moments, then render once.
3. Judge the **new** file from zero. If a fix made something else worse, go back.
4. Log the round in `videos/<name>/judge.md`: scores, what was wrong, what changed.

**Stop after 3 rounds**, or sooner if a round doesn't raise the lowest score. Then show the owner the best cut and say plainly what is still below the bar and what it would take. Ask before spending more: every round uses their Claude allowance.
A pass means it is ready to show, never that it may be posted. Posting always needs the owner's yes.
