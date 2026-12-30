# Style and quality

**Story.** The hook is one line and lands within 2 seconds. Each beat raises the stakes. The ending answers the hook and points back to the start so it loops. 15 to 50 seconds, tighter wins. Around 3.2 to 3.8 spoken words a second.

**Camera.** Move from frame one. Vary wide, medium and close. Use slow pushes inside a shot, a fast punch-in on the key word, and a short shake on impacts. In character stories at most about one hard cut every 10 seconds, and glide otherwise. Nothing holds still for 12 frames or more.

**Picture.** Bold outlines and clean colours by day, painted light and grain for sunset or night. Characters match their role. No strange or half-broken 3D models: if an object isn't recognisable in a small still, fix it or cut it.

**Text.** Bold, white or yellow with a black outline, 1 to 4 words at a time. Never over a face, a prop that matters or other text. Keep the bottom 15 % and the right edge free, because YouTube's buttons sit there.

**Sound.** Every visible action has a sound, placed on its frame. Voice on top, music well below and dropping when someone speaks. Use silence before a payoff. -14 LUFS with peaks at -1.5 dB or lower (`tools/mix.py` does this).

## Check before sending
- [ ] First frame moves and shows the subject
- [ ] Contact sheet with one still per shot: nothing overlaps, floats, clips or is cut off
- [ ] Every word on screen is spelled right and readable on a phone
- [ ] Voice says exactly the script (check "match" in `voice_build.py`)
- [ ] Sounds land on their action, and no sound is missing or too loud
- [ ] Facts checked, sources saved in the video's folder
- [ ] 1080x1920, 30 fps, sound present, right length
