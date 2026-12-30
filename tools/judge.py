#!/usr/bin/env python3
"""Measures a finished Short, so the judging starts from facts.  python3 tools/judge.py video.mp4 out/judge
Writes report.json, sheet.jpg (whole video, read left to right) and opening.jpg (first 2 seconds). Exit code 1 if a hard check fails.
The part a machine can't measure (story, look, taste) is scored by eye with docs/JUDGE.md. Needs numpy and ffmpeg."""
import json, pathlib, re, subprocess, sys
import numpy as np
v, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
run = lambda *a: subprocess.run(a, capture_output=True, check=True)
info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v).stdout); S = info["streams"]
vs = next(s for s in S if s["codec_type"] == "video"); au = next((s for s in S if s["codec_type"] == "audio"), None); dur = float(info["format"]["duration"]); a, b = map(int, vs["avg_frame_rate"].split("/")); fps = a / b
checks = []; add = lambda name, ok, found, hard=True: checks.append({"check": name, "ok": bool(ok), "found": found, "hard": hard})
add("1080x1920", (vs["width"], vs["height"]) == (1080, 1920), f"{vs['width']}x{vs['height']}"); add("30 fps or more", fps >= 29.9, round(fps, 2)); add("length 8 to 60 s", 8 <= dur <= 60, round(dur, 1)); add("tight length, 15 to 50 s", 15 <= dur <= 50, round(dur, 1), False)
w, h = 108, 192; raw = run("ffmpeg", "-v", "error", "-i", v, "-vf", f"scale={w}:{h}", "-pix_fmt", "gray", "-f", "rawvideo", "-").stdout; F = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16)
d = np.abs(np.diff(F, axis=0)); move = (d > 6).mean(axis=(1, 2)); half = int(fps / 2)
add("opening moves within half a second", (np.abs(F[min(half, len(F) - 1)] - F[0]) > 6).mean() > 0.02, f"{(np.abs(F[min(half, len(F) - 1)] - F[0]) > 6).mean():.1%} of the picture changed")
def spans(mask, least):  # runs of True at least `least` frames long, as seconds
    e = np.flatnonzero(np.diff(np.concatenate([[0], mask.astype(int), [0]]))); return [[round(float(s / fps), 2), round(float(t / fps), 2)] for s, t in zip(e[::2], e[1::2]) if t - s >= least]
frozen = spans(move < 0.0002, round(12 * fps / 30)); add("no freeze of 12 frames or more", not frozen, frozen); black = spans((F > 24).mean(axis=(1, 2)) < 0.002, 3); add("no black gaps", not black, black)
cuts = [round(float((i + 1) / fps), 2) for i in np.flatnonzero(d.mean(axis=(1, 2)) > 38)]; add("hard cuts found (look at them)", True, cuts, False)
add("has sound", au is not None, au["codec_name"] if au else "none")
if au:
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", v, "-af", "ebur128=peak=true,silencedetect=n=-45dB:d=1.2", "-f", "null", "-"], capture_output=True, text=True).stderr
    num = lambda key: float(log[log.rindex(key) + len(key):].split()[0]); lufs, peak = num("I:"), num("Peak:"); add("loudness -15.5 to -12.5 LUFS", -15.5 <= lufs <= -12.5, lufs); add("peak -1 dB or lower", peak <= -1, peak)
    quiet = [round(float(x), 2) for x in re.findall(r"silence_start: ([\d.-]+)", log)]; add("silences over 1.2 s (only on purpose)", not quiet, quiet, False)
n = 18; run("ffmpeg", "-v", "error", "-y", "-i", v, "-vf", f"fps={n / dur},scale=240:-2,tile=6x3:padding=6", "-frames:v", "1", str(out / "sheet.jpg")); run("ffmpeg", "-v", "error", "-y", "-t", "2", "-i", v, "-vf", "fps=4,scale=240:-2,tile=8x1:padding=6", "-frames:v", "1", str(out / "opening.jpg"))
bad = [c for c in checks if c["hard"] and not c["ok"]]; json.dump({"video": v, "passed": not bad, "checks": checks}, open(out / "report.json", "w"), indent=1)
for c in checks: print("ok  " if c["ok"] else ("FAIL" if c["hard"] else "look"), c["check"], "|", c["found"])
print("Measured checks passed. Now score it by eye with docs/JUDGE.md." if not bad else f"{len(bad)} hard check(s) failed: fix these first."); sys.exit(bool(bad))
