# promo
A product ad where one panel never leaves the screen: on the beat it turns from a message into a search bar, an app icon, a list, a switch, a button. Bold words arrive above it. No voice needed, loops cleanly, renders in under a minute. Written for this kit.

Plan: `{fps, bpm, beats, duration, theme, music?, scenes: [...]}`. Scene times are in **beats**, and `duration` = `beats * 60 / bpm`.
- `theme`: `bg`, `on` (words), `hot` (highlighted word), `panel`, `ink` (text on the panel), `accent`, `icon`. A scene's own `theme` changes the look from there on, and a new `bg` opens from the panel.
- Every scene: `at` (beat), `kind`, `say` (words above; `\n` breaks the line, `*` in front of a word colours it), `under` (small line below).

| kind | needs |
|---|---|
| alert | `title`, `text`, `icon` |
| search | `text` (types itself) |
| logo | `icon` |
| list | `rows: [{text, icon}]`, up to 4 (ticked one per beat) |
| toggle | `icon`, `tap` (beat inside the scene) |
| stat | `to`, `from`, `unit`, `label`, `fill` (0 to 1) |
| bars | `values`, `labels` (last bar is highlighted) |
| button | `text`, `tap` |

Icons: `leaf drop check heart bolt search dot`. Add icons in `icon()` and panels in `KIND`.

Pacing: 4 or 5 beats a scene, 7 for the button, 6 to 9 scenes. The last scene is the first one's starting shape, so give it 2 beats and no words and the loop has no seam. The free track runs at 130 bpm with beats at 0.066 s + n x 0.4615 s, so start it on one of those (73.91 is a lively part).

    npm run short -- promo plan.json out/ad.mp4
