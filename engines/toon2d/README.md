# toon2d
Bold-outline 2D cartoon, 1080x1920. The example is a 10 s "cyber gorilla vs T. rex". Plan: `{fps, duration, style, left, right, end, leftSize?, endSize?}`, `style` is `toon`, `line` or `paint`.

The drawing toolkit is the useful part: `paintPath` (fill, cel shadow and ink in one call), `tube` (limbs, tails), `ell`, `burst`, `dust`, `speedLines`, `label`, `applyCam`. For a new video copy the folder, redraw the two fighters and rewrite `scene(t, style)`. Keep everything a pure function of `t`.
Use `toon` by default and `paint` for sunset or night.
