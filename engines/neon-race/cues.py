#!/usr/bin/env python3
"""python3 engines/neon-race/cues.py plan.json cues.json   -> every sound of a neon race, timed from the plan. Then: tools/mix.py cues.json mix.wav"""
import json, sys
P = json.load(open(sys.argv[1])); D = P["duration"]; sfx = []; mute = []; K = "kenney/impact/kenney-impact-sounds__"
add = lambda t, f, g, r=1.0: 0 <= t < D and sfx.append({"t": round(t, 3), "file": f, "gain": round(g, 3), "rate": r})
add(0.0, "whoosh/air-01.wav", 0.5)
for i, L in enumerate(P["lanes"]):
    s0, rate, hero = L.get("start", 0.3), L.get("rate", 1), L.get("hero"); stop = L.get("pauseAt" if hero else "quitAt", D); k = 1
    while s0 + k / rate <= min(stop, D): add(s0 + k / rate, K + "impactSoft_medium_000.ogg", 0.34 if hero else 0.13, 0.85 + 0.09 * i); k += 1
    if stop < D: add(stop + 0.14, "impact/punch-heavy-000.wav", 0.75, 0.85); add(stop + 0.16, K + "impactPlank_medium_000.ogg", 0.4); add(stop + 0.13, "pop/plop-01.wav", 0.3)
    if hero and L.get("resumeAt"):
        r = L["resumeAt"]; mute.append([stop + 0.1, r]); add(r - 0.45, "whoosh/air-02.wav", 0.7); add(r, "explosion/cannon-01.wav", 1.0); add(r, "impact/punch-heavy-000.wav", 0.9, 0.7); add(r + 0.05, "ambience/thunder-01.wav", 0.6)
        end = L.get("surgeEnd", D - 0.6); t = r + 0.6; gap = 0.42
        while t < end: add(t, K + "impactMetal_medium_000.ogg", 0.16, 1 + 0.6 * (t - r) / (end - r)); t += gap; gap = max(0.09, gap * 0.94)
        add(end, "impact/gong-01.wav", 0.7)
    for c in L.get("callouts", []): add(c["at"], "impact/hit-01.wav", 0.35)
json.dump({"duration": D, "music": P.get("music", {"file": "assets/music/final-level.mp3", "start": 0, "gain": 0.34}) | {"mute": mute}, "sfx": sorted(sfx, key=lambda e: e["t"])}, open(sys.argv[2], "w"), indent=1)
print(len(sfx), "sounds")
