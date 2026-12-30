#!/usr/bin/env python3
"""Mixes one Short: voice + recorded SFX + music, loudness set for YouTube (-14 LUFS).
    python3 tools/mix.py cues.json out.wav
cues.json: {"duration": s, "voice": "voice.wav"?, "music": {"file": "assets/music/final-level.mp3", "start": 0, "gain": 0.3, "mute": [[from, to], ...]}?,
            "sfx": [{"t": s, "file": "impact/punch-heavy-000.wav", "gain": 0.8, "rate": 1.0}]}   (sfx paths are relative to assets/sfx)
Needs numpy and ffmpeg."""
import json, pathlib, subprocess, sys
import numpy as np
SR = 48000; ROOT = pathlib.Path(__file__).resolve().parent.parent; cache = {}


def decode(p, start=0.0):
    k = (str(p), start)
    if k not in cache:
        if not pathlib.Path(p).exists(): sys.exit(f"missing sound: {p}")
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        cache[k] = np.frombuffer(raw, np.float32)
    return cache[k]


def smooth(x, sec):
    n = max(1, int(sec * SR)); c = np.cumsum(np.concatenate([np.zeros(n), x])); return (c[n:] - c[:-n]) / n


def mix(c, out):
    n = int(c["duration"] * SR); bed = np.zeros(n); voice = np.zeros(n); music = np.zeros(n)
    for e in c.get("sfx", []):
        x = decode(ROOT / "assets/sfx" / e["file"]); r = e.get("rate", 1.0)
        if r != 1.0: x = np.interp(np.arange(int(len(x) / r)) * r, np.arange(len(x)), x)
        i = int(max(0, e["t"]) * SR)
        if i < n: x = x[: n - i]; bed[i:i + len(x)] += x * e.get("gain", 1.0)
    if c.get("voice"):
        v = decode(c["voice"])[:n]; voice[: len(v)] = v / max(1e-6, np.abs(v).max()) * 0.9
    m = c.get("music")
    if m:
        x = decode(ROOT / m["file"], m.get("start", 0)); x = np.tile(x, n // len(x) + 1)[:n]; g = np.full(n, m.get("gain", 0.3)); t = np.arange(n) / SR
        for a, b in m.get("mute", []): g[(t >= a) & (t < b)] = 0
        music = x * smooth(g, 0.03) * np.clip((c["duration"] - t) / 0.4, 0, 1)
    if c.get("voice"):  # duck music under speech
        env = smooth(np.abs(voice), 0.12); music *= 1 - 0.55 * np.clip(env / (env.max() * 0.2 + 1e-9), 0, 1)
    y = voice + bed + music; y = np.tanh(y * 0.9) if np.abs(y).max() > 1 else y; y /= max(1e-6, np.abs(y).max() / 0.95)
    raw = y.astype(np.float32).tobytes(); src = ["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"]; gain = 0.0
    chain = lambda: f"volume={gain:.2f}dB,alimiter=limit=0.8:level=0:attack=3:release=60"
    for _ in range(4):  # raise or lower into a limiter until it measures -14 LUFS
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *src, "-af", chain() + ",ebur128", "-f", "null", "-"], input=raw, capture_output=True, check=True).stderr.decode()
        lufs = float(r[r.rindex("I:") + 2:].split()[0]); gain += -14 - lufs
        if abs(lufs + 14) < 0.2: gain -= -14 - lufs; break
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af", chain(), "-ar", str(SR), "-ac", "2", out], input=raw, check=True)
    print("wrote", out)


if __name__ == "__main__":
    mix(json.load(open(sys.argv[1])), sys.argv[2])
