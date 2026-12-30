#!/usr/bin/env python3
"""Pick the best take of each line, join them, and write exact word timings.
    python3 tools/voice_build.py videos/<name>/script.json <takes folder> videos/<name>
Writes voice.wav and timing.json {"dur", "lines": [{"who", "text", "start", "end", "words": [[word, start, end], ...]}]}.
timing.json "lines" goes straight into a blocky plan; every other plan takes its times from it. Force a take with "picks": {"3": 1} in script.json."""
import difflib, json, pathlib, re, subprocess, sys, wave
import numpy as np
SR, GAP, LEAD, TAIL = 48000, 0.16, 0.15, 1.0
spec = json.load(open(sys.argv[1])); takes = pathlib.Path(sys.argv[2]); out = pathlib.Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
WORDS = json.load(open(takes / "words.json")); norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split()


def pick(i, text):
    forced = spec.get("picks", {}).get(str(i)); best = None
    for f in sorted(WORDS, reverse=True):
        m = re.match(r"t(\d+)_(\d+)\.", f)
        if not m or int(m[2]) != i or (forced is not None and int(m[1]) != forced): continue
        sc = difflib.SequenceMatcher(None, norm(" ".join(w[0] for w in WORDS[f])), norm(text)).ratio()
        if best is None or sc > best[0] + 0.02: best = (sc, f)
    return best or sys.exit(f"no take for line {i}")


t, parts, lines = LEAD, [np.zeros(int(LEAD * SR), np.float32)], []
for i, (who, _, text) in enumerate(spec["lines"]):
    score, f = pick(i, text)
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(takes / f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    loud = np.where(np.abs(a) > 0.012)[0]; s0, e0 = max(0, loud[0] - 600), min(len(a), loud[-1] + 2400); a = a[s0:e0]; off = s0 / SR; end = t + len(a) / SR
    heard = WORDS[f]; script = text.split(); same = len(heard) == len(script)
    ws = [[script[k] if same else w, round(max(t, t + s - off), 3), round(min(end, t + e - off), 3)] for k, (w, s, e) in enumerate(heard)]
    lines.append({"who": who, "text": text, "take": f, "start": round(t, 3), "end": round(end, 3), "words": ws})
    print(f"{i:2d} {f} match {score:.2f} {t:6.2f}-{end:6.2f}" + ("" if score > 0.8 else "   <- LISTEN: does not match the script")); parts += [a, np.zeros(int(GAP * SR), np.float32)]; t = end + GAP
v = np.concatenate(parts + [np.zeros(int(TAIL * SR), np.float32)]); v = v * 0.9 / max(1e-6, np.abs(v).max())
with wave.open(str(out / "voice.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype("<i2").tobytes())
json.dump({"dur": round(len(v) / SR, 3), "lines": lines}, open(out / "timing.json", "w"), indent=1); n = sum(len(l["words"]) for l in lines)
print(f"{len(v) / SR:.1f} s, {n / (len(v) / SR):.1f} words a second (aim for 3.2 to 3.8)")
