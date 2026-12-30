#!/usr/bin/env python3
"""fish.audio takes for every line of a script, plus word timings. Runs in GitHub Actions (workflow: voice).
    python3 tools/fish_takes.py videos/<name>/script.json 3
script.json: {"voices": {"narrator": "<fish voice id>"}, "speed": {"narrator": 1.05}, "lines": [["narrator", "excited", "One sentence."], ...]}
Writes out/voice/t<take>_<line>.mp3 and out/voice/words.json. Take 0 is plain, later takes use the emotion direction."""
import json, os, pathlib, subprocess, sys, time, urllib.error, urllib.request
import numpy as np
spec = json.load(open(sys.argv[1])); TAKES = int(sys.argv[2]) if len(sys.argv) > 2 else 3
OUT = pathlib.Path("out/voice"); OUT.mkdir(parents=True, exist_ok=True); MODEL = os.environ.get("FISH_MODEL") or "s3-pro-free"


def tts(text, ref, speed, temp):
    body = {"text": text, "reference_id": ref, "format": "mp3", "latency": "normal", "temperature": temp, "top_p": 0.9, "prosody": {"speed": speed, "volume": 0}}
    req = urllib.request.Request("https://api.fish.audio/v1/tts", data=json.dumps(body).encode(), headers={"Authorization": f"Bearer {os.environ['FISH_API_KEY']}", "Content-Type": "application/json", "model": MODEL})
    for k in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r: return r.read()
        except urllib.error.HTTPError as e:
            print("HTTP", e.code, e.read()[:200], flush=True)
            if e.code in (401, 402, 403): sys.exit("fish.audio refused the key, the balance or this model")
            time.sleep(6 * (k + 1))
    sys.exit("fish.audio kept failing")


for k in range(TAKES):
    for i, (who, emotion, text) in enumerate(spec["lines"]):
        (OUT / f"t{k}_{i:02d}.mp3").write_bytes(tts(text if k == 0 or not emotion else f"[{emotion}] {text}", spec["voices"][who], spec.get("speed", {}).get(who, 1.0), min(1.0, 0.8 + 0.1 * k)))
        print("take", k, "line", i, flush=True)
from faster_whisper import WhisperModel
m = WhisperModel("base.en", device="cpu", compute_type="int8"); words = {}
for f in sorted(OUT.glob("t*_*.mp3")):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    words[f.name] = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in m.transcribe(np.frombuffer(raw, np.float32), word_timestamps=True, beam_size=5)[0] for w in s.words]
(OUT / "words.json").write_text(json.dumps(words))
