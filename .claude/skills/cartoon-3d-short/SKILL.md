---
name: cartoon-3d-short
description: Recipe for a 55-70 s vertical story Short with flat 2D cartoon characters in a colourful 3D world (ink outlines, painted town, depth of field, gliding cameras, narration). Use when the user asks for a cartoon history or science story with 2D characters in 3D.
---

# Cartoon 3D story Short

This is the recipe and the tuned look values. **The finished source project is not included**, so the first video in this style means building the engine (three.js, ideally as a new folder in `engines/` so `tools/render.js` can render it). Budget for that, or use `engines/blocky` or `engines/toon2d` instead when speed matters.

## Story
1. One surprising true story with a physical cause and effect, plus an everyday analogy that explains it. Write the facts with sources at the top of the script.
2. About 3.7 words a second. Beats: absurd fact in one line, setting, escalation over 3 or 4 beats, the snap, a deadpan double line ("Luckily... Unluckily..."), one physics idea by analogy, the consequence, a callback twist. Never narrate what the viewer already sees.
3. Lock the voice first and time everything to its words. A visual reaction lands 0 to 3 frames before its word.

## World and light
- Day: sun azimuth 75, elevation 48, lit [1.58,1.5,1.33], shade [.30,.29,.36], cool tint only in the shade, sky #3e7fd2 to #b8d0ec, fog in the horizon colour, 25 to 300 m.
- Golden: azimuth 6, elevation 7, key toward #FFB36B at 1.5, violet-blue shade (never brown), sky #ffc47c to #8a6f8a, peach fog only past 50 m.
- Muted brick, cream, ochre and terracotta houses with plinths, cornices and sills. Never lemon walls or lavender lit faces.
- Recolour CC0 prop kits so they match the palette. Hide anything that blocks a camera's line of sight.

## Ink, lens and post
- World ink #030303, 5.1 px near to 3.3 px far at 1080x1920, on silhouettes, depth jumps and creases from 35 degrees. Characters carry their own plum ink #241726 and are skipped by the world ink.
- Order: ink, lens blur, bloom (threshold 1.0, intensity .5), neutral tone map, grade. Ink must be its own pass before the blur. Scale every pixel value with the output height.
- Blur of 12 to 16 px on close-ups, 10 to 12 on medium shots, 0 on wides. Focus on the eyes. No film grain: it triples the file and turns to mush on YouTube.

## Characters
- Bean heads (height/width .94), 3.5 heads tall, stick limbs, 14 expressions, no blush, eyes .26 of the head width apart.
- Walk bob 5 %, lean 1 to 7 degrees, planted feet, blinks every 0.5 to 2.3 s lasting 4 frames, a tight contact shadow.

## Camera
- Hard cuts only on big jumps, otherwise smootherstep glides of 18 to 40 frames. Every hold creeps in by 0.15 to 0.35 % a frame. Rolls of 4 to 5 degrees. Impact shakes flip sign each frame and die within 7 frames. A foreground prop in about a third of the shots.

## Traps
- A swing drawn as one rope behind a child reads as a hanging. Use two ropes and a wide plank.
- Props closer than about 2 m to the lens become huge blobs. A bush cut by the frame edge reads as a green ball.
- Check that a flag is right for the time and place. Give painted signs an unlit material so they stay readable.
- Rim light goes on the inner edge only. Rails go across legs, not chests.
- A hold of 12 frames with nothing moving reads as a freeze.
