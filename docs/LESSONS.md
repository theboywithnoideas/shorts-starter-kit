# Lessons already paid for

**Cloud sessions**
- Claude's cloud session can't reach fish.audio, YouTube, Instagram, freesound, opengameart or huggingface with the default network setting. GitHub Actions reaches fish.audio and most of the others, which is why `voice` and `publish` are workflows. For a reference video, ask the owner to upload the clip. If YouTube blocks a download, don't fight it.
- There is no GPU. Rendering uses software WebGL: neon and toon run at up to 30 frames a second in total, 3D takes about 0.3 to 1 s a frame. Four workers is the sweet spot.
- The browser is preinstalled at `/opt/pw-browsers/chromium`. Browser downloads and cdnjs are blocked, and `setup.sh` works around both. Its warnings are normal as long as it ends with "ready".
- Files outside git disappear with the session. GitHub refuses files over 100 MB.

**Voice**
- Make three takes of each line and keep the best. Give a direction in brackets, such as `[whispering, scared]`. Neutral text gives a flat voice.
- Lock the voice before the animation. New timing means a new plan and a new render.
- Check a voice model's licence before earning money with it. OmniVoice weights, for example, are non-commercial.

**Making the picture**
- An upright frame is narrow. In 3D, check on stills that people who walk are really in view.
- Big labels and signs fight for the same space at the top. Show one at a time.
- Show the change in a character, not only in the words: tired eyes, a slump, a darker street.
- Contact sheets catch almost everything: text on faces, props through mouths, cut-off heads. Full renders without one waste time.
- Heavy glow over a bright sky washes out colour. Check saturation on a still.
- Write every scene as a pure function of time, so any frame can be rendered alone.

**Channel**
- A Short that stops at around 1,000 views got its test audience and didn't hold them. Change the hook and the first two seconds, not the hashtags.
- Videos near 60 seconds did worse than tight ones of 15 to 35 seconds for a new channel.
- Rough videos posted in bulk don't add up. One polished video beats five.
- YouTube limits uploads a day for new channels.
