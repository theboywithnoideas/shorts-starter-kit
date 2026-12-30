#!/usr/bin/env python3
"""First version of the sound for a plan with shots: voice, a swish on every cut, footsteps for walking characters, music under it.
    python3 tools/cues.py <resolved plan.json> <out cues.json> [voice.wav]
The plan can add its own, on top:  "sfx": [{"t": 3.2, "file": "impact/gong-01.wav", "gain": 0.6}]   "music": {"file": ..., "start": 0, "gain": 0.2, "mute": [[a, b]]} or false
tools/short.js runs this by itself when an engine has no cues.py of its own."""
import json, sys
p = json.load(open(sys.argv[1])); u = 1 / p.get("fps", 30) if "frames" in p else 1; dur = p["frames"] * u if "frames" in p else p["duration"]; sfx = []
for i, s in enumerate(p.get("shots", [])):
    a, b = s["from"] * u, s["to"] * u
    if i: sfx.append({"t": round(a - 0.05, 3), "file": f"whoosh/swish-{i % 8 + 1}.wav", "gain": 0.22})
    for w in s.get("actors", []):
        if not isinstance(w, dict) or not w.get("to"): continue
        t, n = a + 0.1, 0; step = 3.1416 / w.get("pace", 8)
        while t < b - 0.05: sfx.append({"t": round(t, 3), "file": f"footsteps/concrete-00{n % 2 * 2}.wav", "gain": 0.3}); t += step; n += 1
sfx += p.get("sfx", []); out = {"duration": dur, "sfx": sorted(sfx, key=lambda e: e["t"])}
m = p.get("music", {"file": "assets/music/final-level.mp3", "start": 0, "gain": 0.14 if len(sys.argv) > 3 else 0.4})
if m: out["music"] = m
if len(sys.argv) > 3: out["voice"] = sys.argv[3]
json.dump(out, open(sys.argv[2], "w"), indent=1); print(len(sfx), "sounds")
