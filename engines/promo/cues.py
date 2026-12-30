#!/usr/bin/env python3
"""Sound cues for a promo plan, on the same beats as the picture.  python3 engines/promo/cues.py plan.json cues.json [voice.wav]"""
import json, sys
p = json.load(open(sys.argv[1])); b = 60 / p["bpm"]; sfx = []; add = lambda t, f, g, r=1.0: sfx.append({"t": round(t, 3), "file": f, "gain": g, "rate": r})
for i, s in enumerate(p["scenes"]):
    t = s["at"] * b; n = (p["scenes"][i + 1]["at"] if i + 1 < len(p["scenes"]) else p["beats"]) - s["at"]; k = s["kind"]
    add(t, f"whoosh/swish-{i % 8 + 1}.wav", 0.5)
    if k in ("alert", "logo"): add(t + 0.12, "pop/plop-01.wav", 0.7, 1.0 if k == "alert" else 0.75)
    if k == "search":
        for j in range(len(s["text"])): add(t + 0.3 + j * n * b * 0.62 / len(s["text"]), "pop/plop-01.wav", 0.16, 2.6 + j % 3 * 0.2)
    if k == "list":
        for j in range(len(s["rows"])): add(t + (1.5 + j) * b, "pop/plop-01.wav", 0.7, 1.2 + j * 0.15)
    if k in ("toggle", "button"): add(t + s.get("tap", 2) * b, "pop/plop-01.wav", 0.9, 1.6)
    if k == "bars":
        for j in range(len(s["values"])): add(t + 0.15 + j * b / 2, "pop/plop-01.wav", 0.5, 1 + j * 0.12)
    if k == "stat": add(t + 0.15 + n * b * 0.62, "pop/plop-01.wav", 0.9, 0.8)
m = p.get("music", {"file": "assets/music/final-level.mp3", "start": 0, "gain": 0.5}); out = {"duration": p["duration"], "sfx": sfx}
if m: out["music"] = m
if len(sys.argv) > 3: out["voice"] = sys.argv[3]
json.dump(out, open(sys.argv[2], "w"), indent=1); print(len(sfx), "sounds")
