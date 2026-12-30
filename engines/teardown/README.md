# teardown
A product turns in a dark studio, bursts apart, and the camera visits each part. 720x1280 render, upscaled.

See `example.json` (an AA battery). Main fields, times in seconds: `title`, `axis`, `explodeAt`, `overviewAt`, `rest`, `cam`, `focusK`, `parts`, `focus: [{i, from, to}]`, `end: {at, text}`, plus `fps` and `frames`.
Each part: `name`, `sub`, `shape`, `off`, `y0` (height assembled), `y1` (height exploded), `ex` (sideways shift), `anchor` (where the label line starts), `c` (centre), `size` (camera distance), `at` (when its name is spoken).
Shapes: `lathe` (`profile`), `tube` (`ro`, `ri`, `h`), `cyl`, `can` (printed label), `pcb` (`chips`), `grilleDome`, `driver`, `box`, `nail`, `bumpyCyl`. Units are millimetres, so use real dimensions.

Parts must be true: look up a real teardown and keep the source. Space `y1` so no two parts overlap in the final overview.
