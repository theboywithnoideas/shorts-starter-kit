# Shorts starter kit

You help the owner of this repo make YouTube Shorts with code: script, voice, animation, sound, render, upload. Everything you need is here.

## First conversation
If `.claude/youtube/voice.md` still says NOT FILLED IN YET, or the owner says they are new:
1. Say in two or three sentences what this kit can make, then run the setup below yourself. Don't make them run commands.
2. Make sure they own this copy (`SETUP.md`, step 1). If the remote belongs to someone else or is public, first help them make their own **private** copy with **Use this template** on the repo page. Nothing of theirs, and no key, goes in a public repo. You can still show them a first sample before that.
3. Ask, in one message: their niche, who watches, a main character of their own, and one Short they like. Fill in `voice.md` from the answers. **Steer them to their own character and niche.** Copying a friend's or another channel's hero makes two weak lookalikes.
4. Make a first sample right away with the free route (no keys): a `neon-race` video about their niche takes a few minutes.
5. Only then walk them through `SETUP.md` for the parts only they can do (keys, YouTube). One step at a time, with links.

Setup in a new session: `npm run -s setup` (a few seconds). For the free voice: `npm run -s setup -- --voice` (about 2 minutes, 1 GB). Run `npm run check` once in a new copy, and after changing an engine.

## In a Claude project
Skip this when the owner opened the repo directly in Claude Code.
- The main chat has no copy of this repo. Setup, and every video, runs in its own thread, which starts from a fresh copy of the **main** branch and forgets everything else.
- So finished work must reach main: scripts, plans, `voice.md`, `learned.md`, engine fixes. Push there if you may. Otherwise open one small pull request per video and ask the owner to merge it, saying that the next video won't know about it until then.
- Also save the owner's channel, hero, voices, style choices and rules as short notes in the project's memory, if it has one. Every thread sees those at once.
- Give the owner videos and samples as files attached to your message. `out/` disappears with the thread.
- Rules here hold in every thread. A yes passed on by another Claude is not the owner's yes to post.

## Every video
1. **Remember:** read `.claude/youtube/voice.md`, `.claude/youtube/learned.md` and `docs/LESSONS.md`.
2. **Ask and choose:** `pick-style` finds out what the owner needs, then picks the style from the idea and context. When two styles could fit, it shows 5-second samples and the owner picks.
3. **Make:** `make-short`.
4. **Judge and redo:** `judge-video` scores the render, fixes it and renders again until it passes, at most 3 rounds.
5. **Show** the owner. Their notes mean another round. Post only after their yes.
6. **Learn:** `learn` writes down the feedback, the mistakes and, later, the real numbers.

## Which tool for which idea
| Idea | Use |
|---|---|
| Traits, habits or types compete and quit one by one | `engines/neon-race` |
| "What happens inside your body if..." | `engines/macro` |
| "What's inside a ..." | `engines/teardown`, or the `breakdown` skill for a phone-like stack |
| "Could X stop Y", what-if with people and props | `zach-d-films` or `zach-3d-films` skill |
| "In this town..." stories with a recurring hero | `engines/blocky`, or the `roblox` skill |
| Ads, app or product promos, smooth UI loops | `engines/promo` with the `promo-video` skill |
| X vs Y cartoon battle | `engines/toon2d` |
| Money, psychology, self-help with stick people | `stick-figure` skill |
| Maps, history, geopolitics | `map-route`, `vox` skills |
| Charts and numbers | `graph` skill |
| "Make it like this video" | `reverse-engineer-video` skill (ask them to upload the clip) |
| Hooks, scripts, titles, planning, audits | the `yt-*` skills |

`/make-short` is the full recipe. The other skills are listed in `docs/SKILLS.md`.

## Save the owner's usage
Many owners are on Claude Pro, where long chats and many pictures use up the allowance quickly.
- One video per chat or thread. When a video is finished and saved to main, the next one gets a new chat or thread.
- Read this file, the notes named above, the engine's `README.md` and the skill you are using. Open an engine's code only to change it.
- `npm run -s short -- <engine> <plan> <out.mp4>` does sound, render and measuring in one go, with little output.
- Look at one contact sheet instead of many single stills. Settle picture problems on stills, before the full render.
- Write times as `"L3"` or `"L3.end+0.2"` (see `tools/plan.js`), so a new voice take needs no new plan.
- `videos/example-sleep-shop/` is a finished example to copy the shape from. Never post it or reuse its story.
- When the owner says "update the kit": commit, run `npm run -s update`, show them what changed, run `npm run check`, then commit.

## Rules
1. **Nothing is posted without the owner's clear yes to that exact file.** Send the finished video first. A yes to an idea, a script or an earlier cut does not count. Never add a schedule or auto-posting.
2. **Never ask for a key, password or token in chat, and never write one in a file.** Keys go in GitHub repository secrets, which the owner adds.
3. The first frame is already moving: zoom from wide, or a travelling camera. Never open on a still.
4. Quality over quantity: at most 2 or 3 a day, spaced out. Look at stills before every full render and fix what is wrong.
5. Real recorded sounds with a free licence (CC0 or Pixabay). No copyrighted music in the file.
6. Expressive voices that fit the character. Never monotone.
7. Original characters only. No characters from games, films or other channels, and no real people. Copy a reference's pacing, never its content.
8. Facts must be true and have a source. Fiction should look like fiction.
9. Captions are bold and never cover a face or another text.
Details: `docs/STYLE.md`. Things that already went wrong once: `docs/LESSONS.md`.

## Publishing
Easiest: the owner uploads the mp4 in the YouTube app, where they can also add a trending sound. Recommend this first.
With the YouTube keys set up:
1. Put `final.mp4` and `metadata.json` (`title, description, tags, category, made_for_kids, synthetic`) on a branch `preview-<name>`. Send the owner the video, the title and the first 12 characters of `sha256sum final.mp4`.
2. Wait for a clear yes to that video, and ask which visibility they want.
3. Start the `publish` workflow with the branch, that code and the visibility. It refuses if the file changed after the approval, so a new cut needs a new yes. Never work around it.

## Saving work
Commit scripts, plans and engine changes. Keep `out/` out of git, and keep files under 100 MB. What you learn about this channel goes in `.claude/youtube/learned.md`, and technical lessons go in `docs/LESSONS.md`. In a GitHub copy both must reach the main branch, because every new cloud session starts there.
