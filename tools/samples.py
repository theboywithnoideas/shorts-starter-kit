#!/usr/bin/env python3
"""5-second style samples of the same idea, so the owner can pick a look.
    python3 tools/samples.py out/samples A=neon-race:videos/x/a.json B=blocky:videos/x/b.json@3 C=clip-from-a-skill.mp4
Each option is a label, then engine:plan (add @seconds to start later) or a finished clip. Writes A_neon-race.mp4 and so on, silent, 5 s each."""
import pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent; out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
if not 2 <= len(sys.argv) - 2 <= 3: sys.exit("give 2 or 3 options")
for arg in sys.argv[2:]:
    label, src = arg.split("=", 1); src, _, at = src.partition("@"); at = float(at or 0)
    if src.endswith(".mp4"): f = out / f"{label}_{pathlib.Path(src).stem}.mp4"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(at), "-t", "5", "-i", src, "-an", "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920", "-pix_fmt", "yuv420p", str(f)], check=True)
    else: engine, plan = src.split(":", 1); f = out / f"{label}_{engine}.mp4"; subprocess.run(["node", str(root / "tools/render.js"), engine, plan, str(f), "--from", str(at), "--to", str(at + 5)], check=True, stdout=subprocess.DEVNULL)
    print(f)
