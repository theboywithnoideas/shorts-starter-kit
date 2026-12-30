# blocky
Toy-like characters in a small sunny town, for "in this town..." stories. Fully driven by the plan. 720x1280 render.

- `cast`: id to look. `skin, shirt, pants, shoes, hair, hairStyle` (`short`, `swoop`, `pigtails`, `tufts`), `outfit: "stripes"` with `shirt2`, `hat` (`chef`, `cap`, `beanie`) with `hatColor`, `apron, beard, mustache, glasses, hood, robe, cape, crown, longBeard, belly, dress, freckles, longSleeve, scale`.
- `lines`: `"timing.json"`. The speaker's mouth moves and captions appear by themselves (`capY` moves them).
- `sign`: words on a board above the stall. `labels`: `[{from, to, text?, count?: [a, b], x, y, size, color}]`, big words or a rolling number on screen (x, y from 0 to 1; keep off faces and captions).
- `shots` (seconds, or `"L3"` for the start of line 3, `"L3.end+0.2"`): `from, to, light` (`day, golden, dusk, night, dawn`), `stall: false` hides the market stall, `cam: {a, b}` where each is `{target: [x,y,z], dist, yaw, up, fov}`, and `actors`.
- Actor: `id, pos`, `to` (walks there), `rot`, `expr` and `exprTo` with `exprAt` 0..1 (`smile, happy, shock, blank, sad, smug, confused, hungry, worried, angry`), `pose` and `poseTo` (`armL, armR, nod, turn, tilt, lean, slump, twist, hop`), `look`.

A character is about 3.5 units tall and faces +z, toward the camera at `yaw` 0. Close-up: target y 2.7, dist 4.5 to 6. Wide: dist 10 to 16. The upright frame is narrow: at `dist` 10 you see about 2 units left and right of the target, so keep people within 0.2 x dist of it, measured from their own distance to the camera, or let the target travel with them. New places and props go in `world.js`.
Make one recurring hero with a clear look and keep using them. Don't recreate characters from games, films or other channels.
