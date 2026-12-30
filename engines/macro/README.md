# macro
Wet, glowing inside-the-body 3D: "what happens if you swallow a seed". 720x1280 render, upscaled to 1080x1920.

Plan (times in **frames**): `{fps, frames, width: 720, height: 1280, shots: [{scene, p, from, to, fadeIn?}], caps: [{from, to, text, kind}]}`. Caption kinds: `q` the question at the top, `c` a short caption, `a` the yellow answer.
| scene | p |
|---|---|
| throat, stomach | `{"obj": "seed"}` or `"gum"` |
| gut | `{"glow": "#ffd27a"}` |
| landing | `{}` or `{"swell": 1}` (mosquito on skin) |
| stylets | `{}` (mosquito mouthparts) |
| section | `{"phase": "saw"}`, `"drink"`, `"itch"` (skin cut-away) |
| joint | `{"phase": "idle", "ang": 0.3}`, `"pop"`, `"dissolve"` |
| palate | `{"phase": "touch"}`, `"clamp"`, `"fire"`, `"fix"` |

New question: add a function to `SC` in `index.html` that returns `{s, cam, update(k, t)}`, reusing the flesh materials. One idea per shot, 2.5 to 4 s each, something always moving.
